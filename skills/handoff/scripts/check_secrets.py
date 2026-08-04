#!/usr/bin/env python3
"""Detect common high-confidence secrets without printing matched values."""

from __future__ import annotations

import re
import sys
from pathlib import Path


PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("private key", re.compile(r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("OpenAI API key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b")),
    ("Anthropic API key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b")),
    ("AWS access key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("bearer token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/=-]{20,}")),
    (
        "credentialed database URL",
        re.compile(r"(?i)\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?)://[^\s:/]+:[^\s/@]+@"),
    ),
    (
        "assigned secret",
        re.compile(
            r"(?i)\b(?:api[_-]?key|secret|password|token)\s*[:=]\s*[\"']?[A-Za-z0-9._~+/=-]{12,}"
        ),
    ),
)


def findings(text: str) -> list[tuple[int, str]]:
    detected: list[tuple[int, str]] = []
    for name, pattern in PATTERNS:
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            detected.append((line, name))
    return sorted(set(detected))


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: check_secrets.py HANDOFF_PATH", file=sys.stderr)
        return 2

    path = Path(argv[1])
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        print(f"Unable to read handoff: {error}", file=sys.stderr)
        return 2

    detected = findings(text)
    if detected:
        print("Potential secrets detected; matched values suppressed:")
        for line, name in detected:
            print(f"- line {line}: {name}")
        return 1

    print("No high-confidence secrets detected")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
