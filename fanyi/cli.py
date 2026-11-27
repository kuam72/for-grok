"""fanyi: translator for human and computer languages, powered by a large model."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

from . import __version__
from . import config
from .engine import AUTO_TARGET, STYLES, Engine, Options, TranslationError
from .formats import CODE_EXT, LANG_EXT, default_output, load_glossary, read_text, translate_file

EPILOG = """示例:
  fanyi text "今天天气不错" -t en              翻译一句话
  cat a.txt | fanyi text -t 日语                从管道读入
  fanyi text "Break a leg!" --alt 3 --notes     给出 3 种译法和译注
  fanyi file 合同.docx -t en --style professional --glossary 术语.csv --review
  fanyi file movie.srt -t zh                    翻译字幕，保留时间轴
  fanyi file main.c -t zh                       只翻译代码里的注释
  fanyi code main.c --to rust                   把 C 代码转成 Rust
  fanyi code "读取一个CSV文件，按第二列求和" --to python   用自然语言生成代码
  fanyi code main.c --explain                   把代码讲成大白话
  make 2>&1 | fanyi code - --explain            把报错翻译成人话并告诉你怎么修
  fanyi audio 会议.mp3 -t en                    语音转文字并翻译
  fanyi audio 电影.mp4 -t zh --srt --bilingual  给视频生成双语字幕
  fanyi ui                                      打开图形界面
  fanyi ui --lan                                让手机也能打开（扫码）
  fanyi setup                                   选择接入哪家大模型
  fanyi check                                   用真实模型自检翻译功能
  fanyi image 菜单.jpg -t zh                    翻译图片里的文字
  fanyi image 截图.png -q "这个报错是什么意思"   就图片提问
  fanyi chat -t en                              交互模式，输入一句翻一句
"""


def add_common(p: argparse.ArgumentParser, translation: bool = True) -> None:
    if translation:
        p.add_argument("-t", "--to", dest="target", default=os.environ.get("FANYI_TO", ""),
                       help="目标语言，如 en、英语、日语、French。默认：中文译成英文，其他语言译成中文")
        p.add_argument("-s", "--from", dest="source", default="", help="源语言（默认自动识别）")
        p.add_argument("--style", choices=list(STYLES), default="auto",
                       help="auto 自动 / chat 日常聊天 / professional 专业文档 / literary 文学 / marketing 营销文案")
        p.add_argument("--domain", default="", help="专业领域，如 法律、医学、半导体")
        p.add_argument("--glossary", type=Path, help="术语表：两列的 CSV/TSV（原文,译文）或 JSON")
        p.add_argument("--review", action="store_true", help="翻译后再审校一遍（更准，约两倍耗时和费用）")
    p.add_argument("-i", "--instructions", default="", help="额外要求，如“用敬语”“保留英文人名”")
    p.add_argument("--model", default="", help="临时换一个模型（默认用 fanyi setup 里配置的）")


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="fanyi", description="接入大模型的翻译器：人类语言互译、语音转文字、人话与代码互译",
                                 epilog=EPILOG, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--version", action="version", version=f"fanyi {__version__}")
    sub = ap.add_subparsers(dest="cmd", required=True)

    t = sub.add_parser("text", help="翻译文本（参数或标准输入）")
    t.add_argument("text", nargs="*", help="要翻译的文本；省略则从标准输入读取")
    t.add_argument("--alt", type=int, default=1, metavar="N", help="给出 N 种不同译法")
    t.add_argument("--notes", action="store_true", help="附上译注（歧义、习语、文化背景）")
    add_common(t)

    f = sub.add_parser("file", help="翻译文件：txt md html srt vtt docx pdf 及源代码注释")
    f.add_argument("paths", nargs="+", type=Path)
    f.add_argument("-o", "--output", type=Path, help="输出文件（多个输入时为输出目录）")
    f.add_argument("-j", "--jobs", type=int, default=4, help="并发请求数（默认 4）")
    add_common(f)

    c = sub.add_parser("code", help="人话↔代码：生成代码、讲解代码和报错、不同编程语言互转")
    c.add_argument("source", help="文件路径、一段需求描述或报错信息；写 - 表示从标准输入读取")
    c.add_argument("--to", dest="lang", default="", help="目标编程语言，任意语言均可，如 python、rust、c、sql")
    c.add_argument("--explain", action="store_true", help="把代码、报错、日志、命令翻译成大白话")
    c.add_argument("--lang", dest="human", default="简体中文", help="讲解所用的语言（默认简体中文）")
    c.add_argument("-o", "--output", type=Path, help="把结果写入文件")
    add_common(c, translation=False)

    au = sub.add_parser("audio", help="语音转文字并翻译：音频或视频文件，可输出字幕")
    au.add_argument("paths", nargs="+", type=Path)
    au.add_argument("--no-translate", action="store_true", help="只转文字，不翻译")
    au.add_argument("--srt", action="store_true", help="输出带时间轴的 .srt 字幕文件")
    au.add_argument("--bilingual", action="store_true", help="同时保留原文和译文")
    au.add_argument("--whisper", default=os.environ.get("FANYI_WHISPER", "small"), metavar="SIZE",
                    help="语音识别模型：tiny、base、small、medium、large-v3（越大越准越慢，默认 small）")
    au.add_argument("--speech-lang", default=None, metavar="CODE", help="语音的语言代码，如 zh、en、ja（默认自动识别）")
    au.add_argument("-o", "--output", type=Path, help="输出文件（多个输入时为输出目录）")
    au.add_argument("-j", "--jobs", type=int, default=4, help="并发请求数（默认 4）")
    add_common(au)

    im = sub.add_parser("image", help="识图：翻译图片里的文字，或就图片提问")
    im.add_argument("path", type=Path)
    im.add_argument("-q", "--question", default="", help="针对图片的问题；省略则翻译图中文字")
    add_common(im)

    ch = sub.add_parser("chat", help="交互模式：输入一行翻译一行")
    add_common(ch)

    ui = sub.add_parser("ui", help="打开图形界面（在浏览器里使用）")
    ui.add_argument("--port", type=int, default=8765)
    ui.add_argument("--lan", action="store_true", help="让同一 Wi-Fi 下的手机也能打开（HTTPS，摄像头和麦克风可用）")
    ui.add_argument("--no-browser", action="store_true", help="只启动服务，不自动打开浏览器")
    sub.add_parser("setup", help="选择并配置要接入的大模型")
    sub.add_parser("update", help="检查并安装新版本")
    ck = sub.add_parser("check", help="用真实大模型把翻译功能跑一遍并自动检查（会产生少量费用）")
    ck.add_argument("only", nargs="?", default="", help="只跑名称里包含这个词的项目")
    ck.add_argument("--model", default="", help="临时换一个模型来对比")
    return ap


def make_options(a: argparse.Namespace) -> Options:
    o = Options(model=a.model, instructions=a.instructions)
    if hasattr(a, "target"):
        o.target = a.target or AUTO_TARGET
        o.source = a.source or "detect automatically"
        o.style = a.style
        o.domain = a.domain
        o.review = a.review
        if a.glossary:
            o.glossary = load_glossary(a.glossary)
    return o


def emit(s: str) -> None:
    sys.stdout.write(s)
    sys.stdout.flush()


def cmd_text(a, eng: Engine) -> None:
    text = " ".join(a.text) if a.text else sys.stdin.read()
    if not text.strip():
        raise TranslationError("没有要翻译的内容。")
    if a.alt > 1 or a.notes:
        r = eng.translate_versions(text, max(1, a.alt), a.notes)
        for i, v in enumerate(r["versions"], 1):
            head = f"[{i}] " if len(r["versions"]) > 1 else ""
            print(f"{head}{v['translation']}")
            if len(r["versions"]) > 1:
                print(f"    — {v['approach']}")
        if r["notes"]:
            print("\n译注:")
            for n in r["notes"]:
                print(f"  • {n}")
        return
    if len(text) > 8000:
        from .formats import translate_long_text
        print(translate_long_text(eng, text, progress=progress_bar))
        return
    out = eng.translate(text, on_text=emit)
    if not out.endswith("\n"):
        emit("\n")


def progress_bar(done: int, total: int) -> None:
    if sys.stderr.isatty():
        sys.stderr.write(f"\r  {done}/{total}")
        if done == total:
            sys.stderr.write("\n")
        sys.stderr.flush()


def lang_tag(target: str) -> str:
    if target == AUTO_TARGET:
        return "translated"
    return re.sub(r"[^\w-]+", "_", target).strip("_")[:20] or "translated"


def cmd_file(a, eng: Engine) -> None:
    many = len(a.paths) > 1
    if many and a.output:
        a.output.mkdir(parents=True, exist_ok=True)
    failed = 0
    for src in a.paths:
        if not src.is_file():
            print(f"✗ 找不到文件：{src}", file=sys.stderr)
            failed += 1
            continue
        dst = default_output(src, lang_tag(eng.opts.target))
        if a.output:
            dst = a.output / dst.name if many else a.output
        print(f"→ {src}", file=sys.stderr)
        eng.brief = ""
        try:
            translate_file(eng, src, dst, workers=a.jobs, progress=progress_bar)
            print(f"✓ {dst}", file=sys.stderr)
        except TranslationError as e:
            print(f"✗ {src}: {e}", file=sys.stderr)
            failed += 1
    if failed:
        raise TranslationError(f"{failed} 个文件失败。")


def cmd_audio(a, eng: Engine) -> None:
    from .audio import TRANSCRIPT_NOTE, to_srt, transcribe
    from .formats import translate_many

    eng.opts.instructions = (TRANSCRIPT_NOTE + "\n" + eng.opts.instructions).strip()
    many = len(a.paths) > 1
    if many and a.output:
        a.output.mkdir(parents=True, exist_ok=True)

    def heard(done: float, total: float) -> None:
        if sys.stderr.isatty() and total:
            sys.stderr.write(f"\r  识别中 {min(100, int(done / total * 100))}%")
            sys.stderr.flush()

    failed = 0
    for src in a.paths:
        if not src.is_file():
            print(f"✗ 找不到文件：{src}", file=sys.stderr)
            failed += 1
            continue
        print(f"→ {src}", file=sys.stderr)
        try:
            segs, lang = transcribe(src, a.whisper, a.speech_lang, heard)
            if sys.stderr.isatty():
                sys.stderr.write("\n")
            print(f"  识别到语言：{lang}，共 {len(segs)} 段", file=sys.stderr)
            original = [s.text for s in segs]
            if a.no_translate:
                main_txt, second = original, None
            else:
                eng.brief = ""
                main_txt = translate_many(eng, original, workers=a.jobs, progress=progress_bar)
                second = main_txt if a.bilingual else None
                if a.bilingual:
                    main_txt = original
            if a.srt:
                out = to_srt(segs, main_txt, second)
            elif second:
                out = "\n".join(f"{o}\n{t}\n" for o, t in zip(main_txt, second))
            else:
                out = "\n".join(main_txt) + "\n"
            dst = None
            if a.srt or a.output:
                tag = lang if a.no_translate else lang_tag(eng.opts.target)
                dst = src.with_name(f"{src.stem}.{tag}.{'srt' if a.srt else 'txt'}")
                if a.output:
                    dst = a.output / dst.name if many else a.output
                dst.write_text(out, encoding="utf-8")
                print(f"✓ {dst}", file=sys.stderr)
            else:
                emit(out)
        except TranslationError as e:
            print(f"✗ {src}: {e}", file=sys.stderr)
            failed += 1
    if failed:
        raise TranslationError(f"{failed} 个文件失败。")


IMAGE_MIME = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp", ".gif": "image/gif"}


def cmd_image(a, eng: Engine) -> None:
    mime = IMAGE_MIME.get(a.path.suffix.lower())
    if not a.path.is_file() or not mime:
        raise TranslationError("请给出一张 jpg、png、webp 或 gif 图片。")
    out = eng.look(a.path.read_bytes(), mime, a.question, on_text=emit)
    if not out.endswith("\n"):
        emit("\n")


def cmd_code(a, eng: Engine) -> None:
    if a.source == "-":
        a.source = sys.stdin.read()
    if not a.source.strip():
        raise TranslationError("没有输入内容。")
    path = Path(a.source[:4096])
    is_file = len(a.source) < 4096 and "\n" not in a.source and path.is_file()
    to_file = bool(a.output)
    sink = None if to_file else emit
    if a.explain:
        code = read_text(path) if is_file else a.source
        out = eng.explain_code(code, a.human, on_text=sink)
    else:
        if is_file and not a.lang:
            raise TranslationError("请用 --to 指定要转成哪种编程语言，例如 --to python；想看讲解请加 --explain。")
        a.lang = a.lang or "Python"
        if is_file:
            src_lang = CODE_EXT.get(path.suffix.lower(), "")
            out = eng.convert_code(read_text(path), src_lang, a.lang, on_text=sink)
        else:
            out = eng.generate_code(a.source, a.lang, on_text=sink)
    if to_file:
        dst = a.output
        if dst.is_dir():
            stem = path.stem if is_file else "generated"
            dst = dst / (stem + LANG_EXT.get(a.lang.lower(), ".txt"))
        dst.write_text(out if out.endswith("\n") else out + "\n", encoding="utf-8")
        print(f"✓ {dst}", file=sys.stderr)
    elif not out.endswith("\n"):
        emit("\n")


def cmd_chat(a, eng: Engine) -> None:
    print("交互翻译。输入文字回车即翻译；/to 语言 切换目标语言；/quit 退出。", file=sys.stderr)
    prev = ""
    while True:
        try:
            line = input("» ")
        except (EOFError, KeyboardInterrupt):
            print(file=sys.stderr)
            return
        s = line.strip()
        if not s:
            continue
        if s in ("/quit", "/exit", "/q"):
            return
        if s.startswith("/to"):
            eng.opts.target = s[3:].strip() or AUTO_TARGET
            print(f"目标语言：{eng.opts.target}", file=sys.stderr)
            continue
        try:
            out = eng.translate(s, context=prev, on_text=emit)
            if not out.endswith("\n"):
                emit("\n")
            prev = (prev + "\n" + s)[-600:]
        except TranslationError as e:
            print(f"✗ {e}", file=sys.stderr)


def cmd_setup() -> None:
    cfg = config.load()
    keys = list(config.PROVIDERS)
    print("选择要接入的大模型：")
    for i, k in enumerate(keys, 1):
        print(f"  {i}. {config.PROVIDERS[k]['name']}")
    while True:
        n = input("输入序号：").strip()
        if n.isdigit() and 1 <= int(n) <= len(keys):
            break
    key = keys[int(n) - 1]
    preset = config.PROVIDERS[key]
    cfg["provider"] = key
    cfg["base_url"] = input(f"接口地址 [{preset['base_url']}]：").strip() or preset["base_url"]
    cfg["model"] = input(f"模型名 [{preset['model']}]：").strip() or preset["model"]
    if key != "ollama":
        import getpass
        k = getpass.getpass("API 密钥（输入时不显示，直接回车保持不变）：").strip()
        if k:
            cfg["api_key"] = k
    else:
        cfg.pop("api_key", None)
    config.save(cfg)
    print(f"已保存到 {config.config_path()}")
    try:
        r = Engine(Options()).complete("You are a connection test.", "Reply with the single word: OK")
        print(f"✓ 连接成功，模型回复：{r.strip()[:40]}")
    except TranslationError as e:
        print(f"✗ 连接测试失败：{e}")


def main(argv=None) -> int:
    a = build_parser().parse_args(argv)
    try:
        if a.cmd == "ui":
            from .server import serve
            serve(a.port, not a.no_browser, a.lan)
            return 0
        if a.cmd == "setup":
            cmd_setup()
            return 0
        if a.cmd == "check":
            import os
            from .check import run
            if a.model:
                os.environ["FANYI_MODEL"] = a.model
            return 1 if run(a.only) else 0
        if a.cmd == "update":
            from .update import run
            print(run())
            return 0
        eng = Engine(make_options(a))
        {"text": cmd_text, "file": cmd_file, "code": cmd_code, "audio": cmd_audio, "image": cmd_image, "chat": cmd_chat}[a.cmd](a, eng)
    except TranslationError as e:
        print(f"✗ {e}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\n已取消。", file=sys.stderr)
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
