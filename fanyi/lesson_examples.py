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
    return {"q": question, "steps": list(steps), "a": answer, "checked": bool(checks)}


def count() -> dict:
    return {course: len(items) for course, items in raw().items()}
