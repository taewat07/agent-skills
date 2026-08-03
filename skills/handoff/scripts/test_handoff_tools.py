#!/usr/bin/env python3
"""Behavior tests for the handoff validation tools."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
VALIDATOR = SCRIPT_DIR / "validate_handoff.py"
SECRET_CHECKER = SCRIPT_DIR / "check_secrets.py"

VALID_HANDOFF = """\
# Handoff

## Objective
Ship the handoff skill upgrade without losing repository context.

## Completion Criteria
- Tests pass and the pull request is open.

## Repository State
- Workspace: `/workspace/agent-skills`
- Branch: `agent/upgrade-handoff-skill`
- Commit: `abc1234`
- Working tree: clean

## State of Play

### Completed
- Added the canonical template. Evidence: `skills/handoff/assets/handoff-template.md`.

### In Progress
- Pull request preparation. Evidence: branch named above.

### Blocked
- None — no known blockers.

## Decisions
- Keep the skill portable; avoid platform-specific hooks.

## Remaining Work
1. Run validation.
2. Push the branch and open the pull request.

## Failed Approaches
- None — no failed approaches relevant to continuation.

## Verification Evidence
- `python -m unittest skills/handoff/scripts/test_handoff_tools.py` → passed.

## Artifacts
- `skills/handoff/SKILL.md` — operating instructions.

## Suggested Skills
- `verification-before-completion` — verify claims before publishing.

## Exact Next Action
Run the repository-wide skill validator from the repository root.
"""


class ToolTestCase(unittest.TestCase):
    def run_tool(self, script: Path, content: str) -> subprocess.CompletedProcess[str]:
        with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8") as handle:
            handle.write(content)
            handle.flush()
            return subprocess.run(
                [sys.executable, str(script), handle.name],
                check=False,
                capture_output=True,
                text=True,
            )


class ValidateHandoffTests(ToolTestCase):
    def test_accepts_complete_handoff(self) -> None:
        result = self.run_tool(VALIDATOR, VALID_HANDOFF)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_rejects_missing_required_section(self) -> None:
        result = self.run_tool(
            VALIDATOR,
            VALID_HANDOFF.replace("## Exact Next Action", "## Later"),
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("Exact Next Action", result.stdout)

    def test_rejects_placeholder_content(self) -> None:
        result = self.run_tool(
            VALIDATOR,
            VALID_HANDOFF.replace(
                "Run the repository-wide skill validator from the repository root.",
                "TBD",
            ),
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("placeholder", result.stdout.lower())

    def test_rejects_incomplete_repository_state(self) -> None:
        result = self.run_tool(
            VALIDATOR,
            VALID_HANDOFF.replace("- Commit: `abc1234`\n", ""),
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("Commit", result.stdout)

    def test_rejects_empty_state_subsection(self) -> None:
        result = self.run_tool(
            VALIDATOR,
            VALID_HANDOFF.replace(
                "- None — no known blockers.\n\n## Decisions",
                "## Decisions",
            ),
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("Blocked", result.stdout)


class CheckSecretsTests(ToolTestCase):
    def test_accepts_handoff_without_detected_secrets(self) -> None:
        result = self.run_tool(SECRET_CHECKER, VALID_HANDOFF)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_detects_secret_without_echoing_it(self) -> None:
        secret = "ghp_abcdefghijklmnopqrstuvwxyz1234567890"
        result = self.run_tool(
            SECRET_CHECKER,
            VALID_HANDOFF.replace(
                "## Artifacts",
                f"Debug token: {secret}\n\n## Artifacts",
            ),
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("GitHub token", result.stdout)
        self.assertNotIn(secret, result.stdout + result.stderr)

    def test_detects_private_key(self) -> None:
        result = self.run_tool(
            SECRET_CHECKER,
            VALID_HANDOFF + "\n-----BEGIN PRIVATE KEY-----\n",
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("private key", result.stdout.lower())


if __name__ == "__main__":
    unittest.main()
