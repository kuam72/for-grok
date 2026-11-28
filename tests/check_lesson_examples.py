"""Check a file of lesson examples.

Usage: python3 tests/check_lesson_examples.py fanyi/lesson_examples_a.py 课程[:最低验算比例] ...

A file defines EXAMPLES = {course: {lesson: (question, [steps], answer, [checks])}}.
A check is (expression, value, shown): the expression is evaluated by Python and must equal
the value to within 0.5%, and `shown` must appear in the answer or in a step, so that the
number the learner reads is the number that was verified."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def problems(examples: dict, wanted: dict[str, float]) -> list[str]:
    from fanyi import courses

    bad = []
    for course, share in wanted.items():
        if course not in courses.COURSES:
            bad.append(f"unknown course: {course}")
            continue
        lessons = [l for _, _, ls in courses.COURSES[course] for l, _ in ls]
        got = examples.get(course, {})
        bad += [f"{course}: no example for lesson “{l}”" for l in lessons if l not in got]
        bad += [f"{course}: “{l}” is not a lesson of this course" for l in got if l not in lessons]
        checked = 0
        for lesson, item in got.items():
            where = f"{course} / {lesson}"
            if not (isinstance(item, tuple) and len(item) == 4):
                bad.append(f"{where}: must be (question, [steps], answer, [checks])")
                continue
            q, steps, answer, checks = item
            if not (isinstance(q, str) and 20 <= len(q) <= 200):
                bad.append(f"{where}: question must be 20 to 200 characters, is {len(q) if isinstance(q, str) else 'not text'}")
            if not (isinstance(steps, list) and 2 <= len(steps) <= 6 and all(isinstance(s, str) and 6 <= len(s) <= 160 for s in steps)):
                bad.append(f"{where}: needs 2 to 6 steps of 6 to 160 characters each")
                continue
            if not (isinstance(answer, str) and 6 <= len(answer) <= 200):
                bad.append(f"{where}: answer must be 6 to 200 characters")
                continue
            if any('"' in t for t in [q, answer] + steps):
                bad.append(f"{where}: use Chinese quotation marks, not the ASCII double quote")
            if not isinstance(checks, list):
                bad.append(f"{where}: checks must be a list (empty if there is nothing to compute)")
                continue
            for c in checks:
                try:
                    expr, value, shown = c
                    result = eval(expr, {"__builtins__": __builtins__})
                    if isinstance(value, (int, float)) and not isinstance(value, bool):
                        if abs(result - value) > 5e-3 * max(1, abs(value)):
                            bad.append(f"{where}: {expr} = {result}, but the example says {value}")
                    elif result != value:
                        bad.append(f"{where}: {expr} = {result!r}, but the example says {value!r}")
                    if not isinstance(shown, str) or not (shown in answer or any(shown in s for s in steps)):
                        bad.append(f"{where}: “{shown}” does not appear in the answer or the steps")
                except Exception as e:  # a check that cannot be evaluated is a broken check
                    bad.append(f"{where}: check {c!r} failed to run: {e}")
            checked += bool(checks)
        if got and checked < share * len(lessons) - 1e-9:
            bad.append(f"{course}: only {checked} of {len(lessons)} examples are verified by a check; at least {share:.0%} are required")
    return bad


if __name__ == "__main__":
    spec = importlib.util.spec_from_file_location("m", sys.argv[1])
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    want = {}
    for arg in sys.argv[2:]:
        name, _, share = arg.partition(":")
        want[name] = float(share or 0)
    found = problems(mod.EXAMPLES, want)
    extra = [c for c in mod.EXAMPLES if c not in want]
    if extra:
        found.append("courses in the file that were not asked for: " + "、".join(extra))
    print("\n".join(found[:60]) if found else "OK " + "，".join(f"{c} {len(mod.EXAMPLES[c])}" for c in want))
    sys.exit(1 if found else 0)
