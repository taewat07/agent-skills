# VibeCode Agent Skills

A minimal global bundle for AI-assisted software delivery. Each skill owns one responsibility; `vibecode` routes work into the smallest correct workflow.

## Install

```bash
npx skills add taewat07/agent-skills --skill '*' --agent codex --global --yes
```

Run once per machine, then restart Codex so it refreshes skill discovery.

## Bundle

| Skill | Responsibility |
|---|---|
| `vibecode` | Route requests without duplicating workflow logic. |
| `brainstorming` | Turn an unclear idea into one recommended direction. |
| `speckit-artifacts` | Orchestrate project-local Spec Kit artifacts. |
| `grill-with-docs` | Stress-test plans against repository evidence and domain language. |
| `root-cause-analysis` | Investigate persistent non-code problems through causal differentials. |
| `systematic-debugging` | Trace technical failures to their root cause before fixing. |
| `tdd` | Implement testable behavior through red, green, and refactor. |
| `code-review` | Find evidence-backed defects in completed changes. |
| `verification-before-completion` | Require fresh proof before success claims. |
| `humanizer` | Make settled user-facing prose sound natural. |
| `handoff` | Transfer unfinished work without losing critical context. |

## Routing

```text
General question
└─ direct answer

Unclear idea
└─ brainstorming

Persistent non-code problem
└─ root-cause-analysis

Technical failure
└─ systematic-debugging → tdd → verification-before-completion

Small clear change
└─ native task tracking → tdd when testable → verification-before-completion

Substantial feature
└─ speckit-artifacts
   → grill-with-docs when material ambiguity or risk remains
   → project-local speckit-implement
   → tdd
   → code-review
   → verification-before-completion
```

`humanizer` applies only to settled user-facing prose. `handoff` applies only when active work moves to another agent or session.

## Spec Kit

Install the official [GitHub Spec Kit](https://github.com/github/spec-kit) CLI once per machine:

```bash
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git
```

Initialize Spec Kit once in each project that uses the specification workflow:

```bash
specify init --here --integration codex
```

Spec Kit generates its official skills under `.agents/skills/`. They remain project-local and authoritative; this global bundle only orchestrates them. Never add `--force` routinely because it can overwrite customized Spec Kit infrastructure.

## Design rules

- One routing authority: `vibecode`.
- One specification authority: Spec Kit artifacts.
- One execution authority: Spec Kit implementation or native task tracking.
- Root cause before correction.
- Evidence before completion claims.

## License

MIT. See [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
