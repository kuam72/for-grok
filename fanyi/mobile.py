"""Entry point for the Android app: run the local server inside the app process."""

from __future__ import annotations

import os
import threading


# Set by the iPhone app: called with a file path to show the system share sheet.
share_hook = None
open_hook = None      # iPhone: open an address in the system browser
awake_hook = None     # iPhone: keep the screen on (True) or let it sleep again (False)
screens_hook = None   # iPhone: the screens the phone drives, its own and any other (AR glasses on the USB-C port)


def start(data_dir: str, platform: str = "android") -> str:
    """Start the server on a free local port and return the address to open."""
    os.makedirs(os.path.join(data_dir, "tmp"), exist_ok=True)
    os.environ["FANYI_CONFIG"] = os.path.join(data_dir, "config.json")
    os.environ["TMPDIR"] = os.path.join(data_dir, "tmp")
    if platform == "android":
        os.environ["FANYI_ANDROID"] = "1"
    os.environ["FANYI_PLATFORM"] = platform
    os.environ["FANYI_DATA"] = data_dir
    import tempfile

    tempfile.tempdir = os.environ["TMPDIR"]

    # Report which optional file formats work on this phone (visible in the system log).
    for name in ("docx", "pypdf", "websockets"):
        try:
            __import__(name)
            print(f"fanyi feature {name}: ok")
        except Exception as e:
            print(f"fanyi feature {name}: unavailable ({type(e).__name__}: {e})")

    from . import server

    httpd = server.LocalServer(("127.0.0.1", 0), server.Handler)
    try:
        from . import bridge

        server.WS_PORT = bridge.start("127.0.0.1", 0, server.TOKEN, server.call_instructions, None)
    except Exception:  # live calls via the bridge are optional
        server.WS_PORT = 0
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    server.GATED = True                                 # other apps on the phone share this address: the page needs the token too
    return f"http://127.0.0.1:{httpd.server_address[1]}/?k={server.TOKEN}"


def selftest_glass() -> None:
    """Used only by the automated test: put a subtitle on the glasses' own screen, for the screenshot."""
    from . import server

    with server.GLASS_CV:
        server.GLASS["seq"] += 1
        server.GLASS["d"] = {"kind": "lines", "size": 56, "rows": [{"src": "Good morning everyone.", "dst": "大家早上好。"}], "showSrc": True}
        server.GLASS_CV.notify_all()


def selftest_speech(audio_path: str, language: str = "en") -> str:
    """Recognise one file offline and return the text; used by the automated emulator test."""
    from pathlib import Path

    from .audio import transcribe

    try:
        segments, lang = transcribe(Path(audio_path), language=language, notify=lambda m: print("fanyi selftest:", m))
        return f"ok [{lang}] " + " | ".join(f"{s.start:.1f}-{s.end:.1f} {s.text}" for s in segments)
    except Exception as e:
        return f"FAILED {type(e).__name__}: {e}"


def selftest_update(api: str) -> str:
    """Fetch the update published at `api` the way "update now" does; used by the automated emulator test.
    Returns the path of the checked package, or what went wrong."""
    import os

    from . import update

    os.environ["FANYI_RELEASE_API"] = api
    try:
        got = update.install()
        return got.get("apk") or f"FAILED nothing to install: {got}"
    except Exception as e:
        return f"FAILED {type(e).__name__}: {e}"


def selftest_wake(pcm_path: str, start: str, stop: str = "", language: str = "en") -> str:
    """Listen for a spoken command in a recording; used by the automated emulator test."""
    from . import wake

    return wake.selftest(pcm_path, language, start, stop)
