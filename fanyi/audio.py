"""Speech to text with a local Whisper model, then translation by Claude."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional

from .engine import TranslationError

TRANSCRIPT_NOTE = (
    "The source is an automatic speech transcript split into timed segments. It "
    "may contain recognition errors and missing punctuation: work out the words "
    "the speaker meant from context, and translate that."
)


@dataclass
class Segment:
    start: float
    end: float
    text: str


# Offline models for the phone, one per language (about 40 MB each).
VOSK_MODELS = {
    "zh": "vosk-model-small-cn-0.22", "en": "vosk-model-small-en-us-0.15", "ja": "vosk-model-small-ja-0.22",
    "ko": "vosk-model-small-ko-0.22", "fr": "vosk-model-small-fr-0.22", "de": "vosk-model-small-de-0.15",
    "es": "vosk-model-small-es-0.42", "ru": "vosk-model-small-ru-0.22",
}
VOSK_URL = "https://alphacephei.com/vosk/models/{name}.zip"

def on_android() -> bool:
    import os

    return bool(os.environ.get("FANYI_ANDROID"))


def transcribe(
    path: Path,
    model_size: str = "small",
    language: Optional[str] = None,
    progress: Optional[Callable[[float, float], None]] = None,
    notify: Optional[Callable[[str], None]] = None,
) -> tuple[list[Segment], str]:
    """Return the timed segments of an audio or video file and its language.

    Uses the cloud speech model when one is configured. Otherwise recognises
    speech on this device: Whisper on a computer, Vosk on a phone.
    """
    from . import config

    s = config.resolve()
    if s["speech_model"]:
        return transcribe_cloud(path, s, language)
    if on_android():
        return transcribe_android(path, language, notify)
    return transcribe_local(path, model_size, language, progress)


def vosk_model(language: str, notify: Optional[Callable[[str], None]] = None) -> Path:
    """Folder of the offline model for `language`, downloading it on first use."""
    import os
    import shutil
    import urllib.request
    import zipfile

    name = VOSK_MODELS.get(language)
    if not name:
        raise TranslationError(f"离线识别暂不支持这种语言（{language}）。可在设置里填一个云端语音密钥。")
    from . import config

    # On a phone the app's own folder; on a computer next to the settings file.
    root = Path(os.environ.get("FANYI_DATA") or config.config_path().parent) / "speech"
    target = root / name
    if (target / "am").is_dir() or (target / "conf").is_dir():
        return target
    root.mkdir(parents=True, exist_ok=True)
    archive = root / (name + ".zip.part")
    last = [-1]

    def hook(blocks: int, block_size: int, total: int) -> None:
        if notify and total > 0:
            pct = min(100, blocks * block_size * 100 // total)
            if pct // 5 != last[0]:
                last[0] = pct // 5
                notify(f"首次使用，正在下载离线识别模型 {pct}%（约 {total // 1048576} MB）")

    try:
        urllib.request.urlretrieve(VOSK_URL.format(name=name), archive, hook)
        staging = root / (name + ".tmp")
        shutil.rmtree(staging, ignore_errors=True)
        with zipfile.ZipFile(archive) as z:
            z.extractall(staging)
        inner = staging / name if (staging / name).is_dir() else staging
        shutil.rmtree(target, ignore_errors=True)
        inner.rename(target)
        shutil.rmtree(staging, ignore_errors=True)
    except (OSError, zipfile.BadZipFile) as e:
        raise TranslationError(f"下载离线识别模型失败，请检查网络后重试：{e}") from e
    finally:
        archive.unlink(missing_ok=True)
    return target


def transcribe_android(path: Path, language: Optional[str] = None, notify=None) -> tuple[list[Segment], str]:
    """Offline recognition on the phone. The language must be known; default Chinese."""
    import json
    import re

    lang = (language or "zh").lower()[:2]
    model = vosk_model(lang, notify)
    if notify:
        notify("正在本机识别语音…")
    try:
        from java import jclass

        raw = jclass("app.fanyi.LocalSpeech").transcribe(str(path), str(model))
    except Exception as e:
        raise TranslationError(f"本机语音识别失败：{e}") from e
    out = []
    for g in json.loads(str(raw)).get("segments") or []:
        text = (g.get("text") or "").strip()
        if lang in ("zh", "ja"):  # these models put a space between every word
            text = re.sub(r"(?<=[^\x00-\x7f])\s+(?=[^\x00-\x7f])", "", text)
        if text:
            out.append(Segment(float(g.get("start", 0)), float(g.get("end", 0)), text))
    if not out:
        raise TranslationError(f"{path.name} 里没有识别到语音。")
    return out, lang


def transcribe_cloud(path: Path, s: dict, language: Optional[str] = None) -> tuple[list[Segment], str]:
    from . import http

    base = s["speech_base_url"] or s["base_url"]
    key = s["speech_api_key"] or s["api_key"]
    if not base:
        raise TranslationError("还没有配置云端接口，请先在设置里填写密钥。")
    ext = path.suffix.lower()
    # An iPhone video (.mov) is the same kind of container as .mp4, but many services go by the name alone.
    name = path.with_suffix(".mp4").name if ext in (".mov", ".m4v", ".qt") else path.name
    try:
        data = http.transcribe(base, key, s["speech_model"], name, path.read_bytes(), language)
    except http.APIError as e:
        hint = "（云端单个文件通常限 25 MB，大文件请先压缩或切分）" if e.status == 413 else ""
        if e.status in (400, 415) and ext in (".caf", ".aif", ".aiff", ".amr", ".3gp"):
            hint = f"（云端接口多半不认 {ext} 这种格式。在 iPhone 上可以把录音从“语音备忘录”分享出来，得到的是 m4a；或先转成 m4a、mp3 再试）"
        raise TranslationError(f"云端语音识别失败 {e.status}：{e.message}{hint}") from e
    except http.ConnectionFailed as e:
        raise TranslationError(f"连不上语音识别接口 {base}。") from e
    out = [
        Segment(float(g.get("start", 0)), float(g.get("end", 0)), g["text"].strip())
        for g in data.get("segments") or []
        if (g.get("text") or "").strip()
    ]
    if not out and (data.get("text") or "").strip():  # service returned no timings
        out = [Segment(0.0, float(data.get("duration") or 0), data["text"].strip())]
    if not out:
        raise TranslationError(f"{path.name} 里没有识别到语音。")
    return out, data.get("language") or "auto"


def transcribe_local(
    path: Path,
    model_size: str = "small",
    language: Optional[str] = None,
    progress: Optional[Callable[[float, float], None]] = None,
) -> tuple[list[Segment], str]:
    try:
        from faster_whisper import WhisperModel
    except ImportError as e:
        import os

        if os.environ.get("FANYI_PLATFORM") == "ios":
            raise TranslationError("iPhone 版没有本机语音识别，要靠云端的语音模型。请在“设置”里填一家带语音识别的密钥（如 OpenAI 或硅基流动），再回来试。") from e
        if os.environ.get("FANYI_DESKTOP"):
            raise TranslationError("这个安装包没有带本机语音识别，语音转文字要靠云端的语音模型。请在“设置”里填一家带语音识别的密钥（如 OpenAI 或硅基流动），再回来试。") from e
        raise TranslationError("没有配置云端语音模型，本机语音识别组件也未安装。请在设置里填写云端语音模型，或运行：pip install faster-whisper") from e
    try:
        model = WhisperModel(model_size, device="auto", compute_type="auto")
    except Exception as e:  # download or load failure
        raise TranslationError(
            f"本机语音识别模型（{model_size}）还没有下载好：第一次使用要联网从 huggingface.co 下载，这次没有连上。"
            "更省事的办法是在“设置”里填一家带语音识别的密钥（如 OpenAI 或硅基流动），改用云端识别。"
        ) from e
    try:
        it, info = model.transcribe(str(path), language=language, vad_filter=True)
        out = []
        for s in it:
            if s.text.strip():
                out.append(Segment(s.start, s.end, s.text.strip()))
            if progress:
                progress(s.end, info.duration)
    except Exception as e:
        raise TranslationError(f"无法识别 {path.name}：这个文件可能不是音频或视频，或者已经损坏。") from e
    if not out:
        raise TranslationError(f"{path.name} 里没有识别到语音。")
    return out, info.language


def _ts(t: float) -> str:
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def to_srt(segments: list[Segment], texts: list[str], second: Optional[list[str]] = None) -> str:
    """Build an SRT file; `second` adds a second line per cue (bilingual)."""
    cues = []
    for i, (seg, t) in enumerate(zip(segments, texts), 1):
        body = t.strip() + (f"\n{second[i - 1].strip()}" if second else "")
        cues.append(f"{i}\n{_ts(seg.start)} --> {_ts(seg.end)}\n{body}\n")
    return "\n".join(cues)
