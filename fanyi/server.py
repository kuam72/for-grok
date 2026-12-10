"""Local web interface: `fanyi ui` serves one page and a small JSON API."""

from __future__ import annotations

import json
import os
import secrets
import tempfile
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote, urlparse

from . import __version__, config, courses, fitness, laws, lesson_examples, products, study, update
from .engine import AUTO_TARGET, STYLES, Engine, Options, TranslationError
from .formats import default_output, translate_file, translate_long_text, translate_many

PAGE = Path(__file__).with_name("ui.html")
STARTED = secrets.token_hex(6)          # changes each time the app starts: how a page or a test tells that it started again


def kept_token(path: Path) -> str:
    """The page token of the computer app, kept in a file only this user can read. The page itself is shut to anyone
    without it, so another account on the same computer cannot open it and read the keys. It stays the same from one
    start to the next, so that the window still works after the app restarts itself (an update)."""
    try:
        tok = path.read_text(encoding="utf-8").strip()
        if len(tok) >= 24:
            return tok
    except OSError:
        pass
    tok = secrets.token_urlsafe(24)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(tok)
    try:
        path.chmod(0o600)
    except OSError:
        pass
    return tok
MAX_UPLOAD = 500 * 1024 * 1024
TOKEN = secrets.token_urlsafe(24)
LAN = False  # True when serving phones on the local network over HTTPS
# True in the phone apps. Every app on a phone can reach 127.0.0.1, and the page carries the token that opens the
# saved keys, so there the page itself is only given to whoever already has the token: the app's own window.
GATED = False
WS_PORT = 0
# What the glasses show on their own (the /glass page on a second screen): the newest thing the main page sent,
# a number that goes up with each change, and when a glasses page last asked.
GLASS = {"seq": 0, "d": None, "seen": 0.0}
GLASS_CV = threading.Condition()
GLASS_PAGE = Path(__file__).with_name("glass.html")
# the hand tracker (MediaPipe, Apache-2.0) and its model, kept compressed in vendor/: public files, so no token is needed
VENDOR = Path(__file__).with_name("vendor")
VENDOR_TYPES = {".mjs": "text/javascript; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".wasm": "application/wasm",
                ".task": "application/octet-stream"}
WORK = Path(tempfile.mkdtemp(prefix="fanyi-ui-"))
DOWNLOADS: dict[str, Path] = {}


def parse_glossary(text: str) -> dict[str, str]:
    out = {}
    for line in (text or "").splitlines():
        for sep in ("=>", "=", "\t", ",", "，", "："):
            if sep in line:
                k, v = line.split(sep, 1)
                if k.strip() and v.strip():
                    out[k.strip()] = v.strip()
                break
    return out


def make_engine(p: dict) -> Engine:
    style = p.get("style") if p.get("style") in STYLES else "auto"
    return Engine(Options(
        target=p.get("target") or AUTO_TARGET,
        source=p.get("source") or "detect automatically",
        style=style,
        domain=p.get("domain", ""),
        glossary=parse_glossary(p.get("glossary", "")),
        instructions=p.get("instructions", ""),
        review=str(p.get("review", "")).lower() in ("1", "true"),
    ))


INTERPRETER = """You are a live interpreter on a phone call between two people.
One speaks {a}; the other speaks {b}.
Whenever you hear {a}, say the same thing in {b}. Whenever you hear {b}, say it in {a}.
Interpret only. Never answer questions yourself, never add comments, greetings or explanations, and never refuse to interpret ordinary speech: you are the voice of whoever just spoke.
Keep the speaker's meaning, tone and level of politeness. Speak naturally and at a normal pace, and start as soon as you have enough to translate."""


ASSISTANT = """You are a friendly, knowledgeable assistant on a voice call.
Talk the way people talk on the phone: short, natural turns, no lists or headings. Reply in the language the caller is speaking.
When the caller shares pictures from their camera, look at them and use what you see to answer. If you cannot make something out, say so and ask them to move the camera closer.
If asked to translate or interpret, do it."""


def call_instructions(p: dict) -> str:
    if p.get("role") == "assistant":
        return ASSISTANT
    return INTERPRETER.format(a=(p.get("a") or "中文").strip(), b=(p.get("b") or "English").strip())


def realtime_token(p: dict) -> dict:
    """Mint a short-lived key the browser uses to open the voice call directly."""
    import urllib.error
    import urllib.request

    s = config.resolve()
    if not s["realtime_api_key"]:
        raise TranslationError("通话模式需要通义千问（阿里云百炼）、OpenAI 或豆包实时语音的密钥。请在“设置”里粘贴其中一家的密钥并保存。")
    a = (p.get("a") or "中文").strip()
    b = (p.get("b") or "English").strip()
    body = {"session": {
        "type": "realtime",
        "model": s["realtime_model"],
        "instructions": ASSISTANT if p.get("role") == "assistant" else INTERPRETER.format(a=a, b=b),
        "audio": {"output": {"voice": s["realtime_voice"]}},
    }}
    base = s["realtime_base_url"].rstrip("/")
    req = urllib.request.Request(
        base + "/realtime/client_secrets", data=json.dumps(body).encode(), method="POST",
        headers={"Authorization": "Bearer " + s["realtime_api_key"], "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        try:
            msg = json.load(e)["error"]["message"]
        except Exception:
            msg = e.reason
        raise TranslationError(f"无法建立通话（{e.code}）：{msg}") from e
    except OSError as e:
        raise TranslationError(f"连不上实时语音接口 {base}：{e}") from e
    key = data.get("value") or (data.get("client_secret") or {}).get("value")
    if not key:
        raise TranslationError("实时语音接口没有返回临时密钥。")
    return {"key": key, "url": f"{base}/realtime/calls?model={quote(s['realtime_model'])}"}


def name_part(text: str) -> str:
    """Words typed by the user, made fit to be part of a file name ("英语/美式" must not become a folder)."""
    return "".join(c for c in str(text)[:20] if c not in '\\/:*?"<>|' and c >= " ").strip(" .") or "translated"


def safe_name(name: str) -> str:
    name = Path(unquote(name or "file")).name
    return name if name not in ("", ".", "..") else "file"


class Handler(BaseHTTPRequestHandler):
    server_version = "fanyi"

    def log_message(self, *a):  # keep the terminal quiet
        pass

    # ----------------------------------------------------------------- helpers
    def _ok_host(self) -> bool:
        if LAN:  # reachable by address on the network; the token is the gate
            return True
        host = (self.headers.get("Host") or "").split(":")[0]
        return host in ("127.0.0.1", "localhost")

    def _authed(self, query: dict) -> bool:
        tok = self.headers.get("X-Fanyi-Token") or (query.get("k") or [""])[0]
        return secrets.compare_digest(tok, TOKEN)

    def _json(self, obj, status=200):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _body(self) -> bytes:
        n = int(self.headers.get("Content-Length") or 0)
        if n > MAX_UPLOAD:
            raise TranslationError("文件太大（上限 500 MB）。")
        return self.rfile.read(n)

    def _stream(self, work):
        """Run `work(send)`; every send() is one JSON line the page reads live."""
        self.send_response(200)
        self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        lock = threading.Lock()

        def send(obj):
            with lock:
                self.wfile.write(json.dumps(obj, ensure_ascii=False).encode() + b"\n")
                self.wfile.flush()

        try:
            send({"done": True, **(work(send) or {})})
        except TranslationError as e:
            send({"error": str(e)})
        except (BrokenPipeError, ConnectionResetError):
            pass
        except Exception as e:  # show unexpected failures instead of hanging the page
            send({"error": f"内部错误：{type(e).__name__}: {e}"})

    def _vendor(self, rel: str):
        """A file of vendor/, kept as name.gz and sent compressed (or opened here for a client that cannot take that)."""
        rel = unquote(rel)
        f = (VENDOR / rel).resolve()
        ext = Path(rel).suffix
        if ext not in VENDOR_TYPES or ".." in rel.split("/") or not str(f).startswith(str(VENDOR.resolve()) + os.sep):
            return self.send_error(404)
        gz = f.with_name(f.name + ".gz")
        if not gz.is_file():
            return self.send_error(404)
        body = gz.read_bytes()
        packed = "gzip" in (self.headers.get("Accept-Encoding") or "")
        if not packed:
            import gzip

            body = gzip.decompress(body)
        self.send_response(200)
        self.send_header("Content-Type", VENDOR_TYPES[ext])
        if packed:
            self.send_header("Content-Encoding", "gzip")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "max-age=604800")       # the page asks with ?v=<version>, so a new one is fetched anew
        self.end_headers()
        self.wfile.write(body)

    # --------------------------------------------------------------------- GET
    def do_GET(self):
        url = urlparse(self.path)
        q = parse_qs(url.query)
        if not self._ok_host():
            return self.send_error(403)
        if os.environ.get("FANYI_SELFTEST") and url.path in ("/", "/api/state"):
            print("fanyi: request", url.path, flush=True)   # lets the simulator test tell "page never asked" from "page asked but did not draw"
        if url.path == "/api/hello":                     # "is fanyi running here?": nothing secret, no token needed
            return self._json({"app": "fanyi", "started": STARTED, "gated": GATED or LAN})
        if url.path.startswith("/vendor/"):
            return self._vendor(url.path[len("/vendor/"):])
        if url.path == "/":
            if (LAN or GATED) and not self._authed(q):
                if GATED and not LAN:                          # the computer app: say how to get in, in words
                    body = ("<!doctype html><meta charset=utf-8><title>fanyi</title><body style='font:16px/1.7 sans-serif;padding:40px'>"
                            "<h2>请从 fanyi 的图标打开</h2><p>为了不让这台电脑上的其他账户看到你的密钥，fanyi 的页面只能从它自己的图标打开。"
                            "关掉这一页，双击桌面或开始菜单（苹果电脑在“应用程序”里）的 fanyi 图标即可。</p>").encode()
                    self.send_response(403)
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    return self.wfile.write(body)
                return self.send_error(403, "Open the full link shown in the terminal")
            body = (PAGE.read_text(encoding="utf-8").replace("__TOKEN__", TOKEN).replace("__WSPORT__", str(WS_PORT))
                    .replace("/*__LABJS__*/", "\n".join(f.read_text(encoding="utf-8") for f in sorted(PAGE.parent.glob("lab*.js")))).encode())
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Frame-Options", "DENY")               # no other page may put this one in a frame and steer the clicks
            self.send_header("Content-Security-Policy", "frame-ancestors 'none'")
            self.send_header("Referrer-Policy", "no-referrer")
            self.end_headers()
            return self.wfile.write(body)
        if not self._authed(q):
            return self.send_error(403)
        if url.path == "/glass":                         # the page shown in the glasses: black, big text, a picture
            body = (GLASS_PAGE.read_text(encoding="utf-8").replace("__TOKEN__", TOKEN)    # with the lab's formulas and 3D models
                    .replace("/*__LAB3D__*/", "\n".join((PAGE.parent / f).read_text(encoding="utf-8") for f in ["lab.js"] + sorted(x.name for x in PAGE.parent.glob("lab3d*.js"))).replace("</script", "<\\/script")).encode())
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("Referrer-Policy", "no-referrer")
            self.end_headers()
            return self.wfile.write(body)
        if url.path == "/api/glass":                     # the glasses page waits here (up to 20 s) for something new
            try:
                since = int((q.get("since") or ["-1"])[0])
            except ValueError:
                since = -1
            with GLASS_CV:
                GLASS["seen"] = time.time()
                wait = (q.get("wait") or ["20"])[0]
                GLASS_CV.wait_for(lambda: GLASS["seq"] != since, timeout=min(30.0, float(wait)) if wait.replace(".", "", 1).isdigit() else 20.0)
                GLASS["seen"] = time.time()
                return self._json({"seq": GLASS["seq"], "d": GLASS["d"]})
        if url.path == "/api/state":
            cfg = config.load()
            s = config.resolve()
            eff = config.routes(cfg)
            eff["vision"]["model"], eff["speech"]["model"] = s["vision_model"], s["speech_model"]
            eff["realtime"].update(provider=s["realtime_provider"] if s["realtime_api_key"] else "", model=s["realtime_model"])
            eff["text"]["model"] = s["model"]
            pins = dict(cfg.get("route") or {})
            if cfg.get("provider"):
                pins.setdefault("text", cfg["provider"])
            return self._json({
                "version": __version__,
                "version_label": update.label(),
                "providers": config.PROVIDERS,
                "order": config.ORDER,
                "courses": {name: courses.outline(name) for name in courses.COURSES},
                "keys": {p: True for p in config.saved_keys(cfg)},
                "routes": {r: {"provider": v["provider"], "model": v["model"]} for r, v in eff.items()},
                "route": pins,
                "models": cfg.get("models") or {},
                "urls": {"custom": config.base_url_of("custom", cfg)},
                "settings": {"realtime_provider": s["realtime_provider"], "speech_model": s["speech_model"],
                             "realtime_ws_url": s["realtime_ws_url"], "mirrors": str(cfg.get("mirrors") or "")},
                "configured": bool(s["base_url"] and s["model"]),
                "android": bool(os.environ.get("FANYI_ANDROID")),
                "platform": os.environ.get("FANYI_PLATFORM", ""),
                "desktop": bool(os.environ.get("FANYI_DESKTOP")),
                "wake": __import__("fanyi.wake", fromlist=["available"]).available(),
                "wake_phrases": __import__("fanyi.wake", fromlist=["PHRASES"]).PHRASES,
                "download_page": f"https://github.com/{update.RELEASE_REPO}#下载" if update.RELEASE_REPO else "",
            })
        if url.path == "/api/products":
            return self._json({"products": products.as_dicts()})
        if url.path == "/api/product/diagram":            # the block diagram of a product, drawn by the app
            from . import diagram

            name = (q.get("name") or [""])[0]
            if name not in products.LINKS:
                return self.send_error(404)
            parts = [x[0] for x in products.PRODUCTS[name]["parts"]]
            lit = (q.get("lit") or [""])[0]                # one part drawn highlighted, for the talk-through
            body = diagram.svg(parts, products.LINKS[name], lit if lit in parts else "").encode()
            self.send_response(200)
            self.send_header("Content-Type", "image/svg+xml; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "max-age=3600")
            self.end_headers()
            return self.wfile.write(body)
        if url.path == "/api/law/pic":                    # the teaching drawing of a law
            from . import laws_pics

            svg = laws_pics.get((q.get("name") or [""])[0])
            if not svg:
                return self.send_error(404)
            body = svg.encode()
            self.send_response(200)
            self.send_header("Content-Type", "image/svg+xml; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "max-age=3600")
            self.end_headers()
            return self.wfile.write(body)
        if url.path == "/api/kitchen/pic":                # the drawing of a kitchen technique (切丝, 勾芡, 看油温 …)
            from . import kitchen_pics

            svg = kitchen_pics.get((q.get("name") or [""])[0])
            if not svg:
                return self.send_error(404)
            body = svg.encode()
            self.send_response(200)
            self.send_header("Content-Type", "image/svg+xml; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "max-age=3600")
            self.end_headers()
            return self.wfile.write(body)
        if url.path == "/api/fitness":
            from . import figures, standards, training

            return self._json({"activity": list(fitness.ACTIVITY), "limits": fitness.LIMITS, "levels": fitness.LEVELS, "places": training.PLACES,
                               "focus": training.FOCUS, "avoid": list(__import__("fanyi.menus", fromlist=["AVOID"]).AVOID), "library": training.library(), "knowledge": training.knowledge(), "rules": training.RULES,
                               "figures": figures.names(), "moving": [n for n in figures.names() if len(figures.frames(n)) == 3],
                               "standards": standards.STANDARD})
        if url.path == "/api/laws":
            return self._json({"fields": laws.FIELDS, "laws": laws.as_dicts(), "info": laws.field_info()})
        if url.path == "/api/study":
            if q.get("track"):
                try:
                    return self._json(study.plan(q["track"][0], float((q.get("hours") or ["4"])[0]), int((q.get("start") or ["1"])[0]), int((q.get("count") or ["7"])[0])))
                except ValueError:
                    return self._json({"error": "请填写每天学习的小时数。"})
            return self._json(study.overview())
        if url.path == "/api/example":                    # the worked example of one lesson
            from . import lesson_texts

            course, lesson = (q.get("course") or [""])[0], (q.get("lesson") or [""])[0]
            return self._json({"example": lesson_examples.get(course, lesson), "text": lesson_texts.get(course, lesson)})
        if url.path == "/api/update":
            return self._json(update.check())
        if url.path == "/api/backup":                     # everything the settings file holds, for the user's own backup
            from . import recipes

            return self._json({"config": config.migrate(config.load()), "recipes": list(recipes.MINE_RECIPES.values())})
        if url.path == "/api/recipes":                    # every recipe in a line: name, cuisine, kind, time, energy for one person
            from . import recipes

            from . import kitchen

            from . import dishes

            return self._json({"recipes": recipes.summaries(), "cuisines": dishes.CUISINES, "kinds": recipes.KINDS, "regions": recipes.REGIONS + ["其他"], "catalog": dishes.counts(),
                               "terms": kitchen.TERMS, "basics": [{"title": t, "text": x} for t, x in kitchen.BASICS], "handy": kitchen.HANDY})
        if url.path == "/api/dishes":                     # names from the catalogue: dishes known by name, not written out
            from . import dishes

            def one(k):
                return (q.get(k) or [""])[0]
            try:
                offset = int(one("offset") or 0)
            except ValueError:
                offset = 0
            return self._json(dishes.find(one("cuisine"), one("region"), one("kind"), one("q"), offset))
        if url.path == "/api/recipe":
            from . import recipes

            r = recipes.full((q.get("id") or [""])[0])
            if not r:
                return self.send_error(404)
            if (q.get("plan") or [""])[0]:              # the steps as data, for a machine that cooks: ?plan=1&people=3
                try:
                    people = float((q.get("people") or [str(r["serves"])])[0])
                except ValueError:
                    people = r["serves"]
                r["plan"] = recipes.plan(recipes.lookup(r["id"]), min(8.0, max(0.25, people / r["serves"])))
                r["people"] = people
            return self._json(r)
        if url.path == "/api/figure":                     # the drawing of one exercise: where it starts and where it ends
            from . import figures

            data = figures.svg((q.get("name") or [""])[0], narrow=bool((q.get("narrow") or [""])[0]), move=bool((q.get("move") or [""])[0])).encode("utf-8")
            if not data:
                return self.send_error(404)
            self.send_response(200)
            self.send_header("Content-Type", "image/svg+xml; charset=utf-8")
            self.send_header("Cache-Control", "private, max-age=86400")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            return self.wfile.write(data)
        if url.path.startswith("/api/download/"):
            path = DOWNLOADS.get(url.path.rsplit("/", 1)[-1])
            if not path or not path.is_file():
                return self.send_error(404)
            data = path.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "application/octet-stream")
            self.send_header("Content-Disposition", f"attachment; filename*=UTF-8''{quote(path.name)}")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            return self.wfile.write(data)
        self.send_error(404)

    # -------------------------------------------------------------------- POST
    def do_POST(self):
        url = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(url.query).items()}
        if not self._ok_host() or not self._authed(parse_qs(url.query)):
            return self.send_error(403)
        try:
            raw = self._body()
        except TranslationError as e:
            return self._json({"error": str(e)}, 413)
        route = url.path

        if route == "/api/glass":      # the main page: show this in the glasses
            try:
                got = json.loads(raw or b"{}")
                d = got.get("d")
            except (ValueError, AttributeError):
                return self._json({"error": "看不懂发来的内容。"}, 400)
            if got.get("ping"):        # only "is a glasses page there?"
                return self._json({"ok": True, "seen": time.time() - GLASS["seen"] < 25})
            with GLASS_CV:
                GLASS["seq"] += 1
                GLASS["d"] = d
                GLASS_CV.notify_all()
                seen = time.time() - GLASS["seen"] < 25
            return self._json({"ok": True, "seen": seen})
        if route == "/api/wake":       # a piece of microphone sound: was a spoken command in it?
            from . import wake

            if q.get("close"):
                wake.close(q.get("sid", ""))
                return self._json({"ok": True})
            if q.get("prepare"):            # first use downloads the offline model; report progress
                def work(send):
                    try:
                        wake.prepare(q.get("lang", "zh"), lambda m: send({"p": m}))
                    except RuntimeError as e:
                        raise TranslationError(str(e)) from e
                    return {"ok": True}
                return self._stream(work)
            try:
                return self._json(wake.feed(q.get("sid", "page"), raw, q.get("lang", "zh"), q.get("start", ""), q.get("stop", "")))
            except TranslationError as e:
                return self._json({"error": str(e)})
            except Exception as e:
                return self._json({"error": f"口令识别出错：{e}"})
        if route == "/api/quit":   # the packaged computer app has no window of its own to close
            if not os.environ.get("FANYI_DESKTOP"):
                return self._json({"error": "只有电脑安装包可以从这里退出。"}, 400)
            self._json({"ok": True})
            threading.Timer(0.3, lambda: os._exit(0)).start()
            return
        if route == "/api/perf":   # the page reports how long it took to come up
            if os.environ.get("FANYI_SELFTEST") or os.environ.get("FANYI_PERF"):
                print("fanyi: page timing (ms)", raw[:900].decode("utf-8", "replace"), flush=True)
            return self._json({"ok": True})
        if route == "/api/image":
            def work(send):
                if not raw:
                    raise TranslationError("没有收到图片。")
                mime = q.get("mime") or "image/jpeg"
                if not mime.startswith("image/"):
                    raise TranslationError("请选择一张图片。")
                make_engine(q).look(raw, mime, q.get("question", ""), on_text=lambda t: send({"t": t}))
            return self._stream(work)
        if route == "/api/scan":
            try:
                if not raw:
                    raise TranslationError("没有收到画面。")
                objs = Engine(Options()).scan(raw, "image/jpeg", q.get("lang") or "简体中文", q.get("focus", ""),
                                              (int(q.get("w") or 0), int(q.get("h") or 0)))
                return self._json({"objects": objs})
            except TranslationError as e:
                return self._json({"error": str(e)})
        if route in ("/api/plan_scene", "/api/plan_check"):   # the real scene, seen: a plan, then each step checked
            try:
                if not raw:
                    raise TranslationError("没有收到照片。")
                mime = q.get("mime") or "image/jpeg"
                if not mime.startswith("image/"):
                    raise TranslationError("请选一张照片。")
                goal = (q.get("goal") or "").strip()[:300]
                if not goal:
                    raise TranslationError("先写一句你想做什么。")
                eng = Engine(Options())
                if route == "/api/plan_scene":
                    return self._json(eng.plan_scene(raw, mime, goal))
                try:
                    step = json.loads(q.get("step") or "{}")
                except ValueError:
                    step = {}
                return self._json(eng.check_step(raw, mime, goal, step))
            except TranslationError as e:
                return self._json({"error": str(e)})
        if route == "/api/live":
            return self._stream(lambda send: self._live(q, raw, send))
        if route in ("/api/file", "/api/audio"):
            return self._stream(lambda send: self._upload(route, q, raw, send))
        try:
            p = json.loads(raw or b"{}")
        except ValueError:
            return self._json({"error": "bad request"}, 400)

        if route == "/api/settings":
            cfg = config.migrate(config.load())
            for prov, key in (p.get("keys") or {}).items():
                if prov in config.PROVIDERS and str(key).strip():
                    cfg["keys"][prov] = str(key).strip()
            for prov in p.get("remove") or []:
                # a model name typed for this provider must not be handed to whoever takes over its jobs
                for role in list(config.ORDER):
                    if config.assign(role, cfg)["provider"] == prov:
                        (cfg.get("models") or {}).pop(role, None)
                        if (cfg.get("route") or {}).get(role) == prov:
                            cfg["route"].pop(role, None)
                cfg["keys"].pop(prov, None)
                if cfg.get("provider") == prov:
                    cfg.pop("provider", None)
                    cfg.pop("model", None)
            for name in ("route", "models", "urls"):
                box = cfg.setdefault(name, {})
                for k, v in (p.get(name) or {}).items():
                    v = str(v).strip()
                    if v:
                        box[k] = v
                    else:
                        box.pop(k, None)
            if "realtime_ws_url" in p:
                cfg["realtime_ws_url"] = str(p["realtime_ws_url"]).strip()
            if "mirrors" in p:                          # backup download routes for updates
                cfg["mirrors"] = " ".join(str(p["mirrors"]).split())
                if not cfg["mirrors"]:
                    cfg.pop("mirrors")
            config.save(cfg)
            return self._json({"ok": True})
        if route == "/api/fitness":
            try:
                return self._json({"plan": fitness.plan(
                    str(p.get("sex", "")), float(p.get("age") or 0), float(p.get("height") or 0),
                    float(p.get("weight") or 0), float(p.get("target") or 0), str(p.get("activity", "")), p.get("limits") or [],
                    p.get("focus") or [], str(p.get("place", "")), str(p.get("level", "")), p.get("avoid") or [])})
            except (ValueError, TypeError) as e:
                return self._json({"error": str(e) if "请" in str(e) else "请把各项都填上数字。"})
        if route == "/api/selfcheck":  # every job tried once with the saved keys, against the real services
            def work(send):
                from . import selfcheck

                return selfcheck.run(send)
            return self._stream(work)
        if route == "/api/picture":    # a picture made from words by the image model
            def work(send):
                from . import picture

                data, mime = picture.generate(str(p.get("prompt", "")), str(p.get("shape", "方")), lambda m: send({"note": m}))
                job = secrets.token_urlsafe(8)
                folder = WORK / job
                folder.mkdir()
                dst = folder / ("fanyi-图片" + {"image/png": ".png", "image/webp": ".webp"}.get(mime, ".jpg"))
                dst.write_bytes(data)
                DOWNLOADS[job] = dst
                return {"image": f"/api/download/{job}?k={TOKEN}", "name": dst.name}
            return self._stream(work)
        if route == "/api/restore":    # settings from a backup file made on this or another device
            cfg = p.get("config")
            if not isinstance(cfg, dict) or not all(isinstance(cfg.get(k, {}), dict) for k in ("keys", "route", "models", "urls")):
                return self._json({"error": "这不是 fanyi 的备份文件，或者文件不完整。"})
            cfg = config.migrate(cfg)
            cfg["keys"] = {k: str(v).strip() for k, v in (cfg.get("keys") or {}).items() if k in config.PROVIDERS and str(v).strip()}
            if p.get("keep_keys"):         # the backup was made without keys: keep the ones this device has
                cfg["keys"] = {**config.saved_keys(config.load()), **cfg["keys"]}
            config.save(cfg)
            from . import recipes

            return self._json({"ok": True, "keys": len(cfg["keys"]), "recipes": recipes.restore_mine(p.get("recipes"))})
        if route == "/api/savefile":   # text made in the page (a subtitle file) becomes a download like any other
            text = str(p.get("text", ""))
            if not text.strip() or len(text) > 4_000_000:
                return self._json({"error": "没有可保存的内容。"})
            job = secrets.token_urlsafe(8)
            folder = WORK / job
            folder.mkdir()
            dst = folder / safe_name(str(p.get("name") or "fanyi.txt"))
            dst.write_text(text, encoding="utf-8")
            DOWNLOADS[job] = dst
            return self._json({"download": f"/api/download/{job}?k={TOKEN}", "name": dst.name})
        if route == "/api/share":
            # iPhone: a web view cannot download, so hand the file to the system share sheet.
            from . import mobile

            path = DOWNLOADS.get(str(p.get("job", "")))
            if not path or not path.is_file():
                return self._json({"error": "文件已不存在，请重新翻译一次。"})
            if mobile.share_hook is None:
                return self._json({"error": "这台设备不支持分享面板。"})
            mobile.share_hook(str(path))
            return self._json({"ok": True})
        if route == "/api/open":
            # iPhone: links to other sites cannot open inside the app's own page, so the app passes them to Safari.
            from . import mobile

            link = str(p.get("url", ""))
            if not link.startswith(("https://", "http://")) or len(link) > 2000:
                return self._json({"error": "这个地址打不开。"})
            if mobile.open_hook is None:
                return self._json({"error": "这台设备不需要这样打开链接。"})
            mobile.open_hook(link)
            return self._json({"ok": True})
        if route == "/api/screens":
            # iPhone, for the glasses check: the phone's own screen and any other it drives, [{w, h, hz, main}].
            from . import mobile

            if mobile.screens_hook is None:
                return self._json({"screens": None})
            try:
                return self._json({"screens": mobile.screens_hook()})
            except Exception as e:  # the check says it could not read them; nothing else depends on it
                return self._json({"screens": None, "error": str(e)[:200]})
        if route == "/api/awake":
            # iPhone: keep the screen on while the cook follows a recipe or the user trains (the page's own wake lock
            # does not work in every version of the system web view).
            from . import mobile

            if mobile.awake_hook is None:
                return self._json({"ok": False})
            mobile.awake_hook(bool(p.get("on")))
            return self._json({"ok": True})
        if route == "/api/call/token":
            try:
                return self._json(realtime_token(p))
            except TranslationError as e:
                return self._json({"error": str(e)})
        if route == "/api/test":
            def work(send):
                prov = p.get("provider", "")
                if prov:  # test one provider's key, whatever job it ends up doing
                    cfg = config.load()
                    info = config.PROVIDERS.get(prov) or {}
                    model = info.get("text") or (cfg.get("models") or {}).get("text", "")
                    if prov == "doubao_voice":   # not a chat service: try the two credentials on the voice service itself
                        from . import doubao

                        try:
                            return {"reply": doubao.check(config.saved_keys(cfg).get(prov, ""), config.resolve().get("doubao_ws_url", ""))}
                        except (ValueError, RuntimeError) as e:
                            raise TranslationError(str(e)) from e
                    if prov == "custom" and not config.base_url_of(prov, cfg):
                        raise TranslationError("还没有填接口地址。")
                    if not model:
                        return {"skipped": "这家没有默认的模型名：请在下面“分工”里给“大脑”填上模型名，再保存一次就会测试"}
                    settings = dict(config.resolve(), base_url=config.base_url_of(prov, cfg),
                                    api_key=config.saved_keys(cfg).get(prov, ""), model=model)
                    eng = Engine(Options(), settings=settings)
                else:
                    eng = Engine(Options())
                reply = eng.complete("You are a connection test.", "Reply with the single word: OK")
                return {"reply": reply.strip()[:80]}
            return self._stream(work)
        if route == "/api/translate":
            def work(send):
                text = p.get("text", "")
                if not text.strip():
                    raise TranslationError("请输入要翻译的内容。")
                eng = make_engine(p)
                alt = int(p.get("alt") or 1)
                if alt > 1 or p.get("notes"):
                    return {"versions": eng.translate_versions(text, max(1, alt), bool(p.get("notes")))}
                if len(text) > 6000:
                    send({"t": translate_long_text(eng, text, progress=lambda d, n: send({"p": f"{d}/{n}"}))})
                else:
                    eng.translate(text, on_text=lambda t: send({"t": t}))
            return self._stream(work)
        if route == "/api/recipe/make":                  # a dish the collection does not have, written by the cook's own model
            def work(send):
                from . import dishes, recipes

                dish = " ".join(str(p.get("dish", "")).split())
                return recipes.compose(Engine(Options()), dish, str(p.get("wishes", "")), bool(p.get("diet")),
                                       note=lambda t: send({"note": t}), about=dishes.about(dish, str(p.get("cuisine", ""))) or dishes.about(dish))
            return self._stream(work)
        if route == "/api/recipe/remove":
            from . import recipes

            return self._json({"ok": recipes.remove_mine(str(p.get("id", "")))})
        if route == "/api/roadmap":
            try:
                if not str(p.get("subject", "")).strip():
                    raise TranslationError("请先选择或填写想学什么。")
                eng = Engine(Options())
                if p.get("kind") == "plan":
                    return self._json({"stages": eng.plan(str(p["subject"]), p.get("level", ""))})
                return self._json({"stages": eng.roadmap(p["subject"], p.get("level", ""))})
            except TranslationError as e:
                return self._json({"error": str(e)})
        if route == "/api/learn":
            def work(send):
                subject = str(p.get("subject", ""))
                Engine(Options()).teach(subject, p.get("level", ""), p.get("messages") or [],
                                        on_text=lambda t: send({"t": t}),
                                        brief=courses.brief(subject, str(p.get("lesson", ""))))
            return self._stream(work)
        if route == "/api/code":
            def work(send):
                src = p.get("source", "")
                if not src.strip():
                    raise TranslationError("请输入内容。")
                eng = Engine(Options(instructions=p.get("instructions", "")))
                emit = lambda t: send({"t": t})
                mode = p.get("mode")
                if mode == "explain":
                    eng.explain_code(src, p.get("human") or "简体中文", on_text=emit)
                elif mode == "convert":
                    eng.convert_code(src, p.get("from_lang", ""), p.get("lang") or "Python", on_text=emit)
                else:
                    eng.generate_code(src, p.get("lang") or "Python", on_text=emit)
            return self._stream(work)
        if route == "/api/update":
            return self._stream(lambda send: {"message": update.run()})
        if route == "/api/update/install":   # a downloaded package fetches the new one, checks it and installs it
            return self._stream(lambda send: update.install(send))
        self.send_error(404)

    def _live(self, q: dict, raw: bytes, send) -> dict:
        """One spoken sentence from the microphone: recognise it, then translate."""
        from .audio import TRANSCRIPT_NOTE, transcribe

        if len(raw) < 1000:
            return {"skip": True}
        ext = Path(safe_name(q.get("name", ""))).suffix or ".webm"
        with tempfile.NamedTemporaryFile(dir=WORK, suffix=ext, delete=False) as f:
            f.write(raw)
            src = Path(f.name)
        try:
            try:
                segs, _ = transcribe(src, q.get("whisper") or "small", q.get("speech_lang") or None,
                                     None, lambda m: send({"src": m}))
            except TranslationError as e:
                if "没有识别到语音" in str(e):
                    return {"skip": True}
                raise
        finally:
            src.unlink(missing_ok=True)
        text = " ".join(s.text for s in segs).strip()
        if not text:
            return {"skip": True}
        send({"src": text})
        eng = make_engine(q)
        eng.opts.instructions = (
            TRANSCRIPT_NOTE + " This is live speech: translate this one utterance now, briefly and naturally."
        )
        eng.translate(text, context=q.get("context", ""), on_text=lambda t: send({"t": t}))
        return {}

    def _upload(self, route: str, q: dict, raw: bytes, send) -> dict:
        if not raw:
            raise TranslationError("没有收到文件。")
        job = secrets.token_urlsafe(8)
        folder = WORK / job
        folder.mkdir()
        src = folder / safe_name(q.get("name", ""))
        src.write_bytes(raw)
        eng = make_engine(q)
        tag = "translated" if eng.opts.target == AUTO_TARGET else name_part(eng.opts.target)
        prog = lambda d, n: send({"p": f"翻译中 {d}/{n}"})

        if route == "/api/file":
            dst = default_output(src, tag)
            translate_file(eng, src, dst, progress=prog)
        else:
            from .audio import TRANSCRIPT_NOTE, to_srt, transcribe

            send({"p": "正在识别语音…"})
            segs, lang = transcribe(
                src, q.get("whisper") or "small", q.get("speech_lang") or None,
                lambda d, n: send({"p": f"识别中 {min(100, int(d / n * 100)) if n else 0}%"}),
                lambda m: send({"p": m}),
            )
            original = [s.text for s in segs]
            no_tr = q.get("no_translate") == "1"
            bilingual = q.get("bilingual") == "1" and not no_tr
            if no_tr:
                main, second, tag = original, None, name_part(lang)
            else:
                eng.opts.instructions = (TRANSCRIPT_NOTE + "\n" + eng.opts.instructions).strip()
                tr = translate_many(eng, original, progress=prog)
                main, second = (original, tr) if bilingual else (tr, None)
            srt = q.get("srt") == "1"
            if srt:
                out = to_srt(segs, main, second)
            elif second:
                out = "\n".join(f"{o}\n{t}\n" for o, t in zip(main, second))
            else:
                out = "\n".join(main) + "\n"
            dst = folder / f"{src.stem}.{tag}.{'srt' if srt else 'txt'}"
            dst.write_text(out, encoding="utf-8")
            # The timed lines themselves, so the page can play the recording with subtitles.
            translated = [] if no_tr else (second if bilingual else main)
            send({"preview": out[:20000], "lang": lang, "cues": [
                {"s": round(g.start, 2), "e": round(max(g.end, g.start + 0.4), 2), "src": original[i], "dst": translated[i] if translated else ""}
                for i, g in enumerate(segs)][:4000]})
        DOWNLOADS[job] = dst
        return {"download": f"/api/download/{job}?k={TOKEN}", "name": dst.name}


class LocalServer(ThreadingHTTPServer):
    """The page's server. It skips the reverse name lookup that the standard class does when it starts.

    That lookup asks the network for the name of this machine's own address. On
    some Macs it takes about half a minute to give up, and nothing needs the answer.
    """

    daemon_threads = True

    def server_bind(self):
        import socketserver

        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address[:2]


def app_command(url: str) -> list[str] | None:
    """Command that opens `url` in a chromeless window, using Chrome or Edge if installed."""
    import os
    import shutil
    import sys

    names = ["msedge", "chrome", "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge"]
    paths = []
    if sys.platform == "win32":
        for root in (os.environ.get("PROGRAMFILES"), os.environ.get("PROGRAMFILES(X86)"), os.environ.get("LOCALAPPDATA")):
            if root:
                paths += [os.path.join(root, r"Microsoft\Edge\Application\msedge.exe"),
                          os.path.join(root, r"Google\Chrome\Application\chrome.exe")]
    elif sys.platform == "darwin":
        paths += ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                  "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
    exe = next((p for p in paths if os.path.isfile(p)), None) or next((w for w in map(shutil.which, names) if w), None)
    return [exe, f"--app={url}", "--window-size=1280,860"] if exe else None


def serve(port: int = 8765, open_browser: bool = True, lan: bool = False, app_window: bool = False) -> None:
    global LAN, WS_PORT, TOKEN
    from . import bridge

    host, ctx, ip = "127.0.0.1", None, "127.0.0.1"
    if lan:
        from .lan import local_ip, print_qr, ssl_context

        ip = local_ip()
        ctx = ssl_context(ip)
        host, LAN = "0.0.0.0", True
        TOKEN = secrets.token_urlsafe(9)  # shorter: it travels in a link typed or scanned on a phone
    httpd = None
    for p in [port] + list(range(port + 2, port + 40, 2)) + [0]:
        try:
            httpd = LocalServer((host, p), Handler)
            break
        except OSError:
            continue
    if ctx:
        httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)
    port = httpd.server_address[1]
    WS_PORT = bridge.start(host, port + 1, TOKEN, call_instructions, ctx)
    if lan:
        url = f"https://{ip}:{port}/?k={TOKEN}"
        print(f"fanyi 界面已启动。手机和这台电脑连同一个 Wi-Fi，用手机扫码或打开：\n\n  {url}\n")
        print_qr(url)
        print(f"首次打开手机会提示“连接不是私密连接”，这是因为证书是本机自己生成的，选择“继续访问”即可。\n"
              f"通话功能还需要在手机上先打开一次 https://{ip}:{WS_PORT}/ 并同样选择继续。\n按 Ctrl+C 退出。")
    else:
        url = f"http://127.0.0.1:{port}/"
        print(f"fanyi 界面已启动：{url}\n按 Ctrl+C 退出。", flush=True)
        cmd = app_command(url) if app_window else None
        if cmd:
            import subprocess
            threading.Timer(0.5, lambda: subprocess.Popen(cmd)).start()
        elif open_browser:
            if app_window:
                print("没有找到 Chrome 或 Edge，改用默认浏览器打开。")
            threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n已退出。")
    finally:
        httpd.server_close()
