"""Listen for spoken commands ("start translating", "stop translating") on this device, with no online service.

The page sends short pieces of microphone sound (16 kHz, 16-bit, one channel);
an offline recogniser turns them into text and the text is compared with the
phrases the user chose. On a computer the recogniser is the `vosk` package, on
Android the Vosk library built into the app. Sound is not stored anywhere.
"""

from __future__ import annotations

import json
import re
import threading
import time
from difflib import SequenceMatcher

from .audio import VOSK_MODELS, on_android, vosk_model

# The commands offered when the user has not typed their own: (start, stop) in each language the recogniser knows.
# Several ways of saying one command are separated by commas. All of these were heard correctly by the real
# recogniser in the automated test (tests/speak_commands.py).
PHRASES = {
    "zh": ("开始翻译", "结束翻译"), "en": ("start translating", "stop translating"), "ja": ("翻訳開始", "翻訳終了"),
    "ko": ("번역을 시작합니다, 번역 시작", "번역 종료"), "fr": ("commence la traduction", "arrête la traduction"),
    "de": ("Übersetzung starten", "Übersetzung beenden"), "es": ("empieza a traducir", "deja de traducir"),
    "ru": ("начни перевод", "останови перевод"),
}

_lock = threading.Lock()
_sessions: dict[str, "Listener"] = {}
_models: dict[str, object] = {}


def available() -> str:
    """Which recogniser this device has: "android", "vosk", or "" for none."""
    if on_android():
        return "android"
    try:
        import vosk  # noqa: F401
    except Exception:      # not installed, or its native library does not load here
        return ""
    return "vosk"


def normal(text: str) -> str:
    """Text reduced to what matters for comparing speech: lower case, no spaces or punctuation."""
    return re.sub(r"[\W_]+", "", (text or "").lower())


def score(heard: str, phrases: list[str]) -> float:
    """How surely one of the phrases was said: 1 for the exact words, less for a near miss, 0 for nothing like it."""
    h = normal(heard)
    best = 0.0
    for phrase in phrases:
        p = normal(phrase)
        if not h or len(p) < 2 or (p.isascii() and len(p) < 4):      # too short to tell from ordinary speech
            continue
        if p in h:
            return 1.0
        if len(p) >= 4:                       # a longer phrase may come through with one slip of the recogniser
            for i in range(0, max(1, len(h) - len(p) + 1)):
                best = max(best, SequenceMatcher(None, p, h[i:i + len(p)]).ratio())
    return best if best >= 0.8 else 0.0


def match(heard: str, phrases: list[str]) -> str:
    """The first of the phrases that was said, or "" if none."""
    return next((p for p in phrases if score(heard, [p])), "")


def decide(heard: str, start: list[str], stop: list[str]) -> str:
    """"start", "stop" or "". The two commands often share most of their words ("start translating" and
    "stop translating"), so the one that fits better wins, and a tie means neither."""
    a, b = score(heard, start), score(heard, stop)
    return "" if a == b else "start" if a > b else "stop"


def split_phrases(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"[,，;；|、\n]+", text or "") if p.strip()]


class Listener:
    """One listening session: sound in, the words heard so far out."""

    def __init__(self, lang: str, notify=None):
        self.lang = lang if lang in VOSK_MODELS else "zh"
        self.used = time.time()
        self.kind = available()
        self.model_dir = str(vosk_model(self.lang, notify))
        self.rec = None
        self.reset_next = True

    def _desktop(self, pcm: bytes) -> tuple[str, bool]:
        import vosk

        if self.rec is None or self.reset_next:
            vosk.SetLogLevel(-1)
            with _lock:
                model = _models.get(self.model_dir)
                if model is None:
                    model = _models[self.model_dir] = vosk.Model(self.model_dir)
            self.rec = vosk.KaldiRecognizer(model, 16000)
            self.reset_next = False
        if self.rec.AcceptWaveform(pcm):
            return json.loads(self.rec.Result()).get("text", ""), True
        return json.loads(self.rec.PartialResult()).get("partial", ""), False

    def _android(self, pcm: bytes) -> tuple[str, bool]:
        from java import jclass

        got = json.loads(str(jclass("app.fanyi.LocalSpeech").wakeFeed(self.model_dir, pcm, self.reset_next)))
        self.reset_next = False
        return got.get("text", ""), bool(got.get("final"))

    def feed(self, pcm: bytes) -> tuple[str, bool]:
        self.used = time.time()
        if not pcm:
            return "", False
        text, final = (self._android if self.kind == "android" else self._desktop)(pcm)
        if self.lang in ("zh", "ja"):          # these models put a space between every word
            text = text.replace(" ", "")
        return text, final


def prepare(lang: str, notify=None) -> str:
    """Make sure the recogniser and its model are there; downloads the model the first time."""
    if not available():
        raise RuntimeError("这台设备上没有离线语音识别组件，用不了口令。")
    vosk_model(lang if lang in VOSK_MODELS else "zh", notify)
    return "ok"


def feed(sid: str, pcm: bytes, lang: str, start: str, stop: str) -> dict:
    """Give one piece of sound to session `sid`; says what was heard and whether a command was spoken."""
    if not available():
        return {"error": "这台设备上没有离线语音识别组件，用不了口令。"}
    with _lock:
        for k in [k for k, v in _sessions.items() if time.time() - v.used > 120]:
            del _sessions[k]
        listener = _sessions.get(sid)
        if listener is None or listener.lang != (lang if lang in VOSK_MODELS else "zh"):
            listener = _sessions[sid] = Listener(lang)
    text, final = listener.feed(pcm)
    hit = decide(text, split_phrases(start), split_phrases(stop))
    if hit:
        listener.reset_next = True             # do not report the same words twice
    return {"heard": text, "final": final, "hit": hit}


def close(sid: str) -> None:
    with _lock:
        _sessions.pop(sid, None)
    if on_android():
        try:
            from java import jclass

            jclass("app.fanyi.LocalSpeech").wakeClose()
        except Exception:
            pass


def selftest(pcm_path: str, lang: str, start: str, stop: str = "") -> str:
    """Run a recording through the listener the way the page would; used by the automated builds."""
    try:
        prepare(lang, lambda m: print("fanyi selftest:", m))
        with open(pcm_path, "rb") as f:
            data = f.read()
        heard, hits, last = [], [], ""
        for i in range(0, len(data), 8192):
            got = feed("selftest", data[i:i + 8192], lang, start, stop)
            if got.get("error"):
                return "FAILED " + got["error"]
            if got["hit"]:
                hits.append(got["hit"])
            if got["heard"]:
                last = got["heard"]
            if (got["final"] or got["hit"]) and last:      # the end of an utterance, or the words that set off a command
                heard.append(last)
                last = ""
        if last:
            heard.append(last)
        close("selftest")
        return f"ok hits={hits} heard={' | '.join(heard)}"
    except Exception as e:
        return f"FAILED {type(e).__name__}: {e}"


if __name__ == "__main__":
    import sys

    result = selftest(*sys.argv[1:5])
    print(result)
    raise SystemExit(0 if result.startswith("ok") else 1)
