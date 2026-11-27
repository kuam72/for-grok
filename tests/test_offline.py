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
