---
name: speckit-artifacts
description: Orchestrate official project-local Spec Kit skills to create or update a traceable spec.md, plan.md, and tasks.md artifact chain. Use for substantial feature planning when the user requests specification artifacts or explicitly invokes this skill. Requires an initialized Spec Kit project with Codex skills under .agents/skills.
---

# Spec Kit artifacts

Delegate artifact creation to the official project-local Spec Kit skills. Do not reproduce or override their instructions.

## Prerequisites

Locate the project root containing `.specify/` and require:

- `.agents/skills/speckit-specify/SKILL.md`
- `.agents/skills/speckit-clarify/SKILL.md`
- `.agents/skills/speckit-plan/SKILL.md`
- `.agents/skills/speckit-tasks/SKILL.md`
- `.agents/skills/speckit-analyze/SKILL.md`
- `.agents/skills/speckit-implement/SKILL.md`

If `specify` is unavailable, stop and report:

```bash
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git
```

If `.specify/` is absent, stop before writing artifacts and report:

```bash
specify init --here --integration codex
```

If a required skill is absent, inspect `specify integration status`. Report `specify integration install codex` when Codex is not installed; report `specify integration upgrade codex` when its installed files are missing or stale.

Never add `--force` routinely; reserve it for explicit recovery after protecting local customizations.

## Workflow

Read each project-local skill completely immediately before its phase, then run:

1. `speckit-specify`: create or update `spec.md` from user intent.
2. `speckit-clarify`: resolve material ambiguity without inventing product decisions.
3. `speckit-plan`: produce the technical plan and required companion artifacts.
4. `speckit-tasks`: create dependency-ordered, traceable, independently executable tasks.
5. `speckit-analyze`: check consistency across all artifacts.
6. Repair every CRITICAL or HIGH finding through the skill responsible for that artifact, then rerun analysis until none remain or user intent is required.

## Authority

- `spec.md` owns what and why.
- `plan.md` owns technical design.
- `tasks.md` owns implementation order and scope.
- Propagate upstream changes through downstream artifacts.
- Do not implement production code in this workflow.
- Do not use another planning skill concurrently.

Report artifact paths, active feature identifier, analysis findings by severity, and unresolved user decisions. Hand implementation to `speckit-implement`.
