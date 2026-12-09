"""Offline tests: the model is replaced by a fake, no API key needed."""
import json
import re
from pathlib import Path

import docx
import pytest

from fanyi import formats
from fanyi.cli import main
from fanyi.engine import Engine, Options, TranslationError, extract_json, strip_code_fence, strip_think


class Fake(Engine):
    """Upper-cases text instead of translating; records prompts."""

    def __init__(self, opts=None, drop_first=False):
        super().__init__(opts or Options(), client=object(), settings={"base_url": "x", "api_key": "", "model": "m", "provider": ""})
        self.log = []
        self.drop_first = drop_first

    def complete(self, system, user, *, json_mode=False, on_text=None):
        self.log.append((system, user))
        if json_mode and "<segments>" in user:
            segs = json.loads(re.search(r"<segments>\n(.*?)\n</segments>", user, re.S).group(1))
            if self.drop_first and len(segs) > 1:
                self.drop_first = False
                segs = segs[1:]
            return json.dumps({"segments": [{"id": s["id"], "text": s["text"].upper()} for s in segs]})
        if json_mode:
            return json.dumps({"versions": [{"translation": "A", "approach": "x"}], "notes": ["n"]})
        m = re.search(r"<source_text>\n(.*?)\n</source_text>", user, re.S)
        out = m.group(1).upper() if m else "BRIEF"
        if on_text:
            on_text(out)
        return out


def test_chunks_roundtrip():
    text = "\n\n".join(f"para {i} " + "x" * 500 for i in range(40)) + "\n\n```\na\n\nb\n```\n"
    chunks = formats.split_chunks(text, 2000)
    assert "".join(chunks) == text and len(chunks) > 5
    assert sum("```" in c for c in chunks) == 1  # fence not split


def test_long_text_keeps_order_and_whitespace():
    text = "\n\n".join(f"p{i} " + "y" * 3000 for i in range(6)) + "\n"
    e = Fake()
    assert formats.translate_long_text(e, text) == text.upper()
    assert e.brief == "BRIEF"


def test_segments_retry_missing():
    e = Fake(drop_first=True)
    assert e.translate_segments(["a", "", "b", "c"]) == ["A", "", "B", "C"]


def test_srt():
    srt = "1\n00:00:01,000 --> 00:00:02,000\nhello\nworld\n\n2\n00:00:03,000 --> 00:00:04,000\nbye\n"
    out = formats.translate_subtitles(Fake(), srt)
    assert out == srt.replace("hello\nworld", "HELLO\nWORLD").replace("bye", "BYE")


def test_docx(tmp_path):
    d = docx.Document()
    d.add_heading("title", 1)
    p = d.add_paragraph("plain ")
    p.add_run("bold").bold = True
    t = d.add_table(rows=1, cols=2)
    t.cell(0, 0).text, t.cell(0, 1).text = "c1", "c2"
    src, dst = tmp_path / "a.docx", tmp_path / "b.docx"
    d.save(src)
    formats.translate_file(Fake(), src, dst)
    r = docx.Document(dst)
    assert [p.text for p in r.paragraphs] == ["TITLE", "PLAIN BOLD"]
    assert r.paragraphs[0].style.name == "Heading 1"
    assert [c.text for c in r.tables[0].rows[0].cells] == ["C1", "C2"]


def test_glossary_and_prompt(tmp_path):
    g = tmp_path / "g.csv"
    g.write_text("# c\n芯片,chip\n晶圆,wafer\n", encoding="utf-8")
    e = Fake(Options(glossary=formats.load_glossary(g), domain="半导体", target="English"))
    s = e.system_prompt()
    assert "芯片 => chip" in s and "半导体" in s and "English" in s


def test_review_makes_second_call():
    e = Fake(Options(review=True))
    e.translate("hi")
    assert len(e.log) == 2 and "draft_translation" in e.log[1][1]


def test_strip_fence():
    assert strip_code_fence("```python\nprint(1)\n```") == "print(1)"
    assert strip_code_fence("x = 1") == "x = 1"


def test_cli(monkeypatch, capsys, tmp_path):
    monkeypatch.setattr("fanyi.cli.Engine", lambda o: Fake(o))
    assert main(["text", "hello", "-t", "zh"]) == 0
    assert capsys.readouterr().out == "HELLO\n"
    f = tmp_path / "a.md"
    f.write_text("# hi\n\ntext\n", encoding="utf-8")
    assert main(["file", str(f), "-t", "en"]) == 0
    assert (tmp_path / "a.en.md").read_text() == "# HI\n\nTEXT\n"
    assert main(["file", str(tmp_path / "nope.txt")]) == 1
    c = tmp_path / "a.c"
    c.write_text("int main(){}\n")
    assert main(["code", str(c)]) == 1  # file needs --to or --explain
    z = tmp_path / "a.zig"
    z.write_text("// hi\n")
    assert main(["file", str(z)]) == 0 and (tmp_path / "a.translated.zig").exists()
    (tmp_path / "b.bin").write_bytes(b"\0\1\2")
    assert main(["file", str(tmp_path / "b.bin")]) == 1


def test_audio(monkeypatch, capsys, tmp_path):
    from fanyi import audio

    segs = [audio.Segment(0, 1.5, "hello"), audio.Segment(3661.25, 3662, "bye")]
    monkeypatch.setattr(audio, "transcribe", lambda *a, **k: (segs, "en"))
    monkeypatch.setattr("fanyi.cli.Engine", lambda o: Fake(o))
    f = tmp_path / "a.mp3"
    f.write_bytes(b"x")
    assert main(["audio", str(f), "-t", "zh"]) == 0
    assert capsys.readouterr().out == "HELLO\nBYE\n"
    assert main(["audio", str(f), "-t", "zh", "--srt", "--bilingual"]) == 0
    assert (tmp_path / "a.zh.srt").read_text() == (
        "1\n00:00:00,000 --> 00:00:01,500\nhello\nHELLO\n\n"
        "2\n01:01:01,250 --> 01:01:02,000\nbye\nBYE\n"
    )
    assert main(["audio", str(f), "--no-translate"]) == 0
    assert capsys.readouterr().out == "hello\nbye\n"


def test_reply_cleanup():
    assert strip_think("<think>hmm</think>\n你好") == "你好"
    assert strip_think("<thi") == "" and strip_think("<think>still") == ""
    assert strip_think("a < b") == "a < b"
    assert extract_json('<think>x</think>```json\n{"a": 1}\n```') == {"a": 1}
    with pytest.raises(ValueError):
        extract_json("no json")


def test_plain_reasons_and_newcomer_paths(capsys):
    """Things a first-time user runs into: network errors in plain words, a bare command, the learn command."""
    import argparse

    from fanyi import cli, fitness, http

    assert "找不到这个地址" in http.reason_zh(OSError("[Errno -2] Name or service not known"))
    assert "超时" in http.reason_zh(TimeoutError("timed out")) and "拒绝" in http.reason_zh(OSError("[Errno 111] Connection refused"))
    assert cli.main([]) == 0 and "fanyi ui" in capsys.readouterr().out                      # no command: help, not an error
    assert cli.make_options(argparse.Namespace(model="")).instructions == ""                # the learn command has no --instructions
    for kwargs, word in (({"age": 10}, "14 到 100"), ({"height_cm": 17}, "厘米"), ({"weight_kg": 900}, "公斤")):
        args = dict(sex="男", age=30, height_cm=175, weight_kg=80, target_kg=70)
        args.update(kwargs)
        try:
            fitness.plan(**args)
        except ValueError as e:
            assert word in str(e)
        else:
            raise AssertionError("accepted " + str(kwargs))


def test_deleting_a_key_drops_what_was_pinned_to_it():
    from fanyi import config

    cfg = {"keys": {"openai": "k1", "deepseek": "k2"}, "route": {"text": "openai"}, "models": {"text": "my-model"}}
    assert config.assign("text", cfg)["model"] == "my-model"
    # what the settings handler does when a key is removed
    for role in list(config.ORDER):
        if config.assign(role, cfg)["provider"] == "openai":
            cfg["models"].pop(role, None)
            if cfg["route"].get(role) == "openai":
                cfg["route"].pop(role, None)
    cfg["keys"].pop("openai")
    got = config.assign("text", cfg)
    assert got["provider"] == "deepseek" and got["model"] == config.PROVIDERS["deepseek"]["text"]


def test_iphone_file_formats(tmp_path, monkeypatch):
    """Files an iPhone produces: clear guidance for the ones that cannot be translated, and .mov goes to the cloud as .mp4."""
    from fanyi import audio, formats, http

    pages = tmp_path / "报告.pages"
    pages.write_bytes(b"PK\x03\x04" + b"\0" * 50)
    assert "Pages" in formats.wrong_place(pages) and "导出" in formats.wrong_place(pages)
    key_text = tmp_path / "server.key"
    key_text.write_text("-----BEGIN PRIVATE KEY-----\n")
    assert formats.wrong_place(key_text) == ""                      # a text file that only shares the extension
    assert "识图" in formats.wrong_place(tmp_path / "IMG_0042.HEIC")
    assert "语音" in formats.wrong_place(tmp_path / "新录音 3.m4a") and "语音" in formats.wrong_place(tmp_path / "IMG_0101.MOV")
    assert "另存为" in formats.wrong_place(tmp_path / "old.doc")
    assert formats.wrong_place(tmp_path / "main.py") == "" and formats.wrong_place(tmp_path / "notes.txt") == ""

    sent = {}

    def fake(base, key, model, name, data, language=None, timeout=600):
        sent["name"] = name
        return {"text": "你好", "duration": 1.0, "language": "zh"}

    monkeypatch.setattr(http, "transcribe", fake)
    clip = tmp_path / "IMG_0101.MOV"
    clip.write_bytes(b"\0" * 64)
    segs, lang = audio.transcribe_cloud(clip, {"speech_base_url": "http://x/v1", "base_url": "", "speech_api_key": "k", "api_key": "", "speech_model": "m"})
    assert sent["name"] == "IMG_0101.mp4" and segs[0].text == "你好"
    import builtins

    real = builtins.__import__
    monkeypatch.setattr(builtins, "__import__", lambda n, *a, **k: (_ for _ in ()).throw(ImportError(n)) if n == "faster_whisper" else real(n, *a, **k))
    monkeypatch.setenv("FANYI_PLATFORM", "ios")           # on an iPhone the advice must not be a command to type
    with pytest.raises(Exception) as e:
        audio.transcribe_local(clip)
    assert "iPhone" in str(e.value) and "pip install" not in str(e.value)


def test_update_check_per_download(monkeypatch):
    """The update check compares the installed package with what is published and points at the right file."""
    import io
    import json as js
    import tomllib

    import fanyi
    from fanyi import update

    root = Path(__file__).resolve().parent.parent
    assert tomllib.loads((root / "pyproject.toml").read_text())["project"]["version"] == fanyi.__version__
    assert tomllib.loads((root / "ios" / "pyproject.toml").read_text())["tool"]["briefcase"]["version"] == fanyi.__version__
    assert fanyi.RELEASE_REPO and fanyi.CHANNEL == "" and fanyi.BUILD == 0          # the source tree is not a package

    seen = {}

    def published(version, build, files):
        def opener(req, timeout=0):
            seen["url"] = req.full_url
            body = {"body": f"说明\nfanyi-version: {version} build {build}\n", "assets": [{"name": n, "browser_download_url": "https://dl/" + n} for n in files]}
            return io.BytesIO(js.dumps(body).encode())
        monkeypatch.setattr(update.urllib.request, "urlopen", opener)

    monkeypatch.setattr(update, "CHANNEL", "windows")
    monkeypatch.setattr(update, "BUILD", 5)
    published(fanyi.__version__, 6, ["fanyi-setup.exe", "fanyi.exe", "fanyi-mac.dmg"])
    got = update.check()
    assert got["newer"] and got["url"] == "https://dl/fanyi-setup.exe" and "第 6 次构建" in got["latest"] and not got["pip"] and "desktop-latest" in seen["url"]
    published(fanyi.__version__, 5, ["fanyi-setup.exe"])
    assert not update.check()["newer"]                                              # the same build is not an update
    monkeypatch.setattr(update, "CHANNEL", "android")
    published("99.0.0", 1, ["fanyi.apk"])
    got = update.check()
    assert got["newer"] and got["url"] == "https://dl/fanyi.apk" and "android-latest" in seen["url"] and "覆盖" in got["how"]
    monkeypatch.setattr(update, "CHANNEL", "mac")                                   # a Mac package carried over from build 3
    monkeypatch.setattr(update, "BUILD", 3)

    def carried(req, timeout=0):
        return io.BytesIO(js.dumps({"body": f"fanyi-version: {fanyi.__version__} build 9\nfanyi-version-mac: {fanyi.__version__} build 3\nfanyi-version-mac-intel: {fanyi.__version__} build 9\n",
                                    "assets": [{"name": "fanyi-mac.dmg", "browser_download_url": "https://dl/fanyi-mac.dmg"}]}).encode())
    monkeypatch.setattr(update.urllib.request, "urlopen", carried)
    assert not update.check()["newer"]                                              # nothing newer for this kind of Mac
    monkeypatch.setattr(update, "CHANNEL", "mac-intel")
    assert update.check()["newer"] and "第 9 次构建" in update.check()["latest"]
    monkeypatch.setattr(update, "CHANNEL", "android")
    published("99.0.0", 1, ["fanyi.apk"])
    with pytest.raises(TranslationError):                                           # a package is never updated with pip
        update.run()
    monkeypatch.setattr(update, "CHANNEL", "")
    monkeypatch.setattr(update, "BUILD", 0)
    published(fanyi.__version__, 40, [])
    assert not update.check()["newer"] and update.check()["pip"]                    # pip only knows versions
    published("99.0.0", 1, [])
    assert update.check()["newer"]

    def broken(req, timeout=0):
        raise OSError("no network")
    monkeypatch.setattr(update.urllib.request, "urlopen", broken)
    got = update.check()
    assert got["error"] and got["page"].endswith("/releases") and not got["newer"]
    monkeypatch.setattr(update.urllib.request, "urlopen", lambda req, timeout=0: io.BytesIO(b'{"body": "no stamp"}'))
    assert "版本号" in update.check()["error"]


def test_spoken_commands(monkeypatch, tmp_path):
    """Sound goes to an offline recogniser piece by piece; a chosen phrase in what it hears is reported once."""
    import json as js
    import sys
    import types

    from fanyi import audio, wake

    assert wake.match("请 开始 翻译 吧", ["开始翻译"]) == "开始翻译" and wake.match("我们开始吧", ["开始翻译"]) == ""
    assert wake.match("Please start translating, now!", ["start translating"]) == "start translating"
    assert wake.match("start translate in", ["start translating"]) == "start translating"      # one slip in a long phrase
    assert wake.match("it is good", ["go"]) == "" and wake.match("结束", ["结束翻译"]) == ""        # too short, or only half said
    assert wake.split_phrases("开始翻译，开始 翻译; go ahead") == ["开始翻译", "开始 翻译", "go ahead"]
    # The two commands are nearly the same words: the one that was really said must win.
    assert wake.decide("that is all for today stop translating please", ["start translating"], ["stop translating"]) == "stop"
    assert wake.decide("please start translating now", ["start translating"], ["stop translating"]) == "start"
    assert wake.decide("the weather is nice today", ["start translating"], ["stop translating"]) == ""
    assert wake.decide("现在 开始 翻译", ["开始翻译"], ["结束翻译"]) == "start" and wake.decide("好 结束 翻译", ["开始翻译"], ["结束翻译"]) == "stop"
    assert wake.decide("go go go", ["go go"], ["go go"]) == ""                                   # the same phrase for both: neither

    # Stand-in for the vosk package: each recogniser "hears" a scripted line once enough sound has arrived.
    script = [["", "开始", "开始 翻译"], ["", "今天 天气", "结束 翻译"]]
    made = []

    class Recognizer:
        def __init__(self, model, rate):
            assert rate == 16000 and model.path.endswith("vosk-model-small-cn-0.22")
            self.lines, self.n = script[min(len(made), len(script) - 1)], 0
            made.append(self)

        def AcceptWaveform(self, pcm):
            self.n += len(pcm)
            return False

        def PartialResult(self):
            return js.dumps({"partial": self.lines[min(len(self.lines) - 1, self.n // 8000)]})

    fake = types.SimpleNamespace(Model=lambda path: types.SimpleNamespace(path=path), KaldiRecognizer=Recognizer, SetLogLevel=lambda n: None)
    monkeypatch.setitem(sys.modules, "vosk", fake)
    monkeypatch.delenv("FANYI_ANDROID", raising=False)
    monkeypatch.setenv("FANYI_DATA", str(tmp_path))
    (tmp_path / "speech" / "vosk-model-small-cn-0.22" / "am").mkdir(parents=True)     # the model is "already downloaded"
    assert wake.available() == "vosk" and wake.prepare("zh") == "ok"
    assert audio.vosk_model("zh").parent == tmp_path / "speech"

    piece = b"\0" * 8000
    seen = [wake.feed("s1", piece, "zh", "开始翻译", "结束翻译") for _ in range(6)]
    assert [(g["heard"], g["hit"]) for g in seen] == [("开始", ""), ("开始翻译", "start"), ("今天天气", ""), ("结束翻译", "stop"), ("今天天气", ""), ("结束翻译", "stop")]
    assert len(made) == 3                                   # a fresh recogniser after each command, so it is not reported twice
    wake.close("s1")
    monkeypatch.setitem(sys.modules, "vosk", None)          # the package is not installed
    assert wake.available() == "" and "error" in wake.feed("s2", piece, "zh", "a", "b")


def test_update_downloads_checks_and_hands_over(monkeypatch, tmp_path):
    """ "Update now": the package is fetched (a broken connection is picked up where it stopped), compared with
    the published checksum, and only then handed to the installer."""
    import importlib.util
    import threading

    from fanyi import update

    spec = importlib.util.spec_from_file_location("fake_release", Path(__file__).resolve().parent.parent / "desktop" / "fake_release.py")
    fake = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fake)
    package = tmp_path / "published" / "fanyi.apk"
    package.parent.mkdir()
    package.write_bytes(bytes(range(256)) * 9000)                    # 2.3 MB
    httpd = fake.serve(0, [str(package)], signer="ab" * 32, drop=2)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        monkeypatch.setenv("FANYI_RELEASE_API", f"http://127.0.0.1:{httpd.server_address[1]}")
        monkeypatch.setenv("FANYI_DATA", str(tmp_path / "data"))
        monkeypatch.setattr(update, "CHANNEL", "android")
        monkeypatch.setattr(update, "BUILD", 7)
        monkeypatch.setattr(update.time, "sleep", lambda s: None)
        info = update.check()
        assert info["newer"] and info["install"] and info["size"] == package.stat().st_size and len(info["sha256"]) == 64
        assert info["signer"] == "ab" * 32 and "演练用的新版本" in info["notes"] and "fanyi-version" not in info["notes"]
        seen = []
        got = update.install(seen.append)
        assert Path(got["apk"]).read_bytes() == package.read_bytes() and got["signer"] == "ab" * 32
        assert any(m.get("total") == package.stat().st_size and m.get("got") == m.get("total") for m in seen)
        assert sum("206" in line for line in fake.LOG) >= 2, fake.LOG     # the two cut-off downloads were resumed, not restarted
        # A file that is not what was published is thrown away, and nothing is handed over.
        good = info["sha256"]
        monkeypatch.setattr(fake, "digest", lambda path: "0" * 64)
        with pytest.raises(TranslationError, match="没能下载"):
            update.install()
        assert not list((tmp_path / "data" / "update").glob("fanyi.apk*"))
        monkeypatch.setattr(fake, "digest", lambda path: good)
        # A package that cannot install itself is pointed to the download instead.
        monkeypatch.setattr(update, "CHANNEL", "ios")
        assert not update.check()["install"]
        monkeypatch.setattr(update, "CHANNEL", "windows-portable")
        with pytest.raises(TranslationError, match="不能自动安装"):
            update.install()
        # Up to date: nothing is downloaded.
        monkeypatch.setattr(update, "CHANNEL", "android")
        fake.VERSION = "0.0.1 build 1"
        assert "已经是最新版本" in update.install()["message"]
    finally:
        httpd.shutdown()



def test_update_uses_a_backup_route_only_for_a_checked_file(monkeypatch, tmp_path):
    """When the publisher's own download does not work, "update now" fetches the package over a backup route the
    user has set. What comes over it must match the checksum the publisher gave; without one the route is not used."""
    import importlib.util
    import threading

    from fanyi import update

    spec = importlib.util.spec_from_file_location("fake_release", Path(__file__).resolve().parent.parent / "desktop" / "fake_release.py")
    fake = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fake)
    package = tmp_path / "published" / "fanyi.apk"
    package.parent.mkdir()
    package.write_bytes(bytes(range(256)) * 3000)
    httpd = fake.serve(0, [str(package)], signer="ab" * 32)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{httpd.server_address[1]}"
    try:
        monkeypatch.setenv("FANYI_RELEASE_API", base)
        monkeypatch.setenv("FANYI_DATA", str(tmp_path / "data"))
        monkeypatch.setenv("FANYI_CONFIG", str(tmp_path / "config.json"))
        monkeypatch.setattr(update, "CHANNEL", "android")
        monkeypatch.setattr(update, "BUILD", 7)
        monkeypatch.setattr(update.time, "sleep", lambda s: None)
        # which addresses count: https ones, and this machine for a rehearsal; nothing else
        monkeypatch.setenv("FANYI_MIRRORS", f"ftp://x/ http://evil.example/ https://a.example/ https://b.example/{{url}}?x=1 {base}/mirror/")
        assert update.mirrors() == ["https://a.example/", "https://b.example/{url}?x=1", f"{base}/mirror/"]
        assert update.routes("https://h/f.apk", "ab") == ["https://h/f.apk", "https://a.example/https://h/f.apk", "https://b.example/https://h/f.apk?x=1", f"{base}/mirror/https://h/f.apk"]
        assert update.routes("https://h/f.apk", "") == ["https://h/f.apk"]              # no published checksum: the publisher only
        monkeypatch.setenv("FANYI_MIRRORS", f"{base}/mirror/")
        # 1. the publisher's download works: the backup route is not touched
        got = update.install()
        assert Path(got["apk"]).read_bytes() == package.read_bytes() and not any("/mirror/" in line for line in fake.LOG)
        # 2. it does not: the package comes over the backup route, and is the published one
        Path(got["apk"]).unlink()                       # (a package that is already there is checked again, not fetched again)
        fake.DEAD, notes = True, []
        got = update.install(notes.append)
        assert Path(got["apk"]).read_bytes() == package.read_bytes() and any("/mirror/" in line for line in fake.LOG)
        assert any("换一条线路" in n.get("note", "") for n in notes)
        # 3. the backup route sends something else: thrown away, nothing handed over
        Path(got["apk"]).unlink()
        fake.BAD_MIRROR = True
        with pytest.raises(TranslationError, match="没能下载"):
            update.install()
        assert not list((tmp_path / "data" / "update").glob("fanyi.apk*"))
        # 4. the publisher gave no checksum: the backup route is not asked at all
        fake.BAD_MIRROR, before = False, sum("/mirror/" in line for line in fake.LOG)
        monkeypatch.setattr(fake, "digest", lambda path: "")
        with pytest.raises(TranslationError, match="没能下载"):
            update.install()
        assert sum("/mirror/" in line for line in fake.LOG) == before
        # 5. no backup route set: the message says where one can be set
        monkeypatch.setenv("FANYI_MIRRORS", "")
        with pytest.raises(TranslationError, match="备用下载线路"):
            update.install()
    finally:
        fake.DEAD = fake.BAD_MIRROR = False
        httpd.shutdown()



def test_the_publishers_own_mirror_carries_the_downloads_when_github_cannot_be_reached(monkeypatch, tmp_path):
    """The mirror folder holds the packages (each checked against its release page), what the pages say, and the
    download page. An app that has once read the mirror's address from the release notes can check for an update
    and fetch it from there when GitHub is gone, and still throws away a package that is not the published one."""
    import functools
    import importlib.util
    import json
    import threading
    from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

    from fanyi import update

    def load(name):
        spec = importlib.util.spec_from_file_location(name, Path(__file__).resolve().parent.parent / "desktop" / f"{name}.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    fake, mirror = load("fake_release"), load("mirror")
    published = tmp_path / "published"
    published.mkdir()
    for name in ("fanyi.apk", "fanyi-setup.exe", "fanyi.exe", "fanyi-mac.dmg", "fanyi-mac-intel.dmg", "fanyi-unsigned.ipa", "ios-1-start.png"):
        (published / name).write_bytes(name.encode() * 5000)
    httpd = fake.serve(0, [str(f) for f in published.iterdir()], signer="ab" * 32)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    out = tmp_path / "mirror"
    out.mkdir()
    quiet = type("Quiet", (SimpleHTTPRequestHandler,), {"log_message": lambda *a: None})
    static = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(quiet, directory=str(out)))
    threading.Thread(target=static.serve_forever, daemon=True).start()
    api, there = f"http://127.0.0.1:{httpd.server_address[1]}", f"http://127.0.0.1:{static.server_address[1]}"
    try:
        monkeypatch.setenv("FANYI_RELEASE_API", api)
        monkeypatch.setenv("FANYI_DATA", str(tmp_path / "data"))
        monkeypatch.setenv("FANYI_CONFIG", str(tmp_path / "config.json"))
        monkeypatch.setenv("FANYI_MIRRORS", "")
        monkeypatch.setattr(update, "CHANNEL", "android")
        monkeypatch.setattr(update, "BUILD", 7)
        monkeypatch.setattr(update.time, "sleep", lambda s: None)
        # the folder: every package a user downloads, nothing else, each identical to the published one
        made = mirror.build(out, there)
        assert sorted(made) == sorted(["fanyi.apk", "fanyi-setup.exe", "fanyi.exe", "fanyi-mac.dmg", "fanyi-mac-intel.dmg", "fanyi-unsigned.ipa",
                                       "desktop-latest.json", "android-latest.json", "ios-latest.json", "index.html"])
        assert not (out / "ios-1-start.png").exists() and (out / "fanyi.apk").read_bytes() == (published / "fanyi.apk").read_bytes()
        page = json.loads((out / "android-latest.json").read_text(encoding="utf-8"))
        assert page["assets"][0]["browser_download_url"] == there + "/fanyi.apk" and "fanyi-version" in page["body"]
        assert not mirror.upload(out)                                   # no bucket given: only prepared
        # a package that is not what its page says stops everything
        monkeypatch.setattr(fake, "digest", lambda path: "0" * 64)
        (out / "fanyi.apk").unlink()
        with pytest.raises(SystemExit, match="does not match"):
            mirror.build(out, there)
        monkeypatch.undo()
        monkeypatch.setenv("FANYI_RELEASE_API", api)
        monkeypatch.setenv("FANYI_DATA", str(tmp_path / "data"))
        monkeypatch.setenv("FANYI_CONFIG", str(tmp_path / "config.json"))
        monkeypatch.setenv("FANYI_MIRRORS", "")
        monkeypatch.setattr(update, "CHANNEL", "android")
        monkeypatch.setattr(update, "BUILD", 7)
        monkeypatch.setattr(update.time, "sleep", lambda s: None)
        mirror.build(out, there)
        # 1. the notes do not name a mirror: the app knows none
        assert update.check()["mirror"] == "" and update.own_mirror() == ""
        # 2. they do: it is remembered, and used when the publisher's own download fails
        fake.MIRROR_LINE = "fanyi-mirror: " + there
        info = update.check()
        assert info["mirror"] == there and info["via"] == "" and update.own_mirror() == there
        assert update.routes(info["url"], info["sha256"], info["mirror"]) == [info["url"], there + "/fanyi.apk"]
        fake.DEAD = True
        got = update.install()
        assert Path(got["apk"]).read_bytes() == (published / "fanyi.apk").read_bytes()
        Path(got["apk"]).unlink()
        # 3. GitHub cannot be reached at all: the release is read from the mirror, and the package comes from it
        monkeypatch.setenv("FANYI_RELEASE_API", "http://127.0.0.1:9")
        info = update.check()
        assert info["newer"] and info["via"] == "mirror" and info["url"] == there + "/fanyi.apk" and len(info["sha256"]) == 64 and "演练用的新版本" in info["notes"]
        got = update.install()
        assert Path(got["apk"]).read_bytes() == (published / "fanyi.apk").read_bytes() and got["signer"] == "ab" * 32
        Path(got["apk"]).unlink()
        # 4. the mirror's package has been changed: it does not match the checksum and is not handed over
        (out / "fanyi.apk").write_bytes(b"x" * (out / "fanyi.apk").stat().st_size)
        with pytest.raises(TranslationError, match="没能下载"):
            update.install()
        assert not list((tmp_path / "data" / "update").glob("fanyi.apk*"))
        # 5. an app that never saw a mirror named has nowhere else to ask
        (tmp_path / "config.json").write_text("{}", encoding="utf-8")
        assert "连不上" in update.check()["error"]
        # only an https address (or this machine) is ever taken from the notes
        assert not update.MIRROR.search("fanyi-mirror: http://evil.example/x") and update.MIRROR.search("fanyi-mirror: https://dl.example.com/fanyi")
    finally:
        fake.DEAD, fake.MIRROR_LINE = False, ""
        httpd.shutdown()
        static.shutdown()



def test_the_plan_says_when_it_changed_the_target_and_fits_where_the_person_trains(monkeypatch):
    from fanyi import fitness, training, update

    act = list(fitness.ACTIVITY)[1]
    # a target below a healthy weight is replaced by the healthy minimum, and the plan says so, also when that turns it into a gain
    p = fitness.plan("女", 25, 165, 50, 42, act)
    assert p["mode"] == "增重" and any("低于健康下限" in w for w in p["warnings"])
    # at home nobody is sent swimming or onto a machine; in a gym they may be
    machines = {"游泳", "水中行走", "骑固定自行车", "椭圆机", "划船机", "手摇车（上肢功率车）"}
    for limits in ([], ["膝盖"], ["膝盖", "脚踝或足部", "髋部"], ["心肺或血压问题"]):
        for place in training.PLACES[:2]:
            p = fitness.plan("男", 30, 175, 85, 72.5, act, limits, [], place, "")
            moves = {i["move"] for d in p["programme"]["days"] for b in d["blocks"] for i in b["items"]}
            assert not moves & machines and p["exercise"]["cardio"], (limits, place, moves & machines)
        assert {c["name"] for c in fitness.plan("男", 30, 175, 85, 72.5, act, limits, [], training.PLACES[2], "")["exercise"]["cardio"]} & machines
    assert "跳绳" not in {e[0] for e in fitness.within_reach(fitness.EXERCISES, 0)} and "跳绳" in {e[0] for e in fitness.within_reach(fitness.EXERCISES, 1)}
    # when almost nothing else is left, the pool is offered and the note says a pool is needed
    few = fitness.within_reach([e for e in fitness.EXERCISES if e[0] in ("游泳", "快走")], 0)
    assert [e[0] for e in few] == ["快走", "游泳"] and "需要去泳池" in few[1][4]
    with pytest.raises(ValueError, match="请填写年龄"):
        fitness.plan("男", 0, 175, 85, 72, act)
    # a computer does not install by itself a package whose checksum the release page did not give
    monkeypatch.setattr(update, "CHANNEL", "windows")
    monkeypatch.setattr(update, "check", lambda: {"error": "", "newer": True, "install": True, "url": "https://x/fanyi-setup.exe", "sha256": "", "how": "", "current": "", "file": "fanyi-setup.exe"})
    with pytest.raises(TranslationError, match="没有公布安装包的校验值"):
        update.install()


def test_daily_plan_of_meals_and_training():
    """The health page: a week of meals that meets the plan's energy and protein, and a week of training made of
    standard exercises that respects where the person trains and what hurts."""
    from fanyi import fitness, menus, training

    # the library: every exercise can be looked up, explained and found as a video
    names = [m["name"] for m in training.MOVES]
    assert len(names) == len(set(names)) >= 60
    for m in training.library():
        assert len(m["how"]) == 3 and m["wrong"] and m["dose"]["起步"] and m["dose"]["进阶"], m["name"]
        assert [x["site"] for x in m["links"]] == ["哔哩哔哩", "抖音", "YouTube"] and all(x["url"].startswith("https://") for x in m["links"])
    for part in training.knowledge():                       # what is said about a body part points at real exercises
        assert part["part"] in training.FOCUS and part["look"] and len(part["train"]) >= 3 and part["mistakes"]
        assert all(mv in training.BY_NAME for r in part["regions"] for mv in r["moves"]), part["part"]
    assert {p["part"] for p in training.knowledge()} == set(training.FOCUS)

    def moves(prog):
        return [(d["day"], i["move"]) for d in prog["days"] for b in d["blocks"] if b["name"] == "力量" for i in b["items"]]

    for place in range(3):
        for level in (0, 1):
            for mode in ("减重", "增重"):
                prog = training.programme(mode, level, place, ["腹肌", "胸"], [], [("快走", ""), ("游泳", "")], 150, 30)
                assert len(prog["days"]) == 7 and prog["strength_days"] >= 3 and not prog["missing"]
                assert all(d["minutes"] <= 90 for d in prog["days"]), [d["minutes"] for d in prog["days"]]
                used = moves(prog)
                assert all(training.BY_NAME[m]["place"] <= place for _, m in used)             # nothing that needs equipment the person lacks
                assert level or all(training.BY_NAME[m]["level"] == 1 for _, m in used)        # a beginner gets beginner exercises
                per_day = {}
                for day, m in used:
                    per_day.setdefault(day, []).append(m)
                assert all(len(v) == len(set(v)) for v in per_day.values())                    # no exercise twice in a session
                assert sum(training.BY_NAME[m]["part"] in ("腹肌", "胸") for _, m in used) >= 6    # the chosen parts get the extra work
    sore = ["膝盖", "腰背", "肩或手臂"]
    prog = training.programme("减重", 1, 2, ["腿"], sore, [("水中行走", "")], 150, 55)
    assert all(not (training.BY_NAME[m]["loads"] & set(sore)) for _, m in moves(prog)) and moves(prog)
    assert all(i["move"] not in ("手臂画圈", "浅蹲", "腹部拉伸") for d in prog["days"] for b in d["blocks"] for i in b["items"])
    # a heart or blood-pressure problem: nothing heavy, head-down or held for long, no intervals, no heart-rate numbers to chase
    prog = training.programme("减重", 1, 2, ["腹肌"], ["心肺或血压问题"], [("快走", ""), ("游泳", "")], 150, 40)
    names = {m for _, m in moves(prog)}
    assert names and not names & {"杠铃卧推", "杠铃深蹲", "腿举", "杠铃臀推", "引体向上", "平板支撑", "侧平板支撑", "靠墙静蹲", "悬垂举腿", "下斜俯卧撑"}
    assert prog["careful"] and not any("间歇" in d["title"] for d in prog["days"])
    assert not any("次/分" in (i.get("note") or "") for d in prog["days"] for b in d["blocks"] for i in b["items"])
    # a sore back: no exercise that curls or loads the spine
    prog = training.programme("减重", 0, 0, ["腹肌"], ["腰背"], [("快走", "")], 150, 40)
    assert not {m for _, m in moves(prog)} & {"卷腹", "反向卷腹", "空中蹬车", "仰卧举腿", "俄罗斯转体", "超人式", "徒手早安式"}
    # the abdominal muscles always get a day between two sessions
    for mode in ("减重", "增重"):
        for level in (0, 1):
            prog = training.programme(mode, level, 2, ["腹肌", "胸"], [], [("快走", ""), ("游泳", "")], 210, 30)
            on = [n for n, d in enumerate(prog["days"]) if any(training.BY_NAME[i["move"]]["part"] == "腹肌" for b in d["blocks"] if b["name"] == "力量" for i in b["items"])]
            assert len(on) >= 3 and all(b - a >= 2 for a, b in zip(on, on[1:])), (mode, level, on)
    hr = training.heart_rate(40)
    assert hr["max"] == 180 and hr["moderate"] == [115, 137]

    # menus: within a few percent of the energy asked for, protein reached, amounts a person can picture
    for mode, kcal, protein in (("减重", 1200, 70), ("减重", 1600, 95), ("减重", 2200, 115), ("增重", 2400, 110), ("增重", 3200, 150)):
        w = menus.week(kcal, protein, mode)
        assert len(w["days"]) == 7 and w["shopping"] and w["swaps"]
        for d in w["days"]:
            assert abs(d["kcal"] - kcal) <= 0.05 * kcal, (mode, kcal, d["kcal"])
            assert d["protein_g"] >= 0.95 * protein, (mode, protein, d["protein_g"])
            assert [m["meal"] for m in d["meals"]][:3] == ["早餐", "午餐", "晚餐"]
            for m in d["meals"]:
                assert all(i["grams"] > 0 and i["about"] for i in m["items"]) and m["dish"]
                assert all(i["grams"] <= 450 for i in m["items"] if "饭" in i["food"] or "面" in i["food"]), (kcal, m)
    # what the person does not eat is replaced or left out, and the day still meets its targets
    for avoid in (["奶制品"], ["鸡蛋", "坚果"], ["鱼和虾", "牛肉"], ["所有肉类（吃素）"], ["所有肉类（吃素）", "鸡蛋", "奶制品"]):
        gone = {f for a in avoid for f in menus.AVOID[a]}
        for mode, kcal, protein in (("减重", 1600, 95), ("增重", 2800, 130)):
            w = menus.week(kcal, protein, mode, avoid)
            assert w["avoid"] == avoid and not {i["food"] for d in w["days"] for m in d["meals"] for i in m["items"]} & gone, (avoid, mode)
            assert all(abs(d["kcal"] - kcal) <= 0.06 * kcal and d["protein_g"] >= 0.93 * protein for d in w["days"]), (avoid, mode, [(d["kcal"], d["protein_g"]) for d in w["days"]])
            assert all(i["grams"] <= 300 for d in w["days"] for m in d["meals"] for i in m["items"] if "豆腐" in i["food"]), (avoid, mode)
            said = any("换成" in m["dish"] or "不放" in m["dish"] for d in w["days"] for m in d["meals"])
            assert said or avoid == ["所有肉类（吃素）"]                # the meatless week has dishes of its own: nothing to replace
            if "所有肉类（吃素）" in avoid:                           # ... real ones: no meat dish with the meat taken out, and two bean foods in most meals
                names = "".join(m["dish"] for d in w["days"] for m in d["meals"])
                assert not re.search(r"鸡胸|鸡丝|牛肉|肉片|虾|鱼|鸡肉", names) and "B12" in w["note"], names
                beans = [sum(1 for i in m["items"] if re.search(r"豆腐|千张|腐竹|毛豆|鹰嘴豆|扁豆", i["food"])) for d in w["days"] for m in d["meals"][1:3]]
                assert min(beans) >= 1 and sum(b >= 2 for b in beans) >= 8, beans
                assert len({m["dish"].split("（")[0] for d in w["days"] for m in d["meals"][1:3]}) == 14
    assert all(f in menus.FOODS for foods in menus.AVOID.values() for f in foods) and all(f in menus.FOODS for v in menus.INSTEAD.values() for f in v)
    assert menus.picture("鸡蛋", 100) == "2 个" and menus.picture("米饭（熟）", 150) == "约 1 小碗" and menus.picture("北豆腐", 200) == "约半盒"

    # the plan carries both, sized to the person
    p = fitness.plan("男", 30, 175, 85, 72, "轻度（每周运动 1 到 3 天）", ["膝盖"], ["腹肌"], "在家，有哑铃或弹力带", "")
    assert p["mode"] == "减重" and p["programme"]["level"] == "起步" and p["programme"]["focus"] == ["腹肌"]
    assert all(abs(d["kcal"] - p["energy"]["intake"]) <= 0.05 * p["energy"]["intake"] for d in p["menu"]["days"])
    assert not any("蹲" in i["move"] for d in p["programme"]["days"] for b in d["blocks"] for i in b["items"])
    assert fitness.plan("女", 26, 162, 48, 54, "中度（每周运动 3 到 5 天）", [], ["臀"], "健身房", "")["programme"]["level"] == "进阶"
    assert fitness.plan("女", 26, 162, 48, 54, "中度（每周运动 3 到 5 天）", [], ["臀"], "健身房", "刚开始练")["programme"]["level"] == "起步"


def test_pictures_from_words(monkeypatch, tmp_path):
    """Picture generation: whichever provider has a key draws, each in its own dialect of the request."""
    import json as js

    from fanyi import config, picture
    from tests import mock_llm

    srv, url = mock_llm.start()
    try:
        cfg = tmp_path / "config.json"
        monkeypatch.setenv("FANYI_CONFIG", str(cfg))
        monkeypatch.setenv("FANYI_IMAGE_BASE_URL", url)
        monkeypatch.setenv("FANYI_NO_WAIT", "1")
        monkeypatch.setenv("NO_PROXY", "127.0.0.1")
        for name in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy"):
            monkeypatch.delenv(name, raising=False)

        def keys(**k):
            cfg.write_text(js.dumps({"keys": k}), encoding="utf-8")

        keys(deepseek="k")                                           # a provider that cannot draw
        assert picture.available()["provider"] == ""
        with pytest.raises(TranslationError, match="画图的密钥"):
            picture.generate("一个苹果")
        seen = []
        keys(deepseek="k", zhipu="zk")                               # answers with an address
        data, mime = picture.generate("一个红苹果的剖面图", "方", seen.append)
        assert data[:4] == b"\x89PNG" and mime == "image/png" and seen and picture.available() == {"provider": "zhipu", "model": "cogview-3-flash"}
        assert mock_llm.H.seen[-1] == ("Bearer zk", {"model": "cogview-3-flash", "prompt": "一个红苹果的剖面图", "size": "1024x1024"})
        assert picture.generate("苹果", "横")[0][:4] == b"\x89PNG" and mock_llm.H.seen[-1][1]["size"] == "1344x768"      # the provider's own wide size
        keys(siliconflow="sk")                                       # its own name for the size
        assert picture.generate("苹果", "横")[0][:4] == b"\x89PNG" and mock_llm.H.seen[-1][1] == {"model": "Kwai-Kolors/Kolors", "prompt": "苹果", "image_size": "1280x720"}
        mock_llm.H.refuse_size = "720x1280"                          # a shape the model refuses is drawn as a square instead
        notes = []
        assert picture.generate("苹果", "竖", notes.append)[0][:4] == b"\x89PNG" and mock_llm.H.seen[-1][1]["image_size"] == "1024x1024" and any("方形" in n for n in notes)
        mock_llm.H.refuse_size = ""
        keys(openai="ok")                                            # answers with the picture itself
        assert picture.generate("苹果", "竖")[0][:4] == b"\x89PNG" and mock_llm.H.seen[-1][1] == {"model": "gpt-image-2", "prompt": "苹果", "size": "1024x1536", "n": 1}
        keys(qwen="qk", openai="ok")                                 # starts a task and asks until it is ready
        assert picture.available()["provider"] == "qwen"
        assert picture.generate("苹果")[0][:4] == b"\x89PNG"
        assert mock_llm.H.seen[-1] == ("enable", {"model": "wanx2.1-t2i-turbo", "input": {"prompt": "苹果"}, "parameters": {"size": "1024*1024", "n": 1}})
        keys(openai="bad")
        with pytest.raises(TranslationError, match="不接受这个密钥"):
            picture.generate("苹果")
        keys(doubao="dk")
        assert picture.generate("苹果")[0][:4] == b"\x89PNG" and mock_llm.H.seen[-1][1]["model"].startswith("doubao-seedream")
        cfg.write_text(js.dumps({"keys": {"custom": "ck"}, "route": {"image": "custom"}}), encoding="utf-8")
        assert picture.available()["provider"] == ""                 # a provider that lists no picture model does not draw
        with pytest.raises(TranslationError, match="请先写下"):
            picture.generate("  ")
        assert config.ROLES[-1] == "image" and set(config.ORDER) == set(config.ROLES)
    finally:
        srv.shutdown()


def test_one_press_check_of_every_job(monkeypatch, tmp_path):
    """The self-check tries each job the saved keys can do, judges the answer itself, skips what has no key,
    survives a failing step, and writes a report without any key in it."""
    import json as js

    from fanyi import selfcheck
    from tests import mock_llm

    png = selfcheck.digits_png()
    assert png[:8] == b"\x89PNG\r\n\x1a\n" and 500 < len(png) < 60000
    assert (Path(selfcheck.__file__).with_name("check_speech.wav")).stat().st_size > 20000
    srv, url = mock_llm.start()
    try:
        cfg = tmp_path / "config.json"
        monkeypatch.setenv("FANYI_CONFIG", str(cfg))
        monkeypatch.setenv("NO_PROXY", "127.0.0.1")
        for name in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy", "FANYI_API_KEY", "FANYI_BASE_URL", "FANYI_MODEL"):
            monkeypatch.delenv(name, raising=False)
        cfg.write_text("{}", encoding="utf-8")
        got = selfcheck.run()
        assert [x["state"] for x in got["steps"]] == ["skip"] * 6 and got["counts"] == {"ok": 0, "fail": 0, "skip": 6}
        # a brain and a picture maker, both answered by the stand-in
        cfg.write_text(js.dumps({"keys": {"zhipu": "secret-key-123"}, "urls": {}}), encoding="utf-8")
        monkeypatch.setenv("FANYI_BASE_URL", url)
        monkeypatch.setenv("FANYI_VISION_BASE_URL", url)
        monkeypatch.setenv("FANYI_IMAGE_BASE_URL", url)
        seen = []
        got = selfcheck.run(seen.append)
        by = {x["name"].split("：")[0] + str(n): x for n, x in enumerate(got["steps"])}
        assert by["画图5"]["state"] == "ok" and "图片" in by["画图5"]["detail"] and by["画图5"]["who"].startswith("智谱")
        assert by["大脑0"]["state"] == "fail" and "回答不符合预期" in by["大脑0"]["detail"]       # the stand-in does not really translate
        assert by["眼睛2"]["state"] == "fail" and by["耳朵3"]["state"] == "skip" and by["实时通话4"]["state"] == "skip"
        assert sum("step" in m for m in seen) == 6 and any("doing" in m for m in seen)
        assert "secret-key-123" not in got["report"] and "没通过" in got["report"] and "通过 2，没通过 2，没有配置 2" in got["report"]
    finally:
        srv.shutdown()



def test_every_exercise_has_a_drawing_that_fits_the_picture():
    import re

    from fanyi import figures, training

    from fanyi import fitness

    names = [m["name"] for m in training.MOVES] + [w[0] for w in training.WARMUP + training.STRETCH] + figures.ACTIVITY      # everything a day's plan can list
    assert set(names) == set(figures.FIGURES), set(names) ^ set(figures.FIGURES)
    assert set(figures.SAME.values()) <= set(figures.FIGURES) and figures.svg("快走").startswith("<svg") and figures.svg("慢走").startswith("<svg")
    # every aerobic activity a plan can choose has a drawing
    assert {e[0] for e in fitness.EXERCISES if e[2] == "有氧"} <= set(figures.names())
    assert figures.svg("没有这个动作") == ""
    for name in names:
        s = figures.svg(name)
        assert s.startswith("<svg") and s.endswith("</svg>") and "nan" not in s.lower() and "<script" not in s
        x0, y0, w, h = map(float, re.search(r'viewBox="([^"]+)"', s).group(1).split())
        body = re.sub(r'<path class="ar"[^>]*>', "", s[s.index("</style>"):])       # without the arrows between the positions
        w = w / 3                                                           # each position is drawn in its own third
        xs, ys = [], []
        for x, y in re.findall(r"(-?[\d.]+),(-?[\d.]+)", body):          # every point of every shape
            xs.append(float(x)), ys.append(float(y))
        xs += [float(v) for v in re.findall(r'\b(?:x1|x2|cx|x)="(-?[\d.]+)"', body)]
        ys += [float(v) for v in re.findall(r'\b(?:y1|y2|cy|y)="(-?[\d.]+)"', body)]
        assert min(xs) >= 1 and max(xs) <= w - 1 and min(ys) >= y0 + 1 and max(ys) <= y0 + h, (name, min(xs), max(xs), min(ys), max(ys))
        # start, halfway, end: three different positions, or a single one when nothing moves
        f = figures.frames(name)
        assert len(f) in (1, 3) and (len(f) == 1 or (f[0] != f[1] != f[2] and f[0] != f[2])), name
        assert body.count('class="n"') == (3 if len(f) == 3 else 0)
        assert figures.muscles(name) <= {"chest", "back", "shoulder", "upperarm", "arm", "abs", "glute", "thigh", "calf", "legs"}, name
        assert 'class="m"' in s, name                                    # the working muscles are coloured in every drawing
    # on a narrow screen someone who lies down gets one row for each position; someone who stands stays three across
    for name, rows in (("俯卧撑", True), ("臀桥", True), ("深蹲", False), ("哑铃侧平举", False)):
        x0, y0, w, h = map(float, re.search(r'viewBox="([^"]+)"', figures.svg(name, narrow=True)).group(1).split())
        assert (h > w) == rows, name
    # halfway really is halfway: in a squat the knee has bent half of what it bends in the end
    a, m, b = figures.frames("深蹲")
    assert abs(m["src"]["leg"][0] - (a["src"]["leg"][0] + b["src"]["leg"][0]) / 2) < 1e-6
    # an angle goes the short way round: a forearm that swings behind the head does not pass through the body
    assert abs(figures._turn(88, -125, 0.5) - 161.5) < 1e-6



def test_moving_drawings_keep_what_is_planted_in_place():
    """The drawing as a short film: nine positions from the start to the end, shown one at a time in a loop.
    A foot that stands and a hand that rests stay where they are, and the bar or bench is drawn once."""
    import re

    from fanyi import figures

    for name in figures.names():
        s = figures.svg(name, move=True)
        still = len(figures.frames(name)) == 1
        assert s.startswith("<svg") and s.endswith("</svg>") and "nan" not in s.lower() and "<script" not in s, name
        assert s.count('<g class="fr ') == (0 if still else figures.STEPS + 1), name
        if still:
            continue
        assert "@keyframes k0{" in s and f"@keyframes k{figures.STEPS}{{" in s and "prefers-reduced-motion" in s, name
        x0, y0, w, h = map(float, re.search(r'viewBox="([^"]+)"', s).group(1).split())
        body = s[s.index("</style>"):]
        pts = [(float(x), float(y)) for x, y in re.findall(r"(-?[\d.]+),(-?[\d.]+)", body)]
        assert min(p[0] for p in pts) >= 0 and max(p[0] for p in pts) <= w and min(p[1] for p in pts) >= y0 and max(p[1] for p in pts) <= y0 + h, name
    # every position is on screen for a moment, and the moments do not overlap: one visible at any time
    s = figures.svg("深蹲", move=True)
    shown = []
    for i in range(figures.STEPS + 1):
        marks = re.findall(r"([\d.]+)%\{visibility:(\w+)\}", re.search(rf"@keyframes k{i}\{{(.*?)\}}\.f{i}", s).group(1))
        shown += [(float(p), float(marks[n + 1][0])) for n, (p, v) in enumerate(marks[:-1]) if v == "visible"]
    shown.sort()
    assert shown[0][0] == 0 and abs(shown[-1][1] - 100) < 0.2 and all(abs(a[1] - b[0]) < 0.2 for a, b in zip(shown, shown[1:])), shown

    def drift(name, limb, joint):
        figs, anchor = figures.movement(name)
        at = [(f[limb][joint][0] - figures._where(f, anchor)[0], f[limb][joint][1] - figures._where(f, anchor)[1]) for f in figs]
        return max(abs(p[0] - at[0][0]) + abs(p[1] - at[0][1]) for p in at)

    assert drift("俯卧撑", "arm", 2) < 1 and drift("上斜俯卧撑", "arm", 2) < 1          # the hands stay on the floor, on the table
    assert drift("箭步蹲", "leg2", 2) < 1 and drift("保加利亚分腿蹲", "leg2", 2) < 1   # the back foot stays where it is
    assert drift("深蹲", "leg", 2) < 0.01 and drift("引体向上", "arm", 2) < 0.01        # the feet; the hands on the bar
    assert drift("深蹲", "arm", 2) > 10                                                 # what is free does move
    assert figures.movement("划船机")[1] == ("leg", 2)                                   # on the rower the feet are fixed and the seat slides


def test_every_exercise_says_what_counts_as_standard():
    from fanyi import standards, training

    from fanyi import figures, fitness

    names = [m["name"] for m in training.MOVES] + [w[0] for w in training.WARMUP + training.STRETCH] + figures.ACTIVITY + ["快走", "慢走"]
    assert set(standards.STANDARD) == set(names), set(standards.STANDARD) ^ set(names)
    assert {e[0] for e in fitness.EXERCISES if e[2] == "有氧"} <= set(standards.STANDARD)
    for name, d in standards.STANDARD.items():
        assert set(d) == {"checks", "middle", "tempo", "feel"}, name
        assert 3 <= len(d["checks"]) <= 4 and all(c.strip() and len(c) <= 36 for c in d["checks"]), name
        for k in ("middle", "tempo", "feel"):
            assert d[k].strip() and len(d[k]) <= 52 and not d[k].endswith("。"), (name, k)
        text = "".join(d["checks"]) + d["middle"] + d["tempo"] + d["feel"]
        assert "憋气" not in text.replace("不要憋气", "").replace("不憋气", "").replace("别憋气", ""), name      # nobody is told to hold their breath


def test_the_first_dishes_a_beginner_learns():
    """Someone who has never cooked starts with rice, noodles and an egg; these come first and in order."""
    from fanyi import recipes

    first = sorted(recipes.FIRST, key=recipes.FIRST.get)
    assert len(first) >= 30 and first[0].endswith("/电饭锅白米饭") and sorted(recipes.FIRST.values()) == list(range(1, len(first) + 1))
    names = {k.split("/")[1] for k in first}
    assert {"清水煮挂面", "煎荷包蛋", "炒鸡蛋", "清炒小白菜", "蛋花汤", "热剩饭"} <= names
    marked = {s["id"]: s["first"] for s in recipes.summaries() if "first" in s}
    assert marked == recipes.FIRST and all(s["set"] == "日常" for s in recipes.summaries() if "first" in s)
    for k in first:                                         # taught like every other dish: ordered steps, a taste to aim for
        r = recipes.RECIPES[k]
        assert r["steps"][0].startswith("先") and r["steps"][-1].startswith("最后") and r["taste"]["is"] and len(r["taste"]["fix"]) >= 3, k
    assert not recipes.problems([recipes.RECIPES[k] for k in first])


def test_every_recipe_is_taught_to_a_beginner():
    """The whole collection, not only the first dishes: the order said in words (先 … 再 … 最后), a pot named whenever
    the heat is on, no spoonfuls of its own, and how it should taste with what to do when it does not."""
    from fanyi import recipes

    for k, r in recipes.RECIPES.items():
        assert recipes._untaught(r["steps"]) == [], k
        assert r["taste"]["is"] and 3 <= len(r["taste"]["fix"]) <= 5, k


def test_recipes_are_precise_and_follow_the_cook():
    """Every recipe gives every ingredient in grams and uses each of them in its steps; the steps carry no numbers
    of their own, so that the amounts can follow the number of people or the weight of a main ingredient."""
    import re

    from fanyi import menus, recipes
    from fanyi.foodtable import FOOD

    assert recipes.problems() == [] and recipes.BROKEN == []                # every part of the collection reads
    sets = [recipes.group(r) for r in recipes.RECIPES.values()]
    assert sets.count("减脂") >= 85 and sets.count("日常") >= 300
    assert len({r["cuisine"] for r in recipes.RECIPES.values()}) >= 30 and all(r["cuisine"] in recipes.CUISINES for r in recipes.RECIPES.values())
    # the food table: energy agrees with protein, fat and carbohydrate for ordinary foods (not for spirits, spices, dried fungi)
    for name, (kcal, prot, fat, carb) in FOOD.items():
        if kcal >= 60 and not re.search(r"酒|味醂|粉$|碎$|粒$|（干）|香|花椒|八角|桂皮|丁香|小豆蔻|茴香|干辣椒|枸杞|酵母|牛至|葛缕子|马郁兰|罗望子|咖啡|可可|海带|紫菜", name):
            assert abs(4 * prot + 9 * fat + 4 * carb - kcal) <= max(30, 0.2 * kcal), name
    # the dishes for losing weight keep to their rules, by this app's own arithmetic
    for k, r in recipes.RECIPES.items():
        n = recipes.nutrition(r)
        assert 20 <= n["kcal"] <= 1100 and n["salt"] <= 8, (k, n)             # a brine counts in full although most of it is poured away
        if recipes.group(r) == "减脂":
            assert n["oil"] <= 8 and n["kcal"] <= 600 and n["salt"] <= 2.2, (k, n)
            assert r["kind"] != "主菜" or n["protein"] >= 18, (k, n)
    # every cooked dish the weekly menu names has a recipe, and the one for losing weight is the one found
    dishes = {part for day in menus.WEEK + menus.WEEK_VEG for meal in day.values() for part in re.split("[、，]", meal["dish"])}
    cooked = {d for d in dishes if not re.search(r"^(苹果|橙子|香蕉|米饭|馒头|牛奶|豆浆|番茄|青菜|鸡蛋|全麦面包|无糖酸奶|一小把坚果|坚果|煎蛋|蒸土豆)$", d)}
    assert all(recipes.find(d).startswith("减脂") for d in cooked), sorted(d for d in cooked if not recipes.find(d).startswith("减脂"))
    assert recipes.find("没有这道菜") == ""
    # twice the dish: food and sauces twice, oil in the pan and whole spices less than twice, blanching water as it was
    r = recipes.RECIPES["中国·川菜/宫保鸡丁"]
    one, two = recipes.made(r, 1), recipes.made(r, 2)
    for a, b in zip(one["items"], two["items"]):
        want = a["grams"] if a["scaling"] == "定" else a["grams"] * 2 ** recipes.SLOW if a["scaling"] == "缓" else a["grams"] * 2
        assert abs(b["grams"] - want) < 1e-9
    assert two["people"] == 2 * one["people"] and any(i["scaling"] == "缓" for i in one["items"])
    assert all("{" not in s and "}" not in s for s in two["steps"]) and one["steps"] != two["steps"]
    assert recipes.scale(1000, 3, "定") == 1000 and recipes.show(2.5) == "2.5" and recipes.show(12.4) == "12" and recipes.show(238) == "240" and recipes.show(0.1) == "0.5"
    # of deep-frying oil about a tenth is eaten, so a fried dish does not come out at thousands of kilocalories
    fried = [r for r in recipes.RECIPES.values() if any(len(i) > 3 and i[3] == "定" and i[0] == "烹调油" and i[1] >= 300 for i in r["items"])]
    assert fried and all(recipes.nutrition(r)["kcal"] < 1100 for r in fried)        # a katsudon is honestly about 1000; counted in full the oil would give thousands
    # a main dish is offered a staple and a vegetable from its own part of the world
    full = recipes.full("中国·川菜/宫保鸡丁")
    assert {x["kind"] for x in full["pairs"]} >= {"主食", "蔬菜"} and all(x["id"] in recipes.RECIPES for x in full["pairs"]) and recipes.full("nothing") is None
    assert len(recipes.summaries()) == len(recipes.RECIPES)
    # the newer recipes say what the dish should taste like and how to adjust it, and every step with a flame on says for how long
    newer = [r for r in recipes.RECIPES.values() if r.get("taste")]
    assert len(newer) >= 230 and all(3 <= len(r["taste"]["fix"]) <= 5 and r["taste"]["is"] for r in newer)
    for r in newer:
        assert all(s["seconds"] for s in recipes.plan(r) if s["stage"] == "cook" and set(s["heat"]) - {"关火", "离火"}), r["name"]


def test_a_recipe_can_be_read_by_a_beginner_and_by_a_machine():
    """The words of the kitchen can be looked up; and every step can be taken as data: what goes in and how much,
    the heat, how long. That is what a machine that cooks will be given."""
    import re

    from fanyi import kitchen, recipes

    assert len(kitchen.TERMS) >= 60 and len(kitchen.BASICS) >= 6
    assert all(len(v) >= 14 and not re.search(r"[A-Za-z]", k + v) for k, v in kitchen.TERMS.items())
    # without scales: about how many, or how many spoonfuls, the grams come to
    said = {("鸡蛋", 150): "约 3 个", ("鸡蛋", 25): "约半个", ("蒜", 10): "约 2 瓣", ("盐", 2.5): "约半茶匙", ("盐", 0.5): "一小撮", ("生抽", 15): "约 1 汤匙",
            ("烹调油", 20): "约 1 汤匙半", ("水", 30): "约 2 汤匙", ("水", 280): "约 280 毫升", ("白胡椒粉", 0.5): "约 1/4 茶匙", ("白糖", 5): "约 1 茶匙多一点",
            ("香醋", 0.5): "几滴", ("鸡胸肉", 200): "", ("面粉", 150): ""}
    assert {k: kitchen.handy(*k) for k in said} == said
    assert all(n in recipes.FOOD for n in kitchen.HANDY), [n for n in kitchen.HANDY if n not in recipes.FOOD]
    found = kitchen.marks("锅烧热，倒入油，中小火爆香花椒，下肉片炒到断生，勾芡后大火收汁")
    assert [w for _, _, w in found] == ["中小火", "爆香", "断生", "勾芡", "大火", "收汁"]          # 中小火 is one word, not 小火
    r = recipes.RECIPES["中国·川菜/宫保鸡丁"]
    steps = recipes.plan(r, 2)
    assert [s["step"] for s in steps] == list(range(1, len(r["steps"]) + 1)) and all("{" not in s["say"] for s in steps)
    cooking = [s for s in steps if s["stage"] == "cook"]
    assert cooking and all(s["seconds"] for s in cooking if set(s["heat"]) - {"关火", "离火"})        # where a flame is on, the step says for how long
    first = steps[0]["add"][0]
    assert first["name"] == r["items"][0][0] and first["grams"] == r["items"][0][1] * 2                 # twice the people, twice the food
    oil = next(a for s in steps for a in s["add"] if a["name"] == "烹调油")
    assert abs(oil["grams"] - round(next(i[1] for i in r["items"] if i[0] == "烹调油") * 2 ** recipes.SLOW, 1)) < 0.06   # the oil, more slowly
    # every amount a step refers to is in the data, for every recipe
    for k, x in recipes.RECIPES.items():
        p = recipes.plan(x)
        assert sum(len(s["add"]) for s in p) == sum(len(recipes.REF.findall(t)) for t in x["steps"]), k
        assert all(lo <= hi and lo > 0 for s in p for lo, hi in s["seconds"]), k
    assert recipes.plan({**r, "steps": ["中小火煎 1 分半钟，再转大火 30 到 40 秒，200 摄氏度烤 1 小时。"]})[0] | {"say": "", "add": []} == {
        "step": 1, "say": "", "add": [], "heat": ["中小火", "大火"], "carried": False, "celsius": [200], "seconds": [[90, 90], [30, 40], [3600, 3600]], "tools": [], "stage": "cook"}


def test_the_catalogue_of_dish_names():
    """Beyond the dishes written out, the names of many more: each with a cuisine that lies somewhere in the world,
    a kind and a line saying what it is; none of them a dish the collection already has written out."""
    import re

    from fanyi import dishes, recipes

    import pathlib

    assert dishes.problems() == []
    here = {f.stem[len("dishes_"):] for f in pathlib.Path(dishes.__file__).parent.glob("dishes_*.py")}
    assert set(dishes.NAMES) == here and len(dishes.NAMES) == len(here), here ^ set(dishes.NAMES)       # no part left out
    assert len(dishes.ALL) >= 50 and len({(c, n) for c, _, n, _ in dishes.ALL}) == len(dishes.ALL)
    for cuisine, kind, name, note in dishes.ALL:
        assert kind in recipes.KINDS and recipes.region(cuisine) in recipes.REGIONS, (cuisine, name)
        assert not re.search(r"[A-Za-z]", name + note) and 2 <= len(name) <= 16 and 4 <= len(note) <= 40, name
    written = {r["name"] for r in recipes.RECIPES.values() if recipes.group(r) == "日常"}
    counts = dishes.counts()
    everything = dishes.find(limit=200)
    assert sum(c["count"] for c in counts) == everything["total"] and all(c["region"] in recipes.REGIONS for c in counts)
    assert all(c["cuisine"] in dishes.CUISINES for c in counts) and dishes.CUISINES[:len(recipes.CUISINES)] == recipes.CUISINES
    seen, at = [], 0
    while True:                                                       # page by page, every name once
        page = dishes.find(offset=at, limit=25)["dishes"]
        if not page:
            break
        seen += [(d["cuisine"], d["name"]) for d in page]
        at += len(page)
    assert len(seen) == everything["total"] == len(set(seen)) and not written & {n for _, n in seen}
    soup = dishes.find(cuisine="中国·川菜", kind="汤")
    assert soup["total"] >= 3 and all(d["cuisine"] == "中国·川菜" and d["kind"] == "汤" for d in soup["dishes"])
    assert dishes.find(q="白菜 高汤")["dishes"][0]["name"] == "开水白菜" and dishes.find(q="没有这样的菜")["total"] == 0
    assert dishes.find(region="中国")["total"] == dishes.find(cuisine="")["total"] or dishes.find(region="中国")["total"] > 0
    # what the owner does not want is in neither list, although the files still hold it
    gone = [c for part in recipes.PARTS for c in part.CUISINES if recipes.left_out(c)]
    assert "印度与南亚" in gone and "北非与非洲" in gone and recipes.left_out("摩洛哥") and not recipes.left_out("日本") and not recipes.left_out("中国·川菜")
    assert not any(recipes.left_out(r["cuisine"]) for r in recipes.RECIPES.values()) and not any(recipes.left_out(d[0]) for d in dishes.ALL)
    assert not any(recipes.left_out(c) for c in dishes.CUISINES) and "非洲" not in recipes.REGIONS and "南亚" not in recipes.REGIONS
    assert dishes.find(q="塔吉锅")["total"] == 0 and recipes.find("印度黄油鸡") == ""
    # nor under a label that names no place: no curry, tandoori or dal among the diet dishes either
    assert not [r["name"] for r in recipes.RECIPES.values() if re.search(r"印度|坦都里|达尔|北非|摩洛哥|埃及|非洲|玛萨拉", r["name"]) and r["cuisine"] not in ("日本", "泰国", "马来西亚与新加坡")]
    assert "白菜心" in dishes.about("开水白菜") and dishes.about("开水白菜", "日本") == "" and dishes.about("没有这样的菜") == ""
