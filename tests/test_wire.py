"""Engine and CLI against a mock OpenAI-compatible server over real HTTP."""
import pytest

from fanyi import audio
from fanyi.cli import main
from fanyi.engine import Engine, Options, TranslationError
from tests import mock_llm


@pytest.fixture
def llm(monkeypatch, tmp_path):
    srv, url = mock_llm.start()
    mock_llm.H.reject_json_mode = False
    mock_llm.H.seen.clear()
    monkeypatch.setenv("FANYI_CONFIG", str(tmp_path / "cfg.json"))
    monkeypatch.setenv("FANYI_BASE_URL", url)
    monkeypatch.setenv("FANYI_MODEL", "test-model")
    monkeypatch.setenv("FANYI_API_KEY", "k")
    for v in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy", "ALL_PROXY", "all_proxy"):
        monkeypatch.delenv(v, raising=False)
    yield url
    srv.shutdown()


def test_streaming_and_think_stripped(llm):
    got = []
    out = Engine(Options()).translate("hello", on_text=got.append)
    assert out == "译:hello" and "".join(got) == "译:hello" and len(got) > 1
    auth, req = mock_llm.H.seen[-1]
    assert auth == "Bearer k" and req["model"] == "test-model" and req["stream"] is True


def test_json_mode_fallback(llm):
    mock_llm.H.reject_json_mode = True
    e = Engine(Options())
    assert e.translate_segments(["a", "b"]) == ["译:a", "译:b"]
    assert e._json_mode is False


def test_bad_key(llm, monkeypatch):
    monkeypatch.setenv("FANYI_API_KEY", "bad")
    with pytest.raises(TranslationError, match="密钥"):
        Engine(Options()).translate("x")


def test_not_configured(monkeypatch, tmp_path):
    monkeypatch.setenv("FANYI_CONFIG", str(tmp_path / "none.json"))
    for v in ("FANYI_BASE_URL", "FANYI_MODEL", "FANYI_API_KEY"):
        monkeypatch.delenv(v, raising=False)
    with pytest.raises(TranslationError, match="setup"):
        Engine(Options()).translate("x")


def test_cloud_speech(llm, monkeypatch, tmp_path, capsys):
    monkeypatch.setenv("FANYI_SPEECH_MODEL", "whisper-1")
    f = tmp_path / "a.wav"
    f.write_bytes(b"RIFFxxxx")
    segs, lang = audio.transcribe(f)
    assert [(s.start, s.end, s.text) for s in segs] == [(0.0, 1.5, "hello"), (1.5, 3.0, "bye")]
    assert main(["audio", str(f), "-t", "zh", "--srt"]) == 0
    assert "译:hello" in (tmp_path / "a.zh.srt").read_text()


def test_realtime_token(llm, monkeypatch):
    from fanyi.server import realtime_token

    with pytest.raises(TranslationError, match="OpenAI"):
        realtime_token({})
    monkeypatch.setenv("FANYI_REALTIME_BASE_URL", llm)
    monkeypatch.setenv("FANYI_REALTIME_API_KEY", "rk")
    r = realtime_token({"a": "中文", "b": "日本語"})
    assert r["key"] == "ek_test" and r["url"] == llm + "/realtime/calls?model=gpt-realtime"
    sess = mock_llm.H.seen[-1][1]["session"]
    assert sess["type"] == "realtime" and "日本語" in sess["instructions"] and sess["audio"]["output"]["voice"]
    monkeypatch.setenv("FANYI_REALTIME_API_KEY", "wrong")
    with pytest.raises(TranslationError, match="401"):
        realtime_token({})


def test_vision_is_eyes_main_model_answers(llm, monkeypatch, tmp_path, capsys):
    f = tmp_path / "a.png"
    f.write_bytes(b"\x89PNG....")
    # no separate vision model: the main model looks for itself, one call
    assert main(["image", str(f), "-t", "zh"]) == 0
    assert capsys.readouterr().out == "译:img:data:image/png;base64,|test-model\n"
    assert len(mock_llm.H.seen) == 1
    # separate vision model: it reports, the main model answers
    monkeypatch.setenv("FANYI_VISION_MODEL", "eye-model")
    monkeypatch.setenv("FANYI_VISION_API_KEY", "vk")
    assert main(["image", str(f), "-q", "这是什么"]) == 0
    assert capsys.readouterr().out == "脑(test-model):译:img:data:image/png;base64,|eye-model\n"
    (a1, r1), (a2, r2) = mock_llm.H.seen[-2:]
    assert (a1, r1["model"]) == ("Bearer vk", "eye-model") and (a2, r2["model"]) == ("Bearer k", "test-model")
    assert "这是什么" in r2["messages"][-1]["content"]
    assert main(["image", str(tmp_path / "a.txt")]) == 1


def test_scan_boxes_normalised(llm):
    objs = Engine(Options()).scan(b"x", "image/jpeg")
    assert [o["label"] for o in objs] == ["一百元人民币", "咖啡杯"]
    assert objs[0]["box"] == [100, 200, 600, 700] and objs[1]["box"] == [650, 100, 950, 500]


def test_a_plan_from_a_photo_of_the_real_scene_and_each_step_checked(llm, monkeypatch):
    """A photo of where the user is (phone or glasses camera): the model plans with what is really there, every
    field is tidied to what the page can show, and a later photo of a step is checked against what done looks like."""
    import json, threading, urllib.error, urllib.parse, urllib.request
    from http.server import ThreadingHTTPServer
    from fanyi import server

    eng = Engine(Options())
    plan = eng.plan_scene(b"x", "image/jpeg", "做酸碱滴定")
    req = mock_llm.H.seen[-1][1]
    assert len(mock_llm.H.seen) == 1 and req["model"] == "test-model"      # one model: it looks for itself
    ask = req["messages"][-1]["content"][1]["text"]
    assert "做酸碱滴定" in ask and "简体中文" in ask and "missing" in ask
    assert plan["seen"].startswith("桌上左边有一个铁架台") and "img:data:image/jpeg;base64|test-model" in plan["seen"]
    assert plan["missing"] == ["滴定管"] and plan["safety"] == ["酸碱要戴护目镜"]                     # empty items dropped, one string made a list
    assert [s["name"] for s in plan["steps"]] == ["把铁架台放到桌子中间去"[:14], "夹上滴定管", "倒入溶液"]  # nameless and broken steps dropped
    assert plan["steps"][0]["say"] == "用两只手把左边的铁架台 搬到桌子正中间，底座朝前。" and plan["steps"][1]["check"] == ""
    with pytest.raises(TranslationError, match="步骤"):
        eng.plan_scene(b"x", "image/jpeg", "什么也不做")
    ok = eng.check_step(b"y", "image/jpeg", "做酸碱滴定", plan["steps"][0])
    assert ok["done"] is True and ok["say"].startswith("铁架台已经在桌子中间")
    ask = mock_llm.H.seen[-1][1]["messages"][-1]["content"][1]["text"]
    assert "把铁架台放到桌子中间" in ask and "底座放平" in ask
    bad = eng.check_step(b"y", "image/jpeg", "做酸碱滴定", {"name": "放好", "say": "不对的样子"})
    assert bad == {"done": False, "say": "铁架台还歪着， 往右推一点。"}
    assert eng.check_step(b"y", "image/jpeg", "做酸碱滴定", "不是一步")["say"]                      # a broken step is not fatal

    # a separate vision model: it only reports what it sees, the main model plans as the coach
    monkeypatch.setenv("FANYI_VISION_MODEL", "eye-model")
    monkeypatch.setenv("FANYI_VISION_API_KEY", "vk")
    mock_llm.H.seen.clear()
    plan = Engine(Options()).plan_scene(b"x", "image/jpeg", "做酸碱滴定")
    (a1, r1), (a2, r2) = mock_llm.H.seen
    assert (a1, r1["model"], a2, r2["model"]) == ("Bearer vk", "eye-model", "Bearer k", "test-model")
    assert "eyes for another assistant" in r1["messages"][-1]["content"][1]["text"]
    assert "coach" in r2["messages"][0]["content"] and "做酸碱滴定" in r2["messages"][-1]["content"]
    assert "脑(test-model):译:img:data:image/jpeg;base64|eye-model" in plan["seen"] and len(plan["steps"]) == 3
    monkeypatch.delenv("FANYI_VISION_MODEL")
    monkeypatch.delenv("FANYI_VISION_API_KEY")

    # through the app's own server, the way the page asks
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()

    def post(route, body, token=server.TOKEN, **q):
        url = f"http://127.0.0.1:{httpd.server_address[1]}{route}?" + urllib.parse.urlencode(q)
        return json.load(urllib.request.urlopen(urllib.request.Request(url, data=body, headers={"X-Fanyi-Token": token}, method="POST")))

    try:
        got = post("/api/plan_scene", b"photo", goal="做酸碱滴定", mime="image/png")
        assert len(got["steps"]) == 3 and "img:data:image/png;base64," in got["seen"]
        assert "想做什么" in post("/api/plan_scene", b"photo", goal="  ")["error"]
        assert "照片" in post("/api/plan_scene", b"", goal="做酸碱滴定")["error"]
        assert "照片" in post("/api/plan_scene", b"photo", goal="做酸碱滴定", mime="text/plain")["error"]
        assert "步骤" in post("/api/plan_scene", b"photo", goal="什么也不做")["error"]
        step = json.dumps(got["steps"][0], ensure_ascii=False)
        assert post("/api/plan_check", b"photo2", goal="做酸碱滴定", step=step)["done"] is True
        assert post("/api/plan_check", b"photo2", goal="做酸碱滴定", step="{坏的")["say"]
        with pytest.raises(urllib.error.HTTPError):
            post("/api/plan_scene", b"photo", token="wrong", goal="做酸碱滴定")
    finally:
        httpd.shutdown()


def test_realtime_provider_defaults(monkeypatch, tmp_path):
    from fanyi import config

    cfg = tmp_path / "c.json"
    monkeypatch.setenv("FANYI_CONFIG", str(cfg))
    for v in ("FANYI_REALTIME_API_KEY", "FANYI_REALTIME_MODEL", "FANYI_REALTIME_PROVIDER"):
        monkeypatch.delenv(v, raising=False)
    config.save({"provider": "qwen", "api_key": "qk"})
    s = config.resolve()
    assert (s["realtime_provider"], s["realtime_api_key"], s["realtime_model"]) == ("qwen", "qk", "qwen3-omni-flash-realtime")
    config.save({"provider": "deepseek", "api_key": "dk"})
    s = config.resolve()
    assert (s["realtime_provider"], s["realtime_api_key"], s["realtime_model"]) == ("openai", "", "gpt-realtime")


def test_check_runs_every_case(llm, capsys):
    from fanyi import check

    assert check._runs_and_prints("print(sum(range(1, 101)))", "5050")
    assert not check._runs_and_prints("print(1)", "5050")
    failed = check.run()
    out = capsys.readouterr().out
    assert out.count("── ") == len(check.cases()) and "自动检查：" in out
    assert failed > 0  # the mock model does not really translate, so checks must catch it
    assert "已经是目标语言" in out


def test_keys_assign_jobs_automatically(monkeypatch, tmp_path):
    from fanyi import config

    monkeypatch.setenv("FANYI_CONFIG", str(tmp_path / "c.json"))
    for v in ("FANYI_REALTIME_API_KEY", "FANYI_REALTIME_MODEL", "FANYI_REALTIME_PROVIDER", "FANYI_BASE_URL",
              "FANYI_MODEL", "FANYI_API_KEY", "FANYI_VISION_MODEL", "FANYI_SPEECH_MODEL"):
        monkeypatch.delenv(v, raising=False)
    config.save({"keys": {"deepseek": "dk"}})
    s = config.resolve()
    assert (s["provider"], s["model"], s["api_key"]) == ("deepseek", "deepseek-chat", "dk")
    assert s["vision_model"] == "" and s["speech_model"] == "" and s["realtime_api_key"] == ""
    config.save({"keys": {"deepseek": "dk", "qwen": "qk", "openai": "ok"}, "route": {"text": "deepseek"}})
    s = config.resolve()
    assert (s["provider"], s["api_key"]) == ("deepseek", "dk")                      # pinned brain
    assert (s["vision_model"], s["vision_api_key"]) == ("qwen-vl-max", "qk")         # eyes: qwen first
    assert (s["speech_model"], s["speech_api_key"]) == ("whisper-1", "ok")           # ears: only openai can
    assert (s["realtime_provider"], s["realtime_api_key"]) == ("qwen", "qk")
    config.save({"keys": {"qwen": "qk"}, "models": {"text": "qwen-max"}, "route": {"text": "openai"}})
    s = config.resolve()
    assert (s["provider"], s["model"]) == ("qwen", "qwen-max")                       # pin without a key is ignored
    old = config.migrate({"provider": "deepseek", "api_key": "dk", "model": "deepseek-reasoner"})
    assert old == {"route": {"text": "deepseek"}, "models": {"text": "deepseek-reasoner"}, "keys": {"deepseek": "dk"}}


def test_teach_keeps_the_conversation(llm):
    e = Engine(Options())
    out = e.teach("数学", "零基础", [{"role": "user", "content": "教我导数"}])
    assert out == "译:课2:教我导数"
    msgs = [{"role": "user", "content": "教我导数"}, {"role": "assistant", "content": out}, {"role": "user", "content": "继续"}]
    assert e.teach("数学", "零基础", msgs) == "译:课4:继续"
    sent = mock_llm.H.seen[-1][1]["messages"]
    assert [m["role"] for m in sent] == ["system", "user", "assistant", "user"] and "数学" in sent[0]["content"]
    with pytest.raises(TranslationError):
        e.teach("数学", "", [{"role": "assistant", "content": "x"}])


def test_roadmap(llm):
    r = Engine(Options()).roadmap("数学", "零基础")
    assert [s["title"] for s in r] == ["算术与代数", "微积分"] and r[1]["topics"] == ["极限", "导数", "积分"]


def test_builtin_course_briefs(llm):
    from fanyi import courses

    out = courses.outline("人工智能")
    assert len(out) == 8 and out[0]["topics"][0] == "人工智能、机器学习、深度学习的关系"
    assert sum(len(s["topics"]) for s in out) >= 40
    b = courses.brief("人工智能", "梯度下降")
    assert "Must cover" in b and "线性回归" in b and "Next lesson will be: 分类与逻辑回归" in b
    assert courses.brief("数学", "导数").startswith("This lesson: 导数") and courses.brief("数学", "没有这一节") == ""
    for name, stages in courses.COURSES.items():       # lesson names are unique within a course
        names = [n for _, _, ls in stages for n, _ in ls]
        assert len(names) == len(set(names)), name
    Engine(Options()).teach("人工智能", "零基础", [{"role": "user", "content": "开始"}], brief=b)
    assert "planned course" in mock_llm.H.seen[-1][1]["messages"][0]["content"]


def test_app_command(monkeypatch):
    import shutil
    from fanyi.server import app_command

    monkeypatch.setattr(shutil, "which", lambda n: "/usr/bin/chromium" if n == "chromium" else None)
    assert app_command("http://x/")[:2] == ["/usr/bin/chromium", "--app=http://x/"]
    monkeypatch.setattr(shutil, "which", lambda n: None)
    monkeypatch.setattr("os.path.isfile", lambda p: False)
    assert app_command("http://x/") is None


def test_more_courses():
    from fanyi import courses

    b = courses.brief("物理", "抛体运动")
    assert "vx = v0*cos" in b and "匀变速直线运动" in b
    assert len(courses.outline("工程与创造")) == 6 and len(courses.outline("科学基础")) == 4
    assert "速度等于路程除以时间" in courses.brief("科学基础", "速度、速率与变化率")
    assert len(courses.outline("物理")) == 7
    assert len(courses.outline("机器人")) == 6 and "Must cover" in courses.brief("机器人", "逆运动学")


def test_plan(llm):
    r = Engine(Options()).plan("避障小车", "零基础")
    assert [s["title"] for s in r] == ["目标与可行性", "需要先学会的知识", "制作步骤"] and r[2]["topics"][0] == "让一个电机转起来"
    sent = mock_llm.H.seen[-1][1]["messages"][-1]["content"]
    assert "避障小车" in sent and "无法规划" in sent


def test_android_speech_path(monkeypatch, tmp_path):
    import sys, types, zipfile
    from fanyi import audio

    monkeypatch.setenv("FANYI_CONFIG", str(tmp_path / "c.json"))
    monkeypatch.delenv("FANYI_SPEECH_MODEL", raising=False)
    monkeypatch.setenv("FANYI_ANDROID", "1")
    monkeypatch.setenv("FANYI_DATA", str(tmp_path))
    z = tmp_path / "m.zip"                                   # a stand-in for the downloaded model archive
    with zipfile.ZipFile(z, "w") as f:
        f.writestr("vosk-model-small-cn-0.22/am/final.mdl", "x")
    notes = []
    monkeypatch.setattr(audio, "VOSK_URL", z.as_uri().replace("m.zip", "{name}.zip"))
    z.rename(tmp_path / "vosk-model-small-cn-0.22.zip")
    calls = []

    class LS:
        @staticmethod
        def transcribe(path, model):
            calls.append((path, model))
            return '{"segments": [{"text": "今天 天气 不错 ok", "start": 0.5, "end": 2.0}, {"text": ""}]}'

    monkeypatch.setitem(sys.modules, "java", types.SimpleNamespace(jclass=lambda name: LS))
    f = tmp_path / "a.webm"
    f.write_bytes(b"x")
    segs, lang = audio.transcribe(f, notify=notes.append)
    assert lang == "zh" and [(s.start, s.end, s.text) for s in segs] == [(0.5, 2.0, "今天天气不错 ok")]
    assert calls[0][1].endswith("speech/vosk-model-small-cn-0.22") and any("本机识别" in n for n in notes)
    audio.transcribe(f)                                      # second call reuses the model, no download
    assert len(calls) == 2
    with pytest.raises(TranslationError, match="不支持"):
        audio.transcribe(f, language="ar")


def test_laws_and_new_courses():
    from fanyi import courses, laws

    rows = laws.as_dicts()
    assert len(rows) >= 760 and len(laws.FIELDS) == 18
    assert sum(r["level"] == "进阶" for r in rows) >= 170 and {r["level"] for r in rows} == {"基础", "进阶"}
    assert all(len(r) == 5 for r in laws.LAWS)
    assert len({r["name"] for r in rows}) == len(rows)                 # no duplicate entries
    assert all(r["formula"] and r["meaning"] and r["holds"] for r in rows)
    ohm = next(r for r in rows if r["name"] == "欧姆定律")
    assert ohm["formula"] == "U = I*R" and ohm["field"] == "电磁学"
    assert len(courses.outline("汽车工程")) == 6 and len(courses.outline("电子技术")) == 6
    assert "栅极" in courses.brief("电子技术", "真空电子管")
    assert "不能随意上公共道路" in courses.brief("汽车工程", "法规与上路许可")
    for name, stages in courses.COURSES.items():
        names = [n for _, _, ls in stages for n, _ in ls]
        assert len(names) == len(set(names)), name


def test_every_lesson_has_points():
    from fanyi import courses
    from fanyi.courses_points import POINTS

    missing = [(c, n) for c, st in courses.COURSES.items() for _, _, ls in st for n, pts in ls if not pts]
    assert missing == []
    for course, extra in POINTS.items():                       # no points written for a lesson that does not exist
        names = {n for _, _, ls in courses.COURSES[course] for n, _ in ls}
        assert set(extra) <= names, (course, set(extra) - names)
    assert "配方法" in courses.brief("数学", "一元二次方程") and "迪杰斯特拉" in courses.brief("算法与编程", "最短路径")


def test_docx_without_python_docx(tmp_path):
    """The standard-library Word path must produce a file Word-compatible readers still open."""
    import docx
    from tests.test_offline import Fake
    from fanyi import formats

    d = docx.Document()
    d.add_heading("title", 1)
    para = d.add_paragraph("plain ")
    para.add_run("bold & <tag>").bold = True
    d.add_paragraph("")
    t = d.add_table(rows=1, cols=2)
    t.cell(0, 0).text, t.cell(0, 1).text = "c1", "c2"
    d.sections[0].header.paragraphs[0].text = "head"
    src, dst = tmp_path / "a.docx", tmp_path / "b.docx"
    d.save(src)
    formats.translate_docx_plain(Fake(), src, dst)
    r = docx.Document(dst)
    assert [p.text for p in r.paragraphs] == ["TITLE", "PLAIN BOLD & <TAG>", ""]
    assert r.paragraphs[0].style.name == "Heading 1"
    assert [c.text for c in r.tables[0].rows[0].cells] == ["C1", "C2"]
    assert r.sections[0].header.paragraphs[0].text == "HEAD"
    import zipfile
    a, b = zipfile.ZipFile(src), zipfile.ZipFile(dst)
    assert a.namelist() == b.namelist()
    assert a.read("word/styles.xml") == b.read("word/styles.xml")       # untouched parts pass through unchanged
    assert formats._leaf_paragraphs("<w:p><w:r/><w:p>x</w:p></w:p><w:p/>") == [(11, 23)]


def test_share_endpoint(monkeypatch, tmp_path):
    import json, threading, urllib.request
    from http.server import ThreadingHTTPServer
    from fanyi import mobile, server

    for v in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy", "ALL_PROXY", "all_proxy"):
        monkeypatch.delenv(v, raising=False)
    f = tmp_path / "out.txt"
    f.write_text("x")
    server.DOWNLOADS["job1"] = f
    shared = []
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()

    def post(body, token=server.TOKEN, route="/api/share"):
        req = urllib.request.Request(f"http://127.0.0.1:{httpd.server_address[1]}{route}", data=json.dumps(body).encode(),
                                     headers={"X-Fanyi-Token": token}, method="POST")
        return json.load(urllib.request.urlopen(req))

    try:
        monkeypatch.setattr(mobile, "share_hook", None)
        assert "不支持" in post({"job": "job1"})["error"]
        monkeypatch.setattr(mobile, "share_hook", shared.append)
        assert post({"job": "job1"}) == {"ok": True} and shared == [str(f)]
        assert "不存在" in post({"job": "nope"})["error"]
        with pytest.raises(urllib.error.HTTPError):
            post({"job": "job1"}, token="wrong")
        # iPhone: the screen stays on while the cook follows a recipe, and may sleep again after
        awake = []
        monkeypatch.setattr(mobile, "awake_hook", None)
        assert post({"on": True}, route="/api/awake") == {"ok": False}
        monkeypatch.setattr(mobile, "awake_hook", awake.append)
        assert post({"on": True}, route="/api/awake") == {"ok": True} and post({"on": False}, route="/api/awake") == {"ok": True}
        assert awake == [True, False]
        # iPhone, the glasses check: the screens the phone drives, or None where they cannot be read
        monkeypatch.setattr(mobile, "screens_hook", None)
        assert post({}, route="/api/screens") == {"screens": None}
        two = [{"w": 1179, "h": 2556, "hz": 120, "main": True, "name": ""}, {"w": 1920, "h": 1080, "hz": 60, "main": False, "name": ""}]
        monkeypatch.setattr(mobile, "screens_hook", lambda: two)
        assert post({}, route="/api/screens") == {"screens": two}
        monkeypatch.setattr(mobile, "screens_hook", lambda: 1 / 0)
        got = post({}, route="/api/screens")
        assert got["screens"] is None and "division" in got["error"]
        # the glasses as a screen of their own: the /glass page waits for what the main page sends
        base = f"http://127.0.0.1:{httpd.server_address[1]}"
        page = urllib.request.urlopen(f"{base}/glass?k={server.TOKEN}").read().decode()
        assert "fanyi 眼镜画面" in page and server.TOKEN in page and "__TOKEN__" not in page
        assert "__LAB3D__" not in page and "const LABMATH" in page and "LAB3D.lorentz" in page    # it draws the lab's 3D models itself
        with pytest.raises(urllib.error.HTTPError):
            urllib.request.urlopen(f"{base}/glass?k=wrong")
        with pytest.raises(urllib.error.HTTPError):
            urllib.request.urlopen(f"{base}/api/glass?k=wrong&since=-1&wait=0")
        server.GLASS.update(seen=0.0)
        assert post({"ping": 1}, route="/api/glass") == {"ok": True, "seen": False}
        now = json.load(urllib.request.urlopen(f"{base}/api/glass?k={server.TOKEN}&since=-1&wait=0"))
        assert post({"ping": 1}, route="/api/glass")["seen"] is True        # a glasses page asked just now
        waiting = {}
        t = threading.Thread(target=lambda: waiting.update(json.load(urllib.request.urlopen(f"{base}/api/glass?k={server.TOKEN}&since={now['seq']}&wait=10"))))
        t.start()
        sent = {"kind": "lines", "rows": [{"src": "Hi", "dst": "你好"}]}
        assert post({"d": sent}, route="/api/glass") == {"ok": True, "seen": True}
        t.join(5)
        assert not t.is_alive() and waiting == {"seq": now["seq"] + 1, "d": sent}        # the waiting page got it at once
        quiet = json.load(urllib.request.urlopen(f"{base}/api/glass?k={server.TOKEN}&since={now['seq'] + 1}&wait=0.2"))
        assert quiet == {"seq": now["seq"] + 1, "d": sent}                               # nothing new: the same, after the wait
    finally:
        httpd.shutdown()


def test_worked_examples_are_numerically_right():
    from fanyi import laws
    from fanyi.laws_examples import EXAMPLES
    from fanyi.laws_fields import FIELD_INFO

    names = {r[1] for r in laws.LAWS}
    assert len(EXAMPLES) >= 190 and set(EXAMPLES) <= names
    for name, (question, steps, answer, checks) in EXAMPLES.items():
        assert question and steps and checks, name
        for expr, value, shown in checks:
            got = eval(expr)                                   # the arithmetic of the example, recomputed
            assert abs(got - value) <= 5e-3 * max(1, abs(value)), (name, expr, got, value)
            assert shown in answer or any(shown in step for step in steps), (name, shown)   # the checked number is what the learner reads
    rows = {r["name"]: r for r in laws.as_dicts()}
    assert rows["欧姆定律"]["example"]["a"] == "I = 0.2 A"
    assert set(FIELD_INFO) == set(laws.FIELDS)
    info = laws.field_info()["电子电路"]
    assert "模拟电路" in info["branches"] and any("电子学的艺术" in b for b in info["books"])


def test_products_reference_real_entries():
    from fanyi import courses, laws, products

    names = {r[1] for r in laws.LAWS}
    assert {"智能手机", "外骨骼", "计算机", "芯片", "锂离子电池", "运载火箭"} <= set(products.PRODUCTS) and len(products.PRODUCTS) >= 15
    for name, prod in products.PRODUCTS.items():
        assert len(prod["parts"]) >= 5 and prod["numbers"] and prod["hard"] and prod["first"], name
        for part, about, refs in prod["parts"]:
            assert set(refs) <= names, (name, part, set(refs) - names)      # every linked law exists
        assert set(prod["courses"]) <= set(courses.COURSES), name
    assert len(courses.outline("智能手机原理")) == 7 and len(courses.outline("外骨骼与可穿戴机器人")) == 6
    assert "N·m" in next(r["formula"] for r in laws.as_dicts() if r["name"] == "行走时的关节力矩")


def test_weight_plan_numbers_and_safety():
    from fanyi import fitness

    p = fitness.plan("男", 35, 175, 90, 75, "久坐（基本不运动）", ["膝盖"])
    assert p["energy"]["bmr"] == round(10 * 90 + 6.25 * 175 - 5 * 35 + 5) == 1824       # Mifflin-St Jeor
    assert p["energy"]["tdee"] == round(1823.75 * 1.2) and p["now"]["bmi"] == 29.4 and p["now"]["class"] == "肥胖"
    assert p["energy"]["intake"] >= fitness.FLOOR["男"] and 0.3 <= p["pace"]["kg_per_week"] <= 1.0
    names = [c["name"] for c in p["exercise"]["cardio"]]
    assert "慢跑" not in names and "跳绳" not in names and "慢跑" in p["exercise"]["avoid"]   # knees are spared
    assert names and len(p["exercise"]["week"]) == 7
    kcal = p["food"]["protein_g"] * 4 + p["food"]["fat_g"] * 9 + p["food"]["carb_g"] * 4
    assert abs(kcal - p["energy"]["intake"]) < 40                                          # the macros add up
    assert sum(m["kcal"] for m in p["food"]["meals"]) == pytest.approx(p["energy"]["intake"], abs=20)

    thin = fitness.plan("女", 28, 160, 52, 42, "轻度（每周运动 1 到 3 天）", [])
    assert thin["target"]["bmi"] == 18.5 and thin["target"]["weight_kg"] == pytest.approx(47.4, abs=0.1)   # never plans below a healthy weight
    assert thin["energy"]["intake"] >= 1200 and any("健康下限" in w for w in thin["warnings"])
    legs = fitness.plan("男", 50, 170, 100, 80, "久坐（基本不运动）", ["膝盖", "脚踝或足部", "髋部"])
    assert {c["name"] for c in legs["exercise"]["cardio"]} <= {"游泳", "水中行走", "手摇车（上肢功率车）", "坐姿健身操", "太极拳或瑜伽"}
    heart = fitness.plan("男", 50, 170, 110, 80, "久坐（基本不运动）", ["心肺或血压问题"])
    assert any("医生" in w for w in heart["warnings"]) and any("35" in w for w in heart["warnings"])
    same = fitness.plan("男", 30, 175, 70, 70)
    assert same["pace"]["weeks"] == 0 and same["energy"]["deficit"] == 0
    with pytest.raises(ValueError):
        fitness.plan("男", 30, 17, 70, 60)


def test_gain_plan_and_new_courses():
    from fanyi import courses, fitness

    g = fitness.plan("男", 25, 178, 58, 68, "轻度（每周运动 1 到 3 天）", [])
    assert g["mode"] == "增重" and g["target"]["to_gain_kg"] == 10 and g["energy"]["intake"] > g["energy"]["tdee"]
    assert 0.25 <= g["pace"]["kg_per_week"] <= 0.5 and g["pace"]["weeks"] > 15            # slow enough to be mostly muscle
    assert sum("力量训练" in d["plan"] for d in g["exercise"]["week"]) == 3
    kcal = g["food"]["protein_g"] * 4 + g["food"]["fat_g"] * 9 + g["food"]["carb_g"] * 4
    assert abs(kcal - g["energy"]["intake"]) < 40 and any("低于健康范围" in w for w in g["warnings"])
    heavy = fitness.plan("男", 30, 170, 68, 80)
    assert any("上限" in w for w in heavy["warnings"])
    assert fitness.plan("男", 35, 175, 90, 75)["mode"] == "减重" and fitness.plan("男", 30, 175, 70, 70)["mode"] == "保持"

    for name, stages in (("计算机原理", 8), ("电脑硬件", 7), ("外语", 5), ("思维与表达", 3), ("心理与人际", 3), ("身体与健康", 4), ("理财与法律常识", 3)):
        assert len(courses.outline(name)) == stages, name
    assert "多相降压" in courses.brief("电脑硬件", "供电模块") and "RISC-V" in courses.brief("计算机原理", "指令集")
    assert courses.brief("外语：日语", "发音系统").startswith("This lesson: 发音系统")      # any language follows the built-in route
    assert sum(len(l) for st in courses.COURSES.values() for _, _, l in st) >= 540


def test_humanities_and_social_courses():
    from fanyi import courses

    new = ["历史与文明", "哲学与逻辑", "艺术与审美", "写作与文学", "演讲与谈判", "经济学", "法律基础", "生物与医学基础", "地理与环境", "领导与管理"]
    assert len(courses.COURSES) >= 29
    for name in new:
        stages = courses.COURSES[name]
        lessons = [l for _, _, ls in stages for l in ls]
        assert len(stages) == 7 and 32 <= len(lessons) <= 40, name
        assert len({l for l, _ in lessons}) == len(lessons) and all(len(p) >= 30 for _, p in lessons), name
        assert courses.brief(name, lessons[-1][0]).startswith("This lesson: " + lessons[-1][0])
    assert "不构成法律意见" in courses.brief("法律基础", "课程说明与法律的作用")
    assert "不能用来自我诊断" in courses.brief("生物与医学基础", "课程说明与生命的层次")


def test_study_plan():
    """The built-in plan: a valid order, every lesson scheduled once, nothing practised before it is taught."""
    from fanyi import courses, study

    pos = {c: i for i, c in enumerate(study.MASTER)}
    assert set(study.MASTER) == set(courses.COURSES) == set(study.PREREQ) == set(study.WHY) == set(study.CREATE)
    for c, pre in study.PREREQ.items():                      # a course never comes before what it rests on
        for p, k in pre:
            assert pos[p] < pos[c] and (k is None or 1 <= k <= len(courses.COURSES[p])), (c, p, k)
    for c, items in study.CREATE.items():                    # three things to make, the last one at the end of the course
        assert len(items) == 3 and items[-1][0] == len(courses.COURSES[c]) and all(len(t) > 15 for _, t in items), c
    links = study.links()
    linked = {lab for c in links for l in links[c] for lab in links[c][l].get("labs", [])}
    assert linked == set(study.LAB_LINKS) and len(linked) >= 69          # every experiment belongs to some lesson
    assert "projectile" in links["物理"]["抛体运动"]["labs"] and "抛体运动的射程与最大高度" in links["物理"]["抛体运动"]["laws"]
    assert sum(1 for c in links for l in links[c] if links[c][l].get("laws")) >= 60
    field_of = {r["name"]: r["field"] for r in __import__("fanyi.laws", fromlist=["x"]).as_dicts()}

    for name, _, wanted in study.TRACKS:
        first = study.plan(name, 4, 1, 31)
        days, start = [], 1
        while start <= first["total_days"]:
            days += study.plan(name, 4, start, 31)["days"]
            start += 31
        assert [d["day"] for d in days] == list(range(1, first["total_days"] + 1))
        taught = [(t["course"], t["lesson"]) for d in days for t in d["lessons"]]
        want = [(c, l) for c in study.closure(wanted) for _, _, ls in courses.COURSES[c] for l, _ in ls]
        assert sorted(taught) == sorted(want) and len(set(taught)) == len(taught), name      # each lesson exactly once
        seen, used = {}, set()
        for d in days:
            assert 1 <= len(d["lessons"]) <= 2 and len({t["course"] for t in d["lessons"]}) <= 2
            for t in d["lessons"]:
                for p, k in study.PREREQ[t["course"]]:       # what the course rests on has been taught far enough
                    need = sum(len(ls) for _, _, ls in courses.COURSES[p][:k if k is not None else None])
                    assert seen.get(p, 0) >= need, (name, d["day"], t["course"], p)
            for t in d["lessons"]:
                seen[t["course"]] = seen.get(t["course"], 0) + 1
            own = {e for dd in days[:d["day"]] for t in dd["lessons"] for e in study.examples_for(t["course"], t["lesson"], t["points"], 6, t["stage"])}
            fields = {f for c, n in seen.items() for f in study.COURSE_FIELDS.get(c, [])}             # fields of courses already under way
            assert all(e in own or field_of[e] in fields for e in d["examples"]), (name, d["day"], d["examples"])   # no problem from a field not yet begun
            assert not set(d["examples"]) & used, (name, d["day"])                                    # and none twice
            used |= set(d["examples"])
            past = {lab for dd in days[:d["day"]] for t in dd["lessons"] for lab in t["labs"]}
            assert set(d["labs"]) <= past, (name, d["day"])
            assert [r["lesson"] for r in d["review"]] == ([t["lesson"] for t in days[d["day"] - 2]["lessons"]] if d["day"] > 1 else [])
        assert sum(first["minutes"].values()) == 240 and first["per_day"] == 2
    assert study.plan("打好地基", 8)["per_day"] == 4 and sum(study.plan("打好地基", 1)["minutes"].values()) == 60
    assert study.plan("没有这个目标", 4)["track"] == "打好地基"
    day1 = study.plan("打好地基", 4, 1, 1)["days"][0]
    assert day1["make"] and day1["labs"] == ["pendulum"] and day1["review"] == []


LESSON_EXAMPLE_SHARE = {     # least share of a course's examples whose numbers are recomputed by the test
    "数学": 0.8, "物理": 0.8, "化学": 0.7, "科学基础": 0.4, "身体与健康": 0.3,
    "算法与编程": 0.7, "计算机原理": 0.6, "电脑硬件": 0.5, "人工智能": 0.6,
    "电子技术": 0.75, "智能手机原理": 0.6, "机器人": 0.6, "汽车工程": 0.6, "工程与创造": 0.5, "外骨骼与可穿戴机器人": 0.55,
    "经济学": 0.55, "理财与法律常识": 0.5, "法律基础": 0, "领导与管理": 0.2, "心理与人际": 0, "思维与表达": 0.15,
    "历史与文明": 0, "哲学与逻辑": 0.15, "艺术与审美": 0.1, "地理与环境": 0.55,
    "写作与文学": 0, "演讲与谈判": 0.15, "生物与医学基础": 0.5, "外语": 0.2,
}


def test_every_lesson_has_a_worked_example():
    """One example with a full solution per lesson; every stated number is recomputed here."""
    import importlib.util
    from pathlib import Path

    from fanyi import courses, lesson_examples, study

    spec = importlib.util.spec_from_file_location("check_lesson_examples", Path(__file__).with_name("check_lesson_examples.py"))
    checker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checker)
    assert set(LESSON_EXAMPLE_SHARE) == set(courses.COURSES)
    raw = lesson_examples.raw()
    found = checker.problems(raw, LESSON_EXAMPLE_SHARE)
    assert not found, "\n".join(found[:30])
    assert set(raw) == set(courses.COURSES) and sum(lesson_examples.count().values()) == sum(len(ls) for st in courses.COURSES.values() for _, _, ls in st)
    questions = [item[0] for items in raw.values() for item in items.values()]
    assert len(set(questions)) == len(questions)                 # no example reused for two lessons
    one = lesson_examples.get("物理", "抛体运动")
    assert one and one["checked"] and len(one["steps"]) >= 2 and lesson_examples.get("物理", "没有这一节") is None
    for track in ("打好地基", "全部课程"):                        # so no day of a plan is without worked examples
        first = study.plan(track, 4, 1, 31)
        days, start = [], 1
        while start <= first["total_days"]:
            days += study.plan(track, 4, start, 31)["days"]
            start += 31
        assert all(t["example"] and t["example"]["q"] for d in days for t in d["lessons"]), track


def test_recording_comes_back_with_timed_lines(llm, monkeypatch):
    """A recording is returned as timed lines for the subtitle player, and text made in the page can be downloaded."""
    import json, threading, urllib.request
    from urllib.parse import quote

    from fanyi import server

    monkeypatch.setenv("FANYI_SPEECH_MODEL", "whisper-test")
    httpd = server.LocalServer(("127.0.0.1", 0), server.Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{httpd.server_address[1]}"
    head = {"X-Fanyi-Token": server.TOKEN}
    try:
        req = urllib.request.Request(f"{base}/api/audio?name={quote('talk.wav')}&target=&bilingual=1", data=b"RIFF" + b"\0" * 2000, headers=head, method="POST")
        lines = [json.loads(l) for l in urllib.request.urlopen(req).read().decode().splitlines() if l.strip()]
        cues = next(m["cues"] for m in lines if "cues" in m)
        assert cues == [{"s": 0.0, "e": 1.5, "src": "hello", "dst": "译:hello"}, {"s": 1.5, "e": 3.0, "src": "bye", "dst": "译:bye"}]
        req = urllib.request.Request(f"{base}/api/audio?name={quote('talk.wav')}&no_translate=1", data=b"RIFF" + b"\0" * 2000, headers=head, method="POST")
        lines = [json.loads(l) for l in urllib.request.urlopen(req).read().decode().splitlines() if l.strip()]
        assert [c["dst"] for c in next(m["cues"] for m in lines if "cues" in m)] == ["", ""]      # nothing was translated

        def save(body):
            r = urllib.request.Request(f"{base}/api/savefile", data=json.dumps(body).encode(), headers=head, method="POST")
            return json.load(urllib.request.urlopen(r))

        got = save({"name": "../../talk.srt", "text": "1\n00:00:00,000 --> 00:00:01,500\n你好\n"})
        assert got["name"] == "talk.srt"                                                       # no path may be smuggled in
        text = urllib.request.urlopen(base + got["download"]).read().decode()
        assert "你好" in text
        assert "error" in save({"name": "x.srt", "text": "  "})
    finally:
        httpd.shutdown()


def test_doubao_voice_call_through_the_bridge(monkeypatch, tmp_path):
    """The page's call events reach a stand-in for the Doubao voice service as its binary frames, and come back as page events."""
    import asyncio, base64, gzip, json, threading

    from websockets.asyncio.client import connect
    from websockets.asyncio.server import serve

    from fanyi import bridge, config, doubao

    # The two byte examples printed in the interface description.
    assert list(doubao.frame(doubao.START_CONNECTION, {})) == [17, 20, 16, 0, 0, 0, 0, 1, 0, 0, 0, 2, 123, 125]
    sid = "75a6126e-427f-49a1-a2c1-621143cb9db3"
    want = [17, 20, 16, 0, 0, 0, 0, 100, 0, 0, 0, 36] + list(sid.encode()) + [0, 0, 0, 60]
    got = doubao.frame(doubao.START_SESSION, {"dialog": {"bot_name": "豆包", "dialog_id": "", "extra": None}}, sid)
    assert list(got[:len(want)]) == want and len(got) == len(want) + 60
    assert doubao.split_key(" 1234567890 ,tok-EN_x ") == ("1234567890", "tok-EN_x") and doubao.split_key("123：abc") == ("123", "abc")
    with pytest.raises(ValueError):
        doubao.split_key("only-one-thing")
    audio = doubao.frame(doubao.AUDIO, b"\x01\x02", sid, audio=True)
    assert audio[1] == 0x24 and audio[2] == 0 and audio.endswith(b"\x00\x00\x00\x02\x01\x02")

    def reply(event, body, kind=doubao.FULL_SERVER, packed=False, session=sid):
        raw = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
        if packed:
            raw = gzip.compress(raw)
        ser = doubao.RAW if isinstance(body, bytes) else doubao.JSON_
        s = session.encode()
        return bytes([0x11, (kind << 4) | 4, (ser << 4) | (1 if packed else 0), 0]) + event.to_bytes(4, "big") + len(s).to_bytes(4, "big") + s + len(raw).to_bytes(4, "big") + raw

    assert doubao.parse(reply(550, {"content": "你好"}, packed=True)) == {"event": 550, "payload": {"content": "你好"}}
    assert doubao.parse(reply(352, b"\x00\x01", kind=doubao.AUDIO_SERVER)) == {"event": 352, "payload": b"\x00\x01"}
    err = bytes([0x11, 0xF0, 0x10, 0]) + (45000003).to_bytes(4, "big") + (17).to_bytes(4, "big") + b'{"error": "idle"}'
    assert doubao.parse(err) == {"error": "idle", "code": 45000003}

    seen = {"headers": None, "events": [], "session": None, "audio": b"", "start": None}
    ready, port = threading.Event(), {}

    async def service(ws):
        seen["headers"] = dict(ws.request.headers)
        if ws.request.headers.get("X-Api-Access-Key") != "good-token":
            return await ws.close(4401, "bad token")
        async for raw in ws:
            event = int.from_bytes(raw[4:8], "big")
            seen["events"].append(event)
            if event == 1:
                await ws.send(reply(50, {}, session="conn-1"))
            elif event == 100:
                n = int.from_bytes(raw[8:12], "big")
                seen["session"] = raw[12:12 + n].decode()
                size = int.from_bytes(raw[12 + n:16 + n], "big")
                seen["start"] = json.loads(raw[16 + n:16 + n + size])
                await ws.send(reply(150, {"dialog_id": "d1"}, session=seen["session"]))
            elif event == 200:
                n = int.from_bytes(raw[8:12], "big")
                first = not seen["audio"]
                seen["audio"] += raw[16 + n:]
                if first:     # one spoken turn: heard, recognised, answered in text and sound, finished
                    s = seen["session"]
                    await ws.send(reply(450, {"question_id": "q"}, session=s))
                    await ws.send(reply(451, {"results": [{"text": "你", "is_interim": True}]}, session=s))
                    await ws.send(reply(451, {"results": [{"text": "你好吗", "is_interim": False}]}, packed=True, session=s))
                    await ws.send(reply(550, {"content": "How are "}, session=s))
                    await ws.send(reply(550, {"content": "you?"}, session=s))
                    await ws.send(reply(352, b"\x10\x00\x20\x00", kind=doubao.AUDIO_SERVER, session=s))
                    await ws.send(reply(359, {"status_code": "20000000"}, session=s))

    def run():
        async def main():
            server = await serve(service, "127.0.0.1", 0, max_size=None)
            port["n"] = server.sockets[0].getsockname()[1]
            ready.set()
            await server.serve_forever()
        asyncio.run(main())

    threading.Thread(target=run, daemon=True).start()
    assert ready.wait(5)
    fake = f"ws://127.0.0.1:{port['n']}/api/v3/realtime/dialogue"
    for v in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy", "ALL_PROXY", "all_proxy"):
        monkeypatch.delenv(v, raising=False)
    monkeypatch.setenv("FANYI_CONFIG", str(tmp_path / "cfg.json"))
    monkeypatch.setenv("FANYI_DOUBAO_WS_URL", fake)

    assert doubao.check("app-1 good-token", fake) == "OK"
    with pytest.raises(RuntimeError):
        doubao.check("app-1 wrong", fake)

    assert seen["events"] == [1, 2]                      # the check opened and closed a connection, nothing more
    seen["events"].clear()
    config.save({"keys": {"doubao_voice": "app-1 good-token"}})
    s = config.resolve()
    assert s["realtime_provider"] == "doubao_voice" and s["realtime_model"] == "1.2.1.1"       # the only realtime key saved
    bridge_port = bridge.start("127.0.0.1", 0, "tok", lambda q: "Interpret between 中文 and English.")

    async def page():
        got = []
        async with connect(f"ws://127.0.0.1:{bridge_port}/?k=tok&a=中文&b=English") as ws:
            await ws.send(json.dumps({"type": "input_image_buffer.append", "image": "xx"}))
            await ws.send(json.dumps({"type": "input_audio_buffer.append", "audio": base64.b64encode(b"\x01\x00\x02\x00").decode()}))
            while not any(m["type"] == "response.done" for m in got):
                got.append(json.loads(await asyncio.wait_for(ws.recv(), 5)))
        return got

    events = asyncio.run(page())
    kinds = [m["type"] for m in events]
    assert kinds == ["notice", "input_audio_buffer.speech_started", "conversation.item.input_audio_transcription.completed",
                     "response.audio_transcript.delta", "response.audio_transcript.delta", "response.audio.delta", "response.done"], kinds
    assert events[2]["transcript"] == "你好吗" and "".join(m["delta"] for m in events[3:5]) == "How are you?"
    assert base64.b64decode(events[5]["delta"]) == b"\x10\x00\x20\x00" and "摄像头" in events[0]["message"]
    h = {k.lower(): v for k, v in seen["headers"].items()}
    assert h["x-api-app-id"] == "app-1" and h["x-api-resource-id"] == "volc.speech.dialog" and h["x-api-app-key"] == "PlgvMymc7f3tQnJ6"
    assert seen["audio"] == b"\x01\x00\x02\x00" and seen["events"][:3] == [1, 100, 200]
    start = seen["start"]
    assert start["tts"]["audio_config"] == {"channel": 1, "format": "pcm_s16le", "sample_rate": 24000}
    assert start["dialog"]["system_role"].startswith("Interpret") and start["dialog"]["extra"]["model"] == "1.2.1.1"
    import time
    for _ in range(30):               # hanging up ends the session properly
        if 102 in seen["events"]:
            break
        time.sleep(0.1)
    assert 102 in seen["events"]

    async def bad_page():
        config.save({"keys": {"doubao_voice": "just-one"}})
        async with connect(f"ws://127.0.0.1:{bridge_port}/?k=tok") as ws:
            return json.loads(await asyncio.wait_for(ws.recv(), 5))

    assert "空格" in asyncio.run(bad_page())["error"]["message"]


def test_exercise_drawing_is_served_to_the_page_only(monkeypatch):
    import threading, urllib.error, urllib.request
    from http.server import ThreadingHTTPServer
    from urllib.parse import quote
    from fanyi import server

    for v in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy", "ALL_PROXY", "all_proxy"):
        monkeypatch.delenv(v, raising=False)
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{httpd.server_address[1]}/api/figure?name="
    try:
        r = urllib.request.urlopen(base + quote("俯卧撑") + "&k=" + server.TOKEN)     # the way an <img> asks for it
        body = r.read().decode("utf-8")
        assert r.headers["Content-Type"].startswith("image/svg+xml") and body.startswith("<svg") and "起始" in body
        for bad in (base + quote("俯卧撑") + "&k=wrong", base + quote("没有这个动作") + "&k=" + server.TOKEN):
            with pytest.raises(urllib.error.HTTPError):
                urllib.request.urlopen(bad)
    finally:
        httpd.shutdown()


def test_on_a_phone_the_page_itself_needs_the_token(monkeypatch):
    """Every app on a phone can reach 127.0.0.1. The page carries the token that opens the saved keys, so in the
    phone apps the page is given only to the app's own window, which knows the token; and no site may frame it."""
    import json, threading, urllib.error, urllib.request
    from http.server import ThreadingHTTPServer
    from fanyi import server

    for v in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy", "ALL_PROXY", "all_proxy"):
        monkeypatch.delenv(v, raising=False)
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{httpd.server_address[1]}"
    try:
        r = urllib.request.urlopen(base + "/")                      # a computer: the page opens as before
        assert server.TOKEN in r.read().decode("utf-8")
        assert r.headers["X-Frame-Options"] == "DENY" and "frame-ancestors 'none'" in r.headers["Content-Security-Policy"]
        monkeypatch.setattr(server, "GATED", True)                   # a phone
        for bad in (base + "/", base + "/?k=guess", base + "/api/backup"):
            with pytest.raises(urllib.error.HTTPError) as e:
                urllib.request.urlopen(bad)
            assert e.value.code == 403 and server.TOKEN not in (e.value.read() or b"").decode("utf-8", "replace")
        assert server.TOKEN in urllib.request.urlopen(base + "/?k=" + server.TOKEN).read().decode("utf-8")
        # the computer app: the page is shut too, with words saying how to get in; "is fanyi running" needs no token
        with pytest.raises(urllib.error.HTTPError) as e:
            urllib.request.urlopen(base + "/")
        said = e.value.read().decode("utf-8")
        assert e.value.code == 403 and "图标" in said and server.TOKEN not in said
        hello = json.loads(urllib.request.urlopen(base + "/api/hello").read())
        assert hello == {"app": "fanyi", "started": server.STARTED, "gated": True} and server.TOKEN not in json.dumps(hello)
    finally:
        httpd.shutdown()
    # a language typed with a slash does not become a folder in the name of the translated file
    assert server.name_part("英语/美式") == "英语美式" and server.name_part("..") == "translated" and server.name_part("a" * 50) == "a" * 20


def test_a_dish_the_collection_lacks_is_written_checked_and_kept(llm, monkeypatch, tmp_path):
    """Any dish can be asked for: the model writes it in the form of the collection, the same checks run on it, what
    can be put right without guessing is put right, a draft that fails is sent back, and the dish is kept."""
    from fanyi import recipes
    from tests import mock_llm

    monkeypatch.setenv("FANYI_DATA", str(tmp_path / "data"))
    recipes.load_mine()
    assert recipes.MINE_RECIPES == {}
    eng = Engine(Options())
    try:
        mock_llm.H.recipes = 0
        assert recipes.compose(eng, "宫保鸡丁") == {"id": "中国·川菜/宫保鸡丁", "have": True} and mock_llm.H.recipes == 0     # in the collection: not written again
        with pytest.raises(TranslationError, match="菜名"):
            recipes.compose(eng, "  ")
        with pytest.raises(TranslationError, match="不是一道菜"):
            recipes.compose(eng, "石头")
        k = recipes.compose(eng, "试验蛋酱面")["id"]
        assert k == "我的菜谱/试验蛋酱面" and recipes.MINE_RECIPES[k]["model"] == "test-model"
        r = recipes.full(k)
        assert r["mine"] and r["origin"] == "意大利" and r["set"] == "我的" and r["taste"]["fix"] and r["nutrition"]["kcal"] > 300
        assert "试验奶酪粉" not in recipes.FOOD or recipes.FOOD["试验奶酪粉"] == (420.0, 36.0, 28.0, 3.0)                # the model's figures, where the table has none
        assert recipes.problems([recipes.MINE_RECIPES[k]]) == [] and k not in recipes.RECIPES
        made = recipes.made(recipes.MINE_RECIPES[k], 2)
        assert next(i for i in made["items"] if i["name"] == "意大利面")["grams"] == 400 and next(i for i in made["items"] if i["name"] == "清水")["grams"] == 2000
        steps = recipes.plan(recipes.MINE_RECIPES[k])
        assert [s["heat"] for s in steps if s["stage"] == "cook"] == [["大火"], ["中火"], ["中小火", "关火"]] and all(s["seconds"] for s in steps if s["stage"] == "cook")
        assert any(s["id"] == k and "意大利" in s["has"] for s in recipes.summaries()) and {p["kind"] for p in r["pairs"]} == {"蔬菜", "汤"}
        # a draft with an amount left open and an item never used is sent back with what was wrong, and comes back right
        notes, before = [], mock_llm.H.recipes
        k2 = recipes.compose(eng, "要改的面", note=notes.append)["id"]
        assert mock_llm.H.recipes == before + 2 and "did not pass the checks" in mock_llm.H.seen[-1][1]["messages"][-1]["content"]
        assert "盐 is never used" in mock_llm.H.seen[-1][1]["messages"][-1]["content"] and len(notes) == 1 and "没通过检查" in notes[0]
        # taught like the collection: the order said in words (先 … 最后), the pot named, no spoonfuls of its own
        assert "step 1 must begin with 先" in mock_llm.H.seen[-1][1]["messages"][-1]["content"] and "begins with 最后" in recipes._RULES
        assert recipes._untaught(recipes.MINE_RECIPES[k]["steps"]) == [] and recipes._untaught(recipes.MINE_RECIPES[k2]["steps"]) == []
        assert recipes._untaught(["先打蛋", "再舀一勺面糊，中火 1 分钟", "然后加两勺水", "最后盛出"]) == ["the heat is on but no pot or pan is named (炒锅, 不粘平底锅, 带盖的汤锅 …)",
                                                                                 "step 3 gives a spoonful of its own (两勺): name the item in braces or say 一点"]
        assert "losing weight" not in mock_llm.H.seen[-1][1]["messages"][-1]["content"]
        recipes.compose(eng, "宫保鸡丁", diet=False)
        k3 = recipes.compose(eng, "试验蒸鱼", wishes="不要辣", diet=True)["id"]
        assert "losing weight" in mock_llm.H.seen[-1][1]["messages"][-1]["content"] and "不要辣" in mock_llm.H.seen[-1][1]["messages"][-1]["content"]
        assert recipes.full(k3)["diet"] and len(recipes.MINE_RECIPES) == 3
        # a dish from the catalogue is written with what the catalogue says it is
        from fanyi import dishes

        k4 = recipes.compose(eng, "开水白菜", about=dishes.about("开水白菜"))["id"]
        assert "from a catalogue of dishes: 中国 川菜，蔬菜：白菜心" in mock_llm.H.seen[-1][1]["messages"][-1]["content"]
        assert dishes.find(q="开水白菜")["dishes"][0]["id"] == k4 and recipes.remove_mine(k4) and "id" not in dishes.find(q="开水白菜")["dishes"][0]
        # kept: read again from the data folder; removed: gone from it
        recipes.MINE_RECIPES.clear()
        recipes.load_mine()
        assert set(recipes.MINE_RECIPES) == {k, k2, k3} and isinstance(recipes.MINE_RECIPES[k]["items"][0], tuple)
        assert recipes.remove_mine(k2) and not recipes.remove_mine(k2) and not recipes.remove_mine("中国·川菜/宫保鸡丁")
        recipes.load_mine()
        assert set(recipes.MINE_RECIPES) == {k, k3} and "中国·川菜/宫保鸡丁" in recipes.RECIPES
        # a backup carries them; what a backup brings is checked like everything else
        import json as js

        kept = js.loads(js.dumps(list(recipes.MINE_RECIPES.values()), ensure_ascii=False))
        recipes.remove_mine(k)
        broken = {**kept[0], "name": "坏的", "steps": kept[0]["steps"][:2]}
        assert recipes.restore_mine(kept + [broken, {"cuisine": "中国·川菜", "name": "冒充"}, "x"]) == 2 and recipes.restore_mine(None) == 0
        assert set(recipes.MINE_RECIPES) == {k, k3} and recipes.full(k)["nutrition"]["kcal"] > 300
    finally:
        recipes.MINE_RECIPES.clear()


def test_the_computer_app_keeps_its_page_token_to_this_user(monkeypatch, tmp_path):
    """The token that opens the computer app's page is kept in a file only its user can read, stays the same from one
    start to the next (the window survives the app restarting itself), and the launcher opens the page with it."""
    import os
    import stat
    import threading

    from fanyi import desktop, server

    monkeypatch.setenv("FANYI_CONFIG", str(tmp_path / "cfg" / "config.json"))
    f = desktop.token_file()
    assert f.parent == tmp_path / "cfg" and not f.exists()
    a = server.kept_token(f)
    assert len(a) >= 24 and f.read_text(encoding="utf-8") == a and server.kept_token(f) == a
    if os.name == "posix":
        assert stat.S_IMODE(f.stat().st_mode) == 0o600
    f.write_text("short", encoding="utf-8")                          # a damaged file is replaced, not trusted
    b = server.kept_token(f)
    assert b != "short" and len(b) >= 24
    assert desktop.with_token("http://127.0.0.1:8765/") == "http://127.0.0.1:8765/?k=" + b
    f.unlink()
    assert desktop.with_token("http://127.0.0.1:8765/") == "http://127.0.0.1:8765/"
    # the launcher recognises a running copy by asking, without the token
    monkeypatch.setattr(server, "GATED", True)
    httpd = server.LocalServer(("127.0.0.1", 0), server.Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        monkeypatch.setattr(desktop, "PORT", httpd.server_address[1])
        for v in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy"):
            monkeypatch.delenv(v, raising=False)
        assert desktop.running() == f"http://127.0.0.1:{httpd.server_address[1]}/"
    finally:
        httpd.shutdown()


def test_symbol_legends_name_what_is_in_the_formula():
    """Each letter of a formula is explained: the symbol as written in the formula, what it is, its unit."""
    import pathlib

    from fanyi import laws, laws_symbols

    rows = {r[1]: r for r in laws.LAWS}
    here = {f.stem[len("laws_symbols_"):] for f in pathlib.Path(laws.__file__).parent.glob("laws_symbols_*.py")}
    assert here <= set(laws_symbols.PARTS), here                     # every part written is loaded
    for name, legend in laws_symbols.SYMBOLS.items():
        assert name in rows, name
        assert legend and len({s for s, _, _ in legend}) == len(legend), name
        for s, what, unit in legend:
            assert s and s in rows[name][2] and 2 <= len(what) <= 40 and len(unit) <= 30, (name, s)
    shown = {r["name"]: r for r in laws.as_dicts()}
    assert all(shown[n]["symbols"] for n in laws_symbols.SYMBOLS)


def test_product_block_diagrams(monkeypatch):
    """A product's parts as boxes and what flows between them as coloured arrows, drawn by the app; the arrows are
    laid out so that one spanning several rows passes through room kept for it, not over other boxes."""
    import json
    import threading
    import urllib.error
    import urllib.parse
    import urllib.request

    from fanyi import diagram, products, server

    for name, links in products.LINKS.items():
        parts = [p[0] for p in products.PRODUCTS[name]["parts"]]
        assert diagram.problems(name, parts, links) == [], name
        L = diagram.layout(parts, links)
        boxes = {s[1]: xy for s, xy in L["at"].items() if s[0] == "box"}
        assert set(parts) <= set(boxes)
        for e in L["edges"]:                                          # every arrow goes down the rows (or up, drawn reversed)
            assert boxes[e["t"]][1] > boxes[e["s"]][1], (name, e)
            assert len(e["via"]) == round((boxes[e["t"]][1] - boxes[e["s"]][1]) / (diagram.BOX_H + diagram.GAP_Y)) - 1
        rows = {}
        for s, (x, y) in L["at"].items():
            rows.setdefault(y, []).append((x, x + (diagram.BOX_W if s[0] == "box" else diagram.LANE)))
        for spans in rows.values():                                   # nothing in a row overlaps
            spans.sort()
            assert all(a[1] <= b[0] for a, b in zip(spans, spans[1:])), name
        svg = diagram.svg(parts, links)
        assert svg.startswith("<svg") and svg.count('stroke-width="2.2"') == len(L["edges"]) and all(k in svg for k in {x[2] for x in links})
    assert diagram.problems("x", ["甲", "乙"], [("甲", "丙", "魔法"), ("甲", "甲", "电能")]) and "乙" in diagram.problems("x", ["甲", "乙"], [("甲", "丙", "电能")])[0]
    two = diagram.layout(["甲", "乙"], [("甲", "乙", "数据"), ("乙", "甲", "数据"), ("乙", "甲", "电能")])
    assert [e["both"] for e in two["edges"]] == [True, False]        # the same kind both ways is one arrow with two heads
    # served to the page, which shows it on the product's map
    for v in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy"):
        monkeypatch.delenv(v, raising=False)
    httpd = server.LocalServer(("127.0.0.1", 0), server.Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{httpd.server_address[1]}"
    try:
        r = urllib.request.urlopen(base + "/api/product/diagram?name=" + urllib.parse.quote("智能手机") + "&k=" + server.TOKEN)
        assert r.headers["Content-Type"].startswith("image/svg+xml") and b"<svg" in (plain := r.read())
        # the talk-through asks for the same drawing with the part it is speaking about lit; an unknown part lights nothing
        lit = urllib.request.urlopen(base + "/api/product/diagram?" + urllib.parse.urlencode({"name": "智能手机", "lit": "显示与触控", "k": server.TOKEN})).read()
        assert lit.count(b"#ffe7c2") == 1 and b'opacity="0.3"' in lit and b"#ffe7c2" not in plain
        odd = urllib.request.urlopen(base + "/api/product/diagram?" + urllib.parse.urlencode({"name": "智能手机", "lit": "<x>", "k": server.TOKEN})).read()
        assert odd == plain
        for bad in ("/api/product/diagram?name=x&k=" + server.TOKEN, "/api/product/diagram?name=" + urllib.parse.quote("智能手机")):
            with pytest.raises(urllib.error.HTTPError):
                urllib.request.urlopen(base + bad)
        got = json.loads(urllib.request.urlopen(urllib.request.Request(base + "/api/products", headers={"X-Fanyi-Token": server.TOKEN})).read())
        assert {p["name"]: p["diagram"] for p in got["products"]}["智能手机"] is True
    finally:
        httpd.shutdown()


def test_built_in_lesson_texts():
    """Lessons written out to be read without a model: each belongs to its course, is long enough to teach, and any
    drawing in it is a plain picture (no scripts, no outside links) that the page can show."""
    import pathlib
    import re
    import xml.etree.ElementTree as ET

    from fanyi import courses, lesson_texts

    here = {f.stem[len("lesson_text_"):] for f in pathlib.Path(lesson_texts.__file__).parent.glob("lesson_text_*.py")}
    assert here <= set(lesson_texts.PARTS), here                     # every part written is loaded
    for course, items in lesson_texts.raw().items():
        lessons = {t for st in courses.outline(course) for t in st["topics"]}
        assert set(items) <= lessons, (course, set(items) - lessons)
        for lesson, text in items.items():
            svgs = re.findall(r"<svg[\s\S]*?</svg>", text)
            words = re.sub(r"\s", "", re.sub(r"```[\s\S]*?```", "", re.sub(r"<svg[\s\S]*?</svg>", "", text)))   # code is not reading
            assert 900 <= len(words) <= 3200 and len(re.findall(r"^#{2,4} ", text, re.M)) >= 3, (course, lesson)
            for s in svgs:
                assert not re.search(r"<script|<foreignObject|\son\w+=|<image|<style|href=\"(?!#)", s, re.I), (course, lesson)
                root = ET.fromstring(s if "xmlns=" in s else s.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1))
                assert "viewBox" in root.attrib, (course, lesson)
    assert lesson_texts.get("没有这门课", "x") == ""


def test_lesson_answers_can_be_checked():
    """A learner types the numbers of their answer; they are compared with numbers a program computed, taken only from
    what the answer states (not from the mistakes it warns of)."""
    from fanyi import lesson_examples as E

    got = {(c, l): E.get(c, l)["nums"] for c, items in E.raw().items() for l in items}
    assert sum(1 for v in got.values() if v) >= 590
    assert all(isinstance(n, float) for v in got.values() for n in v)
    find = lambda start: next(v for (c, l), v in got.items() if E.raw()[c][l][2].startswith(start))
    assert find("(1) 都是 10 纳秒") == [10.0, 96.0, 51.2]            # not the 1 of "(1)"
    assert find("应该卖：利润增加 250 元") == [250.0]                 # not the 500 of the mistake
    assert 580000.0 in find("电子的速度不确定量至少约 5.8 × 10^5")      # a power of ten, checked as 5.79
    assert E.numbers("宽 8 m，长 12 m。", [("w", 8, "宽 8 m"), ("x", 0, "长 12 m")]) == [8.0, 12.0]


def test_law_drawings():
    """Common laws have a teaching drawing: plain shapes and text only, named after a law in the library, served alone."""
    import re
    import xml.etree.ElementTree as ET
    from fanyi import laws, laws_pics

    pics = laws_pics.all_pics()
    names = {row[1] for row in laws.LAWS}
    assert len(pics) >= 140 and set(pics) <= names
    allowed = {"svg", "g", "defs", "marker", "rect", "circle", "ellipse", "line", "polyline", "polygon", "path", "text", "tspan", "title"}
    for name, svg in pics.items():
        root = ET.fromstring(svg)
        assert all(e.tag.split("}")[-1] in allowed for e in root.iter()), name
        assert not re.search(r"\son\w+=|javascript:|<image|<script|<style", svg), name
    rows = {r["name"]: r for r in laws.as_dicts()}
    assert rows["欧姆定律"].get("pic") and "pic" not in rows["麦克斯韦方程组"]


def test_kitchen_drawings(monkeypatch):
    """Every kitchen technique has a drawing; a step shows the ones it uses, at most two; served alone, with the token."""
    import re
    import threading
    import urllib.error
    import urllib.parse
    import urllib.request
    import xml.etree.ElementTree as ET
    from fanyi import kitchen_pics, recipes, server

    pics = kitchen_pics.all_pics()
    assert set(pics) == set(kitchen_pics.NAMES)                         # one drawing for each technique, nothing else
    allowed = {"svg", "g", "defs", "marker", "rect", "circle", "ellipse", "line", "polyline", "polygon", "path", "text", "tspan", "title"}
    for name, svg in pics.items():
        root = ET.fromstring(svg)
        assert all(e.tag.split("}")[-1] in allowed for e in root.iter()), name
        assert not re.search(r"\son\w+=|javascript:|<image|<script|<style", svg), name
    assert [h["name"] for h in kitchen_pics.for_step("{黄瓜}切成 0.3 厘米的细丝，{蒜}切末。")] == ["切丝", "切末"]
    assert [h["name"] for h in kitchen_pics.for_step("把{胡萝卜}切成滚刀块，{土豆}切块，{洋葱}切片。")] == ["滚刀块", "切片"]
    assert kitchen_pics.for_step("汤汁蒸发一些就好。") == [] and [h["name"] for h in kitchen_pics.for_step("提醒：放进油里前用厨房纸吸干。")] == ["沥干吸干"]
    r = recipes.full(next(iter(recipes.RECIPES)))
    assert len(r["how"]) == len(r["steps"]) and all(len(h) <= 2 for h in r["how"])
    shown = sum(bool(kitchen_pics.for_step(s)) for x in recipes.RECIPES.values() for s in x["steps"])
    assert shown > 4000                                                 # about half of all steps come with a drawing
    for v in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy"):
        monkeypatch.delenv(v, raising=False)
    httpd = server.LocalServer(("127.0.0.1", 0), server.Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{httpd.server_address[1]}"
    try:
        r = urllib.request.urlopen(base + "/api/kitchen/pic?" + urllib.parse.urlencode({"name": "切丝", "k": server.TOKEN}))
        assert r.headers["Content-Type"].startswith("image/svg+xml") and r.read() == pics["切丝"].encode()
        for bad in ({"name": "不存在", "k": server.TOKEN}, {"name": "切丝"}):
            with pytest.raises(urllib.error.HTTPError):
                urllib.request.urlopen(base + "/api/kitchen/pic?" + urllib.parse.urlencode(bad))
    finally:
        httpd.shutdown()
