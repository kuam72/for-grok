"""Built-in lesson texts: every lesson written out, so that it can be read without a model and without a network.

A part is a module lesson_text_<name>.py with TEXTS = {course: {lesson: text}}; the text is Markdown (headings,
lists, tables, code) and may hold drawings as inline SVG, which the page shows as pictures. The parts are listed by
name, because inside the packaged apps the modules are not files on disk; a part not written yet is skipped.
"""

from __future__ import annotations

import importlib

PARTS = ["physics", "math", "chemistry", "basics", "electronics", "programming", "ai", "computer", "hardware", "robotics", "auto",
         "making", "phone", "exo", "biology", "health", "geography", "language", "thinking", "people", "money", "history", "philosophy",
         "art", "writing", "speech", "economics", "law", "leadership"]
_ALL: dict | None = None


def raw() -> dict:
    global _ALL
    if _ALL is None:
        _ALL = {}
        for part in PARTS:
            try:
                module = importlib.import_module(f"{__package__}.lesson_text_{part}")
            except ModuleNotFoundError:
                continue
            for course, items in module.TEXTS.items():
                _ALL.setdefault(course, {}).update(items)
    return _ALL


def get(course: str, lesson: str) -> str:
    return raw().get(course, {}).get(lesson, "")


def count() -> dict:
    return {course: len(items) for course, items in raw().items()}
