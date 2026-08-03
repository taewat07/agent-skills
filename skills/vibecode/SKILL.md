---
name: vibecode
description: Route software and problem-solving requests into the smallest correct workflow in this bundle. Use when a request may need brainstorming, Spec Kit artifacts, implementation, debugging, root-cause analysis, review, verification, humanization, or handoff. Remain a router; never duplicate another skill's procedure.
---

# VibeCode router

Select one entry workflow from evidence already available. Do not add ceremony to simple work.

## Route

- General information or explanation: answer directly.
- Uncommitted or unclear idea: use `brainstorming`; stop unless delivery is requested.
- Persistent non-code problem or gap: use `root-cause-analysis`.
- Bug, failing test, build failure, or unexpected technical behavior: use `systematic-debugging`.
- Small, clear code change: use native task tracking and implement directly.
- Substantial feature: use `speckit-artifacts`, then the official project-local `speckit-implement` after artifact validation.
- Existing user plan: verify it against repository evidence, then execute with native task tracking.
- Plan with material ambiguity, domain-language conflict, or irreversible decisions: use `grill-with-docs` before implementation.
- Transfer of unfinished context: use `handoff`.
- User-facing prose that is technically settled: use `humanizer`.

## Implementation gates

- Use `tdd` for testable behavior and regression fixes.
- Use `code-review` for substantial, risky, or review-requested changes.
- Use `verification-before-completion` before every implementation completion claim.

## Boundaries

- Invoke the fewest skills that fully cover the request.
- Never run `brainstorming` and `speckit-artifacts` as competing planning authorities.
- Never route a technical failure to general RCA.
- Never route a non-code causal investigation to systematic debugging.
- Keep `humanizer` and `handoff` conditional; they are not mandatory delivery stages.
- Once routed, defer to the selected skill until it finishes or hands off explicitly.
