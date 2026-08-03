---
name: grill-with-docs
description: Stress-test a plan against repository code, domain language, and documented decisions. Use when a substantial plan has material ambiguity, conflicting terminology, hidden assumptions, risky edge cases, or hard-to-reverse decisions. Do not use for simple changes or ordinary document questions.
---

# Grill with docs

Interrogate the plan until its material decisions are precise and consistent with repository evidence.

1. Read the plan and locate relevant code, tests, `CONTEXT.md`, `CONTEXT-MAP.md`, and ADRs.
2. Answer every discoverable question from repository evidence before asking the user.
3. Identify ambiguous terms, unsupported assumptions, contradictions, missing edge cases, and irreversible decisions.
4. Walk dependencies between decisions in causal order.
5. Ask one unresolved question at a time and include the recommended answer with evidence.
6. Test resolved decisions against concrete success, failure, boundary, migration, and rollback scenarios.
7. Update the plan or governing artifact as each decision settles; do not batch unresolved conclusions.

## Documentation discipline

- Use `CONTEXT.md` only for canonical domain terminology, never implementation detail.
- Respect `CONTEXT-MAP.md` boundaries when multiple domains exist.
- Record an ADR only when a decision is hard to reverse, surprising without context, and represents a real architectural tradeoff.
- Never create documentation merely to complete a template.

Finish when no material ambiguity, contradiction, or unsupported assumption remains. Report repaired artifacts and unresolved decisions; do not implement production code.
