"""Spoken commands in every language the app offers, with the real offline recogniser and real models.

For each language three sentences are spoken by a speech synthesiser: one containing the "start" command, one
ordinary sentence, one containing the "stop" command. The recogniser must hear start, nothing, stop.

    python tests/speak_commands.py [zh en ...]

Needs ffmpeg, the `vosk` and `gTTS` packages and a network connection (models and synthesiser); run by the build.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from fanyi import wake  # noqa: E402

# language -> (synthesiser voice, sentence with the start command, an ordinary sentence, sentence with the stop command)
SPOKEN = {
    "zh": ("zh-CN", "大家早上好。现在{start}。谢谢。", "今天天气很好，我们吃完午饭去散步吧。", "今天就到这里。{stop}。"),
    "en": ("en", "Good morning. Please {start} now. Thank you.", "The weather is nice today. We should go for a walk after lunch.", "That is all for today. {stop} please."),
    "ja": ("ja", "おはようございます。{start}。ありがとうございます。", "今日はとてもいい天気ですね。昼ご飯の後で散歩に行きましょう。", "今日はここまでです。{stop}。"),
    "ko": ("ko", "안녕하세요. {start}. 감사합니다.", "오늘은 날씨가 정말 좋네요. 점심 먹고 산책하러 갑시다.", "오늘은 여기까지입니다. {stop}."),
    "fr": ("fr", "Bonjour à tous. {start}. Merci.", "Il fait très beau aujourd'hui. Allons nous promener après le déjeuner.", "C'est tout pour aujourd'hui. {stop}."),
    "de": ("de", "Guten Morgen zusammen. {start}. Danke.", "Heute ist das Wetter sehr schön. Gehen wir nach dem Mittagessen spazieren.", "Das ist alles für heute. {stop}."),
    "es": ("es", "Buenos días a todos. {start}. Gracias.", "Hoy hace muy buen tiempo. Vamos a pasear después de comer.", "Eso es todo por hoy. {stop}."),
    "ru": ("ru", "Доброе утро. {start}. Спасибо.", "Сегодня очень хорошая погода. Пойдём гулять после обеда.", "На сегодня всё. {stop}."),
}


def speak(text: str, voice: str, out: Path) -> None:
    from gtts import gTTS

    mp3 = out.with_suffix(".mp3")
    for attempt in range(3):
        try:
            gTTS(text, lang=voice).save(str(mp3))
            break
        except Exception:
            if attempt == 2:
                raise
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(mp3), "-af", "apad=pad_dur=1", "-ar", "16000", "-ac", "1", "-f", "s16le", str(out)], check=True)


def main(langs: list[str]) -> int:
    work = Path("spoken")
    work.mkdir(exist_ok=True)
    failed = []
    for lang in langs:
        voice, *sentences = SPOKEN[lang]
        start, stop = wake.PHRASES[lang]
        results = []
        for name, sentence, want in zip(("start", "other", "stop"), sentences, (["start"], [], ["stop"])):
            raw = work / f"{lang}-{name}.raw"
            try:
                speak(sentence.format(start=wake.split_phrases(start)[0], stop=wake.split_phrases(stop)[0]), voice, raw)
                got = wake.selftest(str(raw), lang, start, stop)
            except Exception as e:
                got = f"FAILED {type(e).__name__}: {e}"
            ok = got.startswith(f"ok hits={want!r} ")
            results.append(ok)
            print(f"{lang} {name:5} {'ok  ' if ok else 'FAIL'} wanted {want} | {got[:200]}", flush=True)
        if not all(results):
            failed.append(lang)
    print("languages that passed:", " ".join(l for l in langs if l not in failed) or "none")
    print("languages that failed:", " ".join(failed) or "none")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:] or list(SPOKEN)))
