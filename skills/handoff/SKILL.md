---
name: handoff
description: Create a compact, secure, evidence-backed handoff so another agent or session can continue unfinished work without reconstructing the conversation. Use when transferring active work, pausing a long task, changing agents, or preserving state before context is lost.
---

# Handoff

Produce one continuation-ready handoff. Preserve operational truth, not conversation history.

## Procedure

1. Inspect current evidence: objective, repository status, branch, commit, diffs, plans, tests, logs, tool state, blockers, and relevant artifacts.
2. Create the handoff in a temporary directory outside the project unless the user requests a persistent path.
3. Copy `assets/handoff-template.md` and fill every section. Use `None — <reason>` when a section has no applicable content.
4. Separate completed, active, blocked, and unverified work. Attach an artifact, command result, commit, diff, log, or explicit observation to material claims.
5. Order remaining work by dependency. End with one executable next action.
6. Reference existing specifications, plans, ADRs, issues, reports, and source files; do not duplicate them.
7. Resolve the following script paths relative to this `SKILL.md`, run both gates, and repair every finding:

   ```bash
   python3 <skill-directory>/scripts/validate_handoff.py HANDOFF_PATH
   python3 <skill-directory>/scripts/check_secrets.py HANDOFF_PATH
   ```

8. Return the absolute handoff path and one sentence describing its state.

## Fidelity Rules

- Record exact paths, URLs, identifiers, commands, branches, and commits when useful.
- State facts as facts, assumptions as assumptions, and unknowns as unknowns.
- Never claim completion without verification evidence.
- Record failed approaches only when they prevent repeated work.
- Suggest only skills that materially help the next action, with a reason.
- Do not resume implementation or alter project files while performing a handoff.

## Security Rules

- Never include credentials, tokens, private keys, authentication headers, connection strings, or unnecessary personal information.
- Replace sensitive values with a descriptive marker such as `[REDACTED: GitHub token]`.
- Secret scanning is a backstop, not proof of safety. Review the document before returning it.
