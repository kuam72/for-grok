"""File formats: read a file, translate its text, write it back."""

from __future__ import annotations

import csv
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Callable

from .engine import Engine, TranslationError

CHUNK_CHARS = 3000  # plain text / Markdown per request
BATCH_CHARS = 2500  # segment formats per request
BATCH_SEGMENTS = 40
BRIEF_SAMPLE_CHARS = 60000

CODE_EXT = {
    ".c": "C", ".h": "C", ".cpp": "C++", ".cc": "C++", ".cxx": "C++", ".hpp": "C++",
    ".py": "Python", ".js": "JavaScript", ".mjs": "JavaScript", ".jsx": "JavaScript",
    ".ts": "TypeScript", ".tsx": "TypeScript", ".java": "Java", ".go": "Go",
    ".rs": "Rust", ".cs": "C#", ".rb": "Ruby", ".php": "PHP", ".swift": "Swift",
    ".kt": "Kotlin", ".sh": "Bash", ".bash": "Bash", ".zsh": "Zsh", ".ps1": "PowerShell",
    ".bat": "Batch", ".sql": "SQL", ".lua": "Lua", ".m": "Objective-C", ".scala": "Scala",
    ".r": "R", ".dart": "Dart", ".pl": "Perl", ".hs": "Haskell", ".ex": "Elixir",
    ".erl": "Erlang", ".clj": "Clojure", ".fs": "F#", ".vb": "Visual Basic",
    ".pas": "Pascal", ".f90": "Fortran", ".jl": "Julia", ".zig": "Zig", ".nim": "Nim",
    ".asm": "Assembly", ".s": "Assembly", ".v": "Verilog", ".vhd": "VHDL",
    ".sol": "Solidity", ".vue": "Vue", ".css": "CSS", ".scss": "SCSS",
    ".toml": "TOML", ".ini": "INI", ".cmake": "CMake", ".gradle": "Gradle",
    ".tf": "Terraform", ".proto": "Protocol Buffers", ".cob": "COBOL", ".lisp": "Lisp",
    ".ml": "OCaml", ".groovy": "Groovy", ".matlab": "MATLAB", ".ino": "Arduino C++",
}
LANG_EXT = {v.lower(): k for k, v in reversed(list(CODE_EXT.items()))}
LANG_EXT.update({
    "cpp": ".cpp", "py": ".py", "js": ".js", "ts": ".ts", "golang": ".go",
    "csharp": ".cs", "shell": ".sh", "html": ".html", "json": ".json", "yaml": ".yaml",
    "objc": ".m", "fortran": ".f90", "assembly": ".asm", "汇编": ".asm", "c语言": ".c",
})
TEXT_EXT = {".txt", ".md", ".markdown", ".rst", ".tex", ".html", ".htm", ".xml", ".json", ".yaml", ".yml", ".csv"}

Progress = Callable[[int, int], None]


def read_text(path: Path) -> str:
    data = path.read_bytes()
    for enc in ("utf-8-sig", "utf-16", "gb18030"):
        try:
            return data.decode(enc)
        except UnicodeError:
            continue
    raise TranslationError(f"无法识别 {path.name} 的文字编码。")


def load_glossary(path: Path) -> dict[str, str]:
    """CSV/TSV with two columns (source, translation) or a JSON object."""
    text = read_text(path)
    if path.suffix.lower() == ".json":
        data = json.loads(text)
        if not isinstance(data, dict):
            raise TranslationError("JSON 术语表必须是 {原文: 译文} 形式的对象。")
        return {str(k): str(v) for k, v in data.items()}
    delim = "\t" if "\t" in text else ","
    out = {}
    for row in csv.reader(text.splitlines(), delimiter=delim):
        if len(row) >= 2 and row[0].strip() and not row[0].lstrip().startswith("#"):
            out[row[0].strip()] = row[1].strip()
    return out


# ------------------------------------------------------------ plain text / md
def split_chunks(text: str, limit: int = CHUNK_CHARS) -> list[str]:
    """Split on blank lines into chunks of at most `limit` characters.

    Joining the chunks gives back the original text exactly. Fenced code blocks
    are never split.
    """
    parts = re.split(r"(\n\s*\n)", text)
    blocks, cur, fence = [], "", False
    for p in parts:
        cur += p
        if len(re.findall(r"^\s*(```|~~~)", p, re.M)) % 2:
            fence = not fence
        if not fence and not re.fullmatch(r"\n\s*\n", p):
            blocks.append(cur)
            cur = ""
    if cur:
        blocks.append(cur)

    chunks, cur = [], ""
    for b in blocks:
        if cur and len(cur) + len(b) > limit:
            chunks.append(cur)
            cur = ""
        cur += b
    if cur:
        chunks.append(cur)
    return chunks


def _split_ws(chunk: str) -> tuple[str, str, str]:
    body = chunk.strip()
    if not body:
        return chunk, "", ""
    start = chunk.index(body[0])
    return chunk[:start], body, chunk[start + len(body):]


def _run_parallel(jobs: list[Callable[[], object]], workers: int, progress: Progress | None):
    results: list = [None] * len(jobs)
    done = 0
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        futures = [pool.submit(j) for j in jobs]
        for i, f in enumerate(futures):
            results[i] = f.result()
            done += 1
            if progress:
                progress(done, len(jobs))
    return results


def translate_long_text(engine: Engine, text: str, workers: int = 4, progress: Progress | None = None) -> str:
    chunks = split_chunks(text)
    if len(chunks) > 1:
        engine.make_brief(text[:BRIEF_SAMPLE_CHARS])

    def job(i: int):
        lead, body, tail = _split_ws(chunks[i])
        if not body:
            return chunks[i]
        ctx = chunks[i - 1].strip()[-800:] if i else ""
        return lead + engine.translate(body, context=ctx).strip() + tail

    return "".join(_run_parallel([lambda i=i: job(i) for i in range(len(chunks))], workers, progress))


# ------------------------------------------------------------------ segments
def translate_many(engine: Engine, segments: list[str], workers: int = 4, progress: Progress | None = None) -> list[str]:
    """Translate a list of segments, batching them and keeping order."""
    batches, cur, size = [], [], 0
    for i, s in enumerate(segments):
        if cur and (size + len(s) > BATCH_CHARS or len(cur) >= BATCH_SEGMENTS):
            batches.append(cur)
            cur, size = [], 0
        cur.append(i)
        size += len(s)
    if cur:
        batches.append(cur)
    if len(batches) > 1:
        engine.make_brief("\n".join(segments)[:BRIEF_SAMPLE_CHARS])

    def job(idx: list[int]):
        ctx = "\n".join(segments[max(0, idx[0] - 5): idx[0]])
        return engine.translate_segments([segments[i] for i in idx], context=ctx)

    out = list(segments)
    for idx, res in zip(batches, _run_parallel([lambda b=b: job(b) for b in batches], workers, progress)):
        for i, t in zip(idx, res):
            out[i] = t
    return out


# ------------------------------------------------------------------ subtitles
_TIME = re.compile(r"^\s*\d{1,2}:\d{2}(:\d{2})?[.,]\d{1,3}\s*-->")


def translate_subtitles(engine: Engine, text: str, **kw) -> str:
    """SRT and WebVTT: translate cue text, keep numbering and timings."""
    lines = text.split("\n")
    cues: list[tuple[int, int]] = []  # [start, end) line ranges of cue text
    i = 0
    while i < len(lines):
        if _TIME.match(lines[i]):
            j = i + 1
            while j < len(lines) and lines[j].strip():
                j += 1
            if j > i + 1:
                cues.append((i + 1, j))
            i = j
        else:
            i += 1
    translated = translate_many(engine, ["\n".join(lines[a:b]) for a, b in cues], **kw)
    for (a, b), t in reversed(list(zip(cues, translated))):
        lines[a:b] = t.strip("\n").split("\n")
    return "\n".join(lines)


# ----------------------------------------------------------------------- docx
def _docx_paragraphs(doc):
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    def walk(parent, element):
        for child in element.iterchildren():
            tag = child.tag.rsplit("}", 1)[-1]
            if tag == "p":
                yield Paragraph(child, parent)
            elif tag == "tbl":
                for row in Table(child, parent).rows:
                    for cell in row.cells:
                        yield from walk(cell, cell._tc)

    seen = set()
    containers = [(doc, doc.element.body)]
    for sec in doc.sections:
        for part in (sec.header, sec.footer):
            if not part.is_linked_to_previous:
                containers.append((part, part._element))
    for parent, el in containers:
        for p in walk(parent, el):
            if id(p._p) not in seen:  # merged cells repeat
                seen.add(id(p._p))
                yield p


def translate_docx(engine: Engine, src: Path, dst: Path, **kw) -> None:
    try:
        import docx
    except ImportError:  # no python-docx on this device (iPhone): edit the file's XML directly
        return translate_docx_plain(engine, src, dst, **kw)

    doc = docx.Document(str(src))
    paras = [p for p in _docx_paragraphs(doc) if p.text.strip() and p.runs]
    translated = translate_many(engine, [p.text for p in paras], **kw)
    for p, t in zip(paras, translated):
        # Paragraph style is kept; the paragraph takes its first run's character
        # formatting, so mixed bold/italic inside one paragraph is flattened.
        p.runs[0].text = t
        for r in p.runs[1:]:
            r.text = ""
    doc.save(str(dst))


_DOCX_PARTS = re.compile(r"word/(document|header\d*|footer\d*|footnotes|endnotes)\.xml$")
_P_TAG = re.compile(r"<w:p[ >]|<w:p/>|</w:p>")
_T_RUN = re.compile(r"(<w:t(?:\s[^>]*)?>)(.*?)(</w:t>)", re.S)


def _leaf_paragraphs(xml: str) -> list[tuple[int, int]]:
    """(start, end) of every paragraph that contains no other paragraph."""
    out, stack = [], []
    for m in _P_TAG.finditer(xml):
        tag = m.group()
        if tag == "<w:p/>":
            continue
        if tag == "</w:p>":
            if stack:
                start, has_child = stack.pop()
                if not has_child:
                    out.append((start, m.end()))
                if stack:
                    stack[-1][1] = True
        else:
            stack.append([m.start(), False])
    return out


def translate_docx_plain(engine: Engine, src: Path, dst: Path, **kw) -> None:
    """Translate a .docx with the standard library only.

    The XML is edited as text, so everything that is not paragraph text
    (styles, tables, images, namespaces) passes through byte for byte. As with
    the python-docx path, a paragraph keeps its first run's character formatting.
    """
    import html
    import zipfile

    with zipfile.ZipFile(src) as zin:
        items = [(info, zin.read(info.filename)) for info in zin.infolist()]
    jobs = []  # (item index, paragraph span, matches of its text runs)
    texts = []
    parts = {}
    for i, (info, data) in enumerate(items):
        if not _DOCX_PARTS.match(info.filename):
            continue
        xml = data.decode("utf-8")
        parts[i] = xml
        for start, end in _leaf_paragraphs(xml):
            runs = list(_T_RUN.finditer(xml, start, end))
            text = html.unescape("".join(r.group(2) for r in runs))
            if runs and text.strip():
                jobs.append((i, runs))
                texts.append(text)
    if not texts:
        raise TranslationError("这个 Word 文件里没有找到可翻译的文字。")
    translated = translate_many(engine, texts, **kw)
    edits: dict[int, list[tuple[int, int, str]]] = {}
    for (i, runs), new in zip(jobs, translated):
        first = runs[0]
        opening = first.group(1)
        if "xml:space" not in opening:  # keep leading and trailing spaces of the translation
            opening = opening[:-1] + ' xml:space="preserve">'
        edits.setdefault(i, []).append((first.start(), first.end(), opening + html.escape(new, quote=False) + first.group(3)))
        for r in runs[1:]:
            edits[i].append((r.start(), r.end(), r.group(1) + r.group(3)))
    for i, changes in edits.items():
        xml = parts[i]
        for start, end, text in sorted(changes, reverse=True):
            xml = xml[:start] + text + xml[end:]
        parts[i] = xml
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for i, (info, data) in enumerate(items):
            zout.writestr(info, parts[i].encode("utf-8") if i in edits else data)


# ------------------------------------------------------------------------ pdf
def pdf_to_text(src: Path) -> str:
    from pypdf import PdfReader

    pages = [(pg.extract_text() or "").strip() for pg in PdfReader(str(src)).pages]
    text = "\n\n".join(p for p in pages if p)
    if not text.strip():
        raise TranslationError("这个 PDF 里提取不到文字（可能是扫描件），需要先做 OCR。")
    return text


# ----------------------------------------------------------------- dispatcher
def default_output(src: Path, tag: str) -> Path:
    ext = src.suffix.lower()
    if ext == ".pdf":
        ext = ".txt"
    return src.with_name(f"{src.stem}.{tag}{ext}")


APPLE_DOCS = {".pages": ("Pages 文稿", "Pages", "Word"), ".numbers": ("Numbers 表格", "Numbers", "CSV"), ".key": ("Keynote 讲演", "Keynote", "PDF")}
PICTURES = {".heic", ".heif", ".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tif", ".tiff"}
SOUNDS = {".m4a", ".mp3", ".wav", ".aac", ".caf", ".aif", ".aiff", ".amr", ".flac", ".ogg", ".opus", ".mp4", ".mov", ".m4v", ".webm", ".mkv"}
OFFICE = {".doc": "Word（.docx）", ".rtf": "Word（.docx）", ".xls": "CSV", ".xlsx": "CSV", ".ppt": "PDF", ".pptx": "PDF", ".epub": "纯文本（.txt）"}


def wrong_place(src: Path) -> str:
    """For a file this page cannot translate: what it is and what to do with it. Empty when the file is fine."""
    ext = src.suffix.lower()
    if ext in APPLE_DOCS and not (src.is_file() and src.read_bytes()[:2] != b"PK"):   # a plain-text .key file is not a Keynote deck
        kind, app, to = APPLE_DOCS[ext]
        return (f"{src.name} 是苹果的 {kind}，不能直接翻译。请在 iPhone、iPad 或 Mac 上用 {app} 打开它，"
                f"点右上角的“…”或“文件”菜单里的“导出”，导出为 {to} 或 PDF，再把导出的文件拿来翻译。")
    if ext in PICTURES:
        return f"{src.name} 是图片。要翻译图片里的文字，请用“识图”；这里翻译的是文档。"
    if ext in SOUNDS:
        return f"{src.name} 是录音或视频。要把里面说的话转成文字并翻译，请用“语音”；这里翻译的是文档。"
    if ext in OFFICE:
        return f"{src.name} 这种格式不能直接翻译。请先用原来的软件把它另存为 {OFFICE[ext]} 或 PDF，再拿来翻译。"
    return ""


def translate_file(engine: Engine, src: Path, dst: Path, workers: int = 4, progress: Progress | None = None) -> None:
    ext = src.suffix.lower()
    kw = dict(workers=workers, progress=progress)
    if ext == ".docx":
        translate_docx(engine, src, dst, **kw)
        return
    if ext == ".pdf":
        out = translate_long_text(engine, pdf_to_text(src), **kw)
    elif ext in (".srt", ".vtt"):
        out = translate_subtitles(engine, read_text(src), **kw)
    elif ext in TEXT_EXT or not ext:
        out = translate_long_text(engine, read_text(src), **kw)
    else:
        # Everything else is treated as source code or configuration, whatever
        # the language: only comments are translated.
        hint = wrong_place(src)
        if hint:
            raise TranslationError(hint)
        data = src.read_bytes()
        if b"\0" in data[:8192]:
            raise TranslationError(
                f"{src.name} 是二进制文件，无法翻译。支持文本、字幕、docx、pdf 和任意语言的源代码。"
            )
        out = engine.translate_comments(read_text(src))
        if progress:
            progress(1, 1)
    dst.write_text(out, encoding="utf-8")
