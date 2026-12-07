"""One worked example with a full solution for every lesson of every course.

The examples live in lesson_examples_a.py … _f.py as
{course: {lesson: (question, [steps], answer, [checks])}}; a check is (expression, value, shown)
and is verified by the tests, so the numbers a learner reads are numbers a program has computed."""

from __future__ import annotations

import importlib
import re

PARTS = "abcdef"
_ALL: dict | None = None


def raw() -> dict:
    """All examples as written: {course: {lesson: (question, steps, answer, checks)}}."""
    global _ALL
    if _ALL is None:
        _ALL = {}
        for part in PARTS:
            module = importlib.import_module(f"{__package__}.lesson_examples_{part}")
            for course, items in module.EXAMPLES.items():
                _ALL.setdefault(course, {}).update(items)
    return _ALL


def get(course: str, lesson: str) -> dict | None:
    """The example of one lesson, ready for the page: question, steps, answer, and whether a program checked the numbers."""
    item = raw().get(course, {}).get(lesson)
    if not item:
        return None
    question, steps, answer, checks = item
    question = re.sub(r"^题目(?:（(.+?)）)?[：:]\s*", lambda m: m.group(1) + "：" if m.group(1) else "", question)   # the page already labels it
    return {"q": question, "steps": list(steps), "a": answer, "checked": bool(checks), "nums": numbers(answer, checks)}


_NUM = re.compile(r"-?\d+(?:\.\d+)?(?:\s*[×x*]\s*10\s*\^\s*\(?-?\d+\)?|/\d+)?")


def numbers(answer: str, checks: list) -> list[float]:
    """The numbers the answer states that a program has checked: what a learner's own answer is compared with.
    Taken from how each check is shown (宽 8 m -> 8, 7/20 -> 0.35), only where that shown text is in the answer."""
    out: list[float] = []
    said = re.split(r"常见错误|最常见|易错|注意|错误是|容易", answer)[0]      # what the answer is, not the mistakes it warns of
    for check in checks:
        shown = check[2] if len(check) > 2 else ""
        if not shown or not re.search(r"(?<![\d.])" + re.escape(shown) + r"(?![\d.])", said):
            continue
        seen = []
        for m in _NUM.finditer(shown.replace("−", "-")):
            seen.append((_value(m.group()), _value(re.split(r"\s*[×x*]\s*10", m.group())[0])))
        value = check[1]
        want = [v for v in (value if isinstance(value, (list, tuple)) else [value]) if isinstance(v, (int, float)) and not isinstance(v, bool)]
        near = [s for s, head in seen if any(_close(s, v) or _close(head, v) for v in want)]    # 5.8 × 10^5 may be checked as 5.79
        if not near and seen and not any(want):          # a check that an equation holds (value 0): the number shown is the answer
            near = [seen[-1][0]]
        for v in near:
            if v not in out:
                out.append(v)
    return out


def _value(s: str) -> float:
    s = s.replace(" ", "")
    m = re.match(r"(-?[\d.]+)[×x*]10\^\(?(-?\d+)\)?$", s)
    if m:
        return float(f"{float(m.group(1)) * 10 ** int(m.group(2)):.6g}")
    a, _, b = s.partition("/")
    return round(float(a) / float(b), 6) if b and float(b) else float(a)


def _close(a: float, b: float) -> bool:
    return abs(a - b) <= max(0.011 * abs(b), 0.051 if abs(b) < 10 else 0.51)


def count() -> dict:
    return {course: len(items) for course, items in raw().items()}
