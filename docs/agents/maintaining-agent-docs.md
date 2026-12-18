# Maintaining Agent Docs

## Scope

Use this when changing `AGENTS.md` or files under `docs/agents/`.

## Progressive Disclosure Contract

- `AGENTS.md` stays minimal and should only contain global essentials and links.
- Topic-specific guidance must live under `docs/agents/` and be linked from `AGENTS.md`.
- When the user asks to add detailed guidance to `AGENTS.md`, put the detail in `docs/agents/` and
  add or update a link instead.
- When the user corrects wording, naming, scope, eval design, public metadata, or project policy,
  make that correction durable in the relevant `docs/agents/` file.
- Keep instructions that only agents follow, such as what an agent may merge or push, out of
  `CONTRIBUTING.md`. It is written for people. Put those rules in `docs/agents/`.

## What May Stay In AGENTS.md

- One-sentence project description.
- One mandatory startup instruction.
- The durable-correction rule.
- Links to `docs/agents/` pages.

## What Must Move Out Of AGENTS.md

- README wording guidance.
- Example and motivation guidance.
- Skill triggering details.
- Eval and benchmark rules.
- Public metadata and release checks.
- Git/Tessl/GitHub workflow details.

## Contradictions

If a requested change conflicts with existing instructions, stop and ask the user which version to
keep. Don't auto-resolve.

## CLI Deprecation Response

- When a CLI command mentioned in this repo starts warning as deprecated, switch runtime workflows to the
  replacement command path in `scripts/` and keep the deprecated usage only behind a compatibility shim or
  deprecation-triggered fallback.
- Update agent-facing docs (`CONTRIBUTING.md`, `docs/agents/workflow.md`, `docs/agents/pre-submit-gate.md`) at the
  same time so future contributors run the current command.
- If uncertain whether a fallback is needed, preserve current behavior first, and add `--help`-based detection or
  one-time test coverage instead of deleting the previous behavior immediately.

## Remove Vague Rules

When editing these docs, delete or rewrite anything redundant, vague, or too obvious to be
actionable.

## Self-Contained Docs

Files under `docs/agents/` must be self-contained maintainer guidance. Do not require agents to load
GitHub issues, pull requests, transcripts, hosted run pages, or other external history to understand
the rule. Avoid specific issue numbers, PR numbers, hosted run IDs, and links to those records. If
historical evidence matters, summarize the relevant decision, scores, and durable rationale in the
doc itself. External links are acceptable only for stable public references or current data that must
be fetched fresh.

## Minimal Template For New Pages

```md
# <Title>

## Scope

Describe what this page covers and what it doesn't.

## Rules

- Bullet list of clear, actionable rules.

## References

- Links to related docs/agents pages.
```
