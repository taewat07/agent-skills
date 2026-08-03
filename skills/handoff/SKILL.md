---
name: handoff
description: Create a compact, secure handoff document so another agent or session can continue unfinished work without reconstructing the conversation. Use when transferring active work, pausing a long task, changing agents, or preserving state before context is lost.
---

# Handoff

Create a temporary handoff document outside the project workspace unless the user requests another location.

Include only continuation-critical state:

- objective and current status;
- decisions and constraints already established;
- work completed and verification evidence;
- work remaining in dependency order;
- blockers, unresolved questions, and failed approaches;
- exact paths, URLs, commits, branches, commands, and relevant tool state;
- suggested skills for the next agent;
- single next action.

Reference existing specifications, plans, ADRs, issues, commits, diffs, and reports instead of copying their contents. Preserve exact identifiers and absolute local paths when useful.

Before writing:

1. Remove secrets, credentials, tokens, private keys, and unnecessary personal information.
2. Distinguish verified facts from assumptions and pending work.
3. Confirm the handoff does not claim completion without evidence.
4. Tailor emphasis to any next-session focus supplied by the user.

Return the handoff path and a one-sentence description. Do not alter project files or resume implementation under this skill.
