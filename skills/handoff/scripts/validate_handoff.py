#!/usr/bin/env python3
"""Validate that a Markdown handoff contains continuation-critical state."""

from __future__ import annotations

import re
import sys
from pathlib import Path


REQUIRED_SECTIONS = (
    "Objective",
    "Completion Criteria",
    "Repository State",
    "State of Play",
    "Decisions",
    "Remaining Work",
    "Failed Approaches",
    "Verification Evidence",
    "Artifacts",
    "Suggested Skills",
    "Exact Next Action",
)
STATE_SUBSECTIONS = ("Completed", "In Progress", "Blocked")
REPOSITORY_FIELDS = ("Workspace", "Branch", "Commit", "Working tree")
PLACEHOLDER_PATTERN = re.compile(
    r"(?im)^\s*(?:[-*]\s*)?(?:TODO|TBD|CHANGEME|INSERT(?:\s+.+)?(?:\s+HERE)?)\s*[.!]?$"
)


def section_body(text: str, title: str) -> str | None:
    match = re.search(
        rf"(?ms)^## {re.escape(title)}\s*$\n(.*?)(?=^## |\Z)",
        text,
    )
    return match.group(1).strip() if match else None


def validate(text: str) -> list[str]:
    errors: list[str] = []

    if not re.search(r"(?m)^# Handoff\s*$", text):
        errors.append("Missing title: # Handoff")

    bodies: dict[str, str] = {}
    for title in REQUIRED_SECTIONS:
        body = section_body(text, title)
        if body is None:
            errors.append(f"Missing required section: {title}")
        elif not body:
            errors.append(f"Empty required section: {title}")
        else:
            bodies[title] = body

    state = bodies.get("State of Play", "")
    for title in STATE_SUBSECTIONS:
        match = re.search(
            rf"(?ms)^### {re.escape(title)}\s*$\n(.*?)(?=^### |\Z)",
            state,
        )
        if match is None:
            errors.append(f"Missing State of Play subsection: {title}")
        elif not match.group(1).strip():
            errors.append(f"Empty State of Play subsection: {title}")

    repository = bodies.get("Repository State", "")
    for field in REPOSITORY_FIELDS:
        if not re.search(rf"(?mi)^\s*[-*]\s*{re.escape(field)}:\s*\S", repository):
            errors.append(f"Repository State requires a value for: {field}")

    if PLACEHOLDER_PATTERN.search(text):
        errors.append("Unresolved placeholder content detected")

    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: validate_handoff.py HANDOFF_PATH", file=sys.stderr)
        return 2

    path = Path(argv[1])
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        print(f"Unable to read handoff: {error}", file=sys.stderr)
        return 2

    errors = validate(text)
    if errors:
        print("Handoff validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Handoff structure valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
