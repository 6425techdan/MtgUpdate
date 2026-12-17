# Prompt 01 — Plan

Use when scoping a milestone or non-trivial change. Read [../AGENTS.md](../AGENTS.md) and [../PROJECT_STATE.md](../PROJECT_STATE.md) first.

## Checklist

1. State the goal in one sentence and name the milestone (M0–M7 per [../docs/ROADMAP.md](../docs/ROADMAP.md)).
2. List **facts** with claim labels; separate assumptions and unknowns.
3. Name blockers (`needs local files`, Steam/TTS, authorization).
4. Propose the smallest change that meets acceptance criteria — no Lua/build/publish unless the milestone allows it.
5. Write measurable acceptance criteria and a rollback / “stop” condition.
6. Identify what only Dan can do (in-game load, Workshop upload, providing JSON paths).
7. Update `PROJECT_STATE.md` “Next action” if the plan changes the immediate step.

## Output shape

- Goal
- Facts (labeled)
- Plan steps
- Acceptance criteria
- Risks
- Next human action (~15 min when possible)
