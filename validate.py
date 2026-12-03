#!/usr/bin/env python3
"""Check that drafted cases have the fields a reviewer needs."""

REQUIRED = ("id", "title", "type", "steps", "expected")
TYPES = {"positive", "negative", "boundary"}


def validate_cases(cases):
    """Return a list of problem strings. An empty list means the suite is usable."""
    problems = []
    if not isinstance(cases, list) or not cases:
        return ["suite must be a non-empty list"]

    seen = set()
    for index, case in enumerate(cases, start=1):
        label = f"case {index}"
        if not isinstance(case, dict):
            problems.append(f"{label} is not an object")
            continue
        for field in REQUIRED:
            if field not in case:
                problems.append(f"{label} is missing {field}")
        case_id = case.get("id")
        if isinstance(case_id, str) and case_id.strip():
            if case_id in seen:
                problems.append(f"{label} repeats id {case_id}")
            seen.add(case_id)
        elif "id" in case:
            problems.append(f"{label} has a blank id")

        title = case.get("title")
        if "title" in case and (not isinstance(title, str) or not title.strip()):
            problems.append(f"{label} has a blank title")

        kind = case.get("type")
        if "type" in case and kind not in TYPES:
            problems.append(f"{label} has type {kind!r}; use positive, negative, or boundary")

        steps = case.get("steps")
        if "steps" in case and (not isinstance(steps, list) or not steps):
            problems.append(f"{label} needs at least one step")
        elif isinstance(steps, list):
            for step in steps:
                if not isinstance(step, str) or not step.strip():
                    problems.append(f"{label} has a blank step")
                    break

        expected = case.get("expected")
        if "expected" in case and (not isinstance(expected, str) or not expected.strip()):
            problems.append(f"{label} has a blank expected result")

    return problems
