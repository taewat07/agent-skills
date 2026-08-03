---
name: verification-before-completion
description: Require fresh execution evidence before claiming work is complete, fixed, passing, deployable, or ready. Use at the end of every implementation, bug fix, refactor, migration, build, or test task and before committing, publishing, or handing off completed work.
---

# Verification before completion

Never make a success claim from confidence, code inspection, stale output, or another agent's report.

## Gate

Before any completion claim:

1. Identify the command or observation that directly proves each required outcome.
2. Run the complete verification now.
3. Read the full output, exit status, failure count, and warnings.
4. Compare results with the original acceptance criteria and failure symptom.
5. Inspect the final diff or artifact for unintended changes.
6. State the actual status with evidence. If verification fails or is unavailable, report that limitation instead of claiming success.

## Required evidence

- Tests pass: fresh test output with zero relevant failures.
- Bug fixed: original reproduction or regression test now passes.
- Build succeeds: build command exits successfully.
- Lint or type safety passes: corresponding complete checker exits successfully.
- Artifact is valid: parse or open it with the intended consumer and inspect material output.
- Requirements are met: check each acceptance criterion, not merely file presence.
- Delegated work is complete: inspect changes and rerun verification independently.

Use the narrowest proof that covers the claim, plus the relevant broader regression check. Never substitute one category of check for another.

## Report

Include exact verification commands, results, and any unverified risk. Avoid words such as “probably,” “should,” or “appears” when reporting a verified outcome.
