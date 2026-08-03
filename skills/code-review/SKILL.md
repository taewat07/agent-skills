---
name: code-review
description: Review a completed change set for actionable correctness, security, regression, data-integrity, concurrency, compatibility, and maintainability defects. Use when the user requests code review or after substantial or high-risk implementation. Report only evidence-backed findings caused or exposed by the reviewed changes.
---

# Code review

Review the diff in repository context. Do not modify code unless the user requests fixes.

## Establish scope

1. Read repository instructions and identify the base and head revisions.
2. Inspect working-tree status, complete diff, changed files, related tests, and affected callers.
3. Separate user changes from unrelated pre-existing state.
4. Understand intended behavior from specifications, issues, plans, or surrounding code.

## Review

Trace changed behavior through normal, failure, and boundary paths. Check:

- incorrect logic, state transitions, invariants, and error handling;
- security boundaries, authorization, validation, injection, and secret exposure;
- data loss, corruption, migration safety, and irreversible operations;
- races, resource leaks, idempotency, retries, and partial failure;
- API, schema, platform, and backward compatibility;
- performance regressions on realistic paths;
- missing or misleading tests;
- violations of repository architecture or established patterns.

Run focused read-only checks when they can confirm or reject a suspected defect.

## Finding gate

Report a finding only when all are true:

- the change causes or exposes it;
- a realistic execution path triggers it;
- impact is material;
- evidence points to a precise location;
- the fix direction is clear.

Assign priority:

- `P0`: immediate catastrophic or security-critical impact.
- `P1`: serious correctness, security, or data-loss risk.
- `P2`: meaningful defect under realistic conditions.
- `P3`: low-impact but actionable defect.

Do not report style preferences, speculative concerns, or pre-existing defects as change findings.

## Output

List findings first, ordered by priority. For each provide title, file and tight line range, trigger, impact, evidence, and correction direction. Then state unresolved assumptions and verification gaps.

If no actionable findings exist, say so directly and state what was inspected and which checks ran.
