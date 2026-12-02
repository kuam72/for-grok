"""The packaged computer app (Windows .exe, macOS .app): double-click to open fanyi.

A double-click starts the local server as a background process (unless one is
already running), shows the page in its own window (Chrome or Edge if there is
one, otherwise the default browser) and ends. The server keeps running until
the user picks "quit" in the settings or logs out.
"""

from __future__ import annotations

import os
import sys
import traceback
import urllib.request
from pathlib import Path

PORT = 8765
TITLE = "<title>fanyi"


def log_file() -> Path:
    from . import config

    folder = config.config_path().parent
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "fanyi.log"


def _get(url: str, timeout: float = 1.5, headers: dict | None = None) -> str:
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))   # this machine only: never through a proxy
    with opener.open(urllib.request.Request(url, headers=headers or {}), timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def token_file() -> Path:
    from . import config

    return config.config_path().parent / "session.token"


def running() -> str:
    """Address of a copy of fanyi that is already running on this computer, or an empty string."""
    import json

    for port in (PORT, PORT + 2, PORT + 4):
        url = f"http://127.0.0.1:{port}/"
        try:
            if json.loads(_get(url + "api/hello")).get("app") == "fanyi":
                return url
        except (OSError, ValueError, AttributeError):
            pass
        try:
            if TITLE in _get(url)[:600]:              # a copy from before there was /api/hello
                return url
        except OSError:
            continue
    return ""


def with_token(url: str) -> str:
    """The address the window opens: with the token from this user's own file, which the page needs."""
    try:
        tok = token_file().read_text(encoding="utf-8").strip()
    except OSError:
        return url
    from urllib.parse import quote

    return url + "?k=" + quote(tok) if tok else url


def show(url: str) -> None:
    import subprocess
    import webbrowser

    from .server import app_command

    cmd = app_command(url)
    if cmd:
        subprocess.Popen(cmd)
    else:
        webbrowser.open(url)


def alert(text: str) -> None:
    """A message the user can see even though the app has no console window."""
    try:
        if sys.platform == "win32":
            import ctypes

            ctypes.windll.user32.MessageBoxW(0, text, "fanyi", 0x10)
        elif sys.platform == "darwin":
            import subprocess

            subprocess.run(["osascript", "-e", 'display alert "fanyi" message "%s"' % text.replace('"', "'").replace("\\", "/")], timeout=60)
    except Exception:
        pass


def selftest(out: str) -> int:
    """Check that everything the app needs was packed in: the page, the experiments, the courses and examples."""
    lines, ok = [], True

    def check(name: str, fn) -> None:
        nonlocal ok
        try:
            lines.append(f"ok   {name}: {fn()}")
        except Exception as e:
            ok = False
            lines.append(f"FAIL {name}: {e!r}")

    def page() -> str:
        import threading
        from . import server

        httpd = server.LocalServer(("127.0.0.1", 0), server.Handler)
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        try:
            base = f"http://127.0.0.1:{httpd.server_address[1]}"
            body = _get(base + "/", 10)
            assert TITLE in body and "LABS.push" in body and "__LABJS__" not in body, "the page or its experiments are incomplete"
            import json
            from urllib.parse import quote

            head = {"X-Fanyi-Token": server.TOKEN}
            ex = json.loads(_get(f"{base}/api/example?course={quote('物理')}&lesson={quote('抛体运动')}", 10, head))["example"]
            plan = json.loads(_get(f"{base}/api/study?track={quote('全部课程')}&hours=4&start=1&count=1", 20, head))
            assert ex["steps"] and plan["total_days"] > 300
            return f"{len(body) // 1024} KB, example with {len(ex['steps'])} steps, plan of {plan['total_days']} days"
        finally:
            httpd.shutdown()

    def content() -> str:
        from . import courses, laws, lesson_examples

        lessons = sum(len(ls) for st in courses.COURSES.values() for _, _, ls in st)
        examples = sum(lesson_examples.count().values())
        assert examples == lessons, f"{examples} examples for {lessons} lessons"
        return f"{len(courses.COURSES)} courses, {lessons} lessons, {examples} examples, {len(laws.as_dicts())} laws"

    def documents() -> str:
        import cryptography  # noqa: F401  (phone access over Wi-Fi)
        import docx  # noqa: F401
        import pypdf  # noqa: F401
        import qrcode  # noqa: F401
        import websockets  # noqa: F401

        return "Word, PDF, live calls and phone access are packed in"

    def commands() -> str:
        from . import wake

        return "offline recogniser packed in" if wake.available() else "no offline recogniser in this package (spoken commands are hidden)"

    check("commands", commands)
    check("content", content)
    check("page", page)
    check("documents", documents)
    from . import BUILD, CHANNEL, __version__

    text = ("OK\n" if ok else "FAILED\n") + "\n".join(lines) + f"\nfanyi {__version__} build {BUILD} ({CHANNEL or 'source'}), python {sys.version.split()[0]} on {sys.platform}\n"
    if out:
        Path(out).write_text(text, encoding="utf-8")
    else:
        print(text)
    return 0 if ok else 1


def start_server() -> None:
    """Start the server as a process of its own, so that it outlives this launcher.

    The launcher has to end: on a Mac, double-clicking an app whose process is
    still alive only brings that process forward and would never reopen the page.
    """
    import subprocess

    cmd = [sys.executable, "--serve"] if getattr(sys, "frozen", False) else [sys.executable, "-m", "fanyi.desktop", "--serve"]
    env = dict(os.environ, PYINSTALLER_RESET_ENVIRONMENT="1")      # a one-file package must unpack again for the new process
    opts = {"stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL, "env": env, "close_fds": True}
    if sys.platform == "win32":
        opts["creationflags"] = 0x00000008 | 0x00000200 | 0x08000000   # detached, own group, no console window
    else:
        opts["start_new_session"] = True
    subprocess.Popen(cmd, **opts)


def main(argv: list[str] | None = None) -> int:
    import time

    argv = sys.argv[1:] if argv is None else argv
    quiet = argv[:1] == ["--background"]            # after an update: start again without opening a second window
    if argv[:1] == ["--selftest"]:
        return selftest(argv[1] if len(argv) > 1 else "")
    if sys.stdout is None or sys.stderr is None or getattr(sys, "frozen", False) or argv[:1] == ["--serve"]:
        # A windowed app has nowhere to print: keep what would be printed in a file next to the settings.
        sys.stdout = sys.stderr = open(log_file(), "a", encoding="utf-8", buffering=1)
    os.environ["FANYI_DESKTOP"] = "1"
    try:
        if argv[:1] == ["--serve"]:
            from . import server
            from .server import serve

            server.GATED = True                     # another account on this computer must not be able to open the page
            server.TOKEN = server.kept_token(token_file())

            print(time.strftime("%Y-%m-%d %H:%M:%S"), "server starting")
            import threading

            threading.Timer(3, lambda: print(time.strftime("%Y-%m-%d %H:%M:%S"), "answering:", bool(running()))).start()
            serve(PORT, False, False)
            return 0
        url = running()
        if not url:
            start_server()
            for _ in range(120):                    # a one-file package unpacks itself first, which can take a while
                time.sleep(0.5)
                url = running()
                if url:
                    break
        if not url:
            raise RuntimeError("the server did not answer within a minute")
        if not quiet and not os.environ.get("FANYI_NO_BROWSER"):
            show(with_token(url))
        return 0
    except Exception:
        traceback.print_exc()
        alert("fanyi 没能启动。详细原因记在这个文件里，可以把它发给开发者：\n" + str(log_file()))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
