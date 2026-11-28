"""One worked example with a full solution for every lesson of every course.

The examples live in lesson_examples_a.py … _f.py as
{course: {lesson: (question, [steps], answer, [checks])}}; a check is (expression, value, shown)
and is verified by the tests, so the numbers a learner reads are numbers a program has computed."""

from __future__ import annotations

import importlib

PARTS = "abcdef"
_ALL: dict | None = None


def raw() -> dict:
    """All examples as written: {course: {lesson: (question, steps, answer, checks)}}."""
    global _ALL
    if _ALL is None:
        _ALL = {}
        for part in PARTS:
            name = f"{__package__}.lesson_examples_{part}"
            try:
                module = importlib.import_module(name)
            except ModuleNotFoundError as e:
                if e.name != name:
                    raise
                continue                                  # a part that is not installed leaves its lessons without an example
            for course, items in module.EXAMPLES.items():
                _ALL.setdefault(course, {}).update(items)
    return _ALL


def get(course: str, lesson: str) -> dict | None:
    """The example of one lesson, ready for the page: question, steps, answer, and whether a program checked the numbers."""
    item = raw().get(course, {}).get(lesson)
    if not item:
        return None
    question, steps, answer, checks = item
    return {"q": question, "steps": list(steps), "a": answer, "checked": bool(checks)}


def count() -> dict:
    return {course: len(items) for course, items in raw().items()}
