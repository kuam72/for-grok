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


def transcribe(
    path: Path,
    model_size: str = "small",
    language: Optional[str] = None,
    progress: Optional[Callable[[float, float], None]] = None,
) -> tuple[list[Segment], str]:
    """Return the timed segments of an audio or video file and its language.

    Uses the cloud speech model when one is configured, otherwise a Whisper
    model running on this computer.
    """
    from . import config

    s = config.resolve()
    if s["speech_model"]:
        return transcribe_cloud(path, s, language)
    return transcribe_local(path, model_size, language, progress)


def transcribe_cloud(path: Path, s: dict, language: Optional[str] = None) -> tuple[list[Segment], str]:
    import openai

    base = s["speech_base_url"] or s["base_url"]
    key = s["speech_api_key"] or s["api_key"]
    if not base:
        raise TranslationError("还没有配置云端接口，请先运行 fanyi setup。")
    client = openai.OpenAI(base_url=base, api_key=key or "none", max_retries=2)
    kwargs = dict(model=s["speech_model"], response_format="verbose_json")
    if language:
        kwargs["language"] = language
    try:
        with path.open("rb") as f:
            r = client.audio.transcriptions.create(file=f, **kwargs)
    except openai.APIStatusError as e:
        hint = "（云端单个文件通常限 25 MB，大文件请先压缩或切分）" if e.status_code == 413 else ""
        raise TranslationError(f"云端语音识别失败 {e.status_code}：{e.message}{hint}") from e
    except openai.APIConnectionError as e:
        raise TranslationError(f"连不上语音识别接口 {base}。") from e
    data = r if isinstance(r, dict) else r.model_dump()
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
        raise TranslationError("没有配置云端语音模型，本机语音识别组件也未安装。请在设置里填写云端语音模型，或运行：pip install faster-whisper") from e
    try:
        model = WhisperModel(model_size, device="auto", compute_type="auto")
    except Exception as e:  # download or load failure
        raise TranslationError(
            f"无法加载语音识别模型 {model_size}（首次使用需要联网从 huggingface.co 下载）：{e}"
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
        raise TranslationError(f"无法识别 {path.name}：{e}") from e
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
