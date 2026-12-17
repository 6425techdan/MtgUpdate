# Prompt 06 — Resume

Use at session start or after a handoff. Read [../AGENTS.md](../AGENTS.md) then this checklist. Prefer updating [../PROJECT_STATE.md](../PROJECT_STATE.md) over inventing a new status doc.

## Checklist

1. Read `PROJECT_STATE.md`: current milestone, blocker, next action, hash log.
2. Skim [../docs/ROADMAP.md](../docs/ROADMAP.md) for the active milestone only.
3. Confirm git working tree intent (docs-only vs later Lua); do not push unless Dan asked.
4. Re-check the critical blocker: is `3525366816.json` path known? If not, the next human action remains locate that file ([../docs/WORKSHOP.md](../docs/WORKSHOP.md)).
5. List what changed since last update (commits, new facts from Dan).
6. State the **single** recommended next action (~15 minutes when blocked on Dan).
7. If new durable facts arrived, patch `PROJECT_STATE.md` and re-stage/commit per current git policy.

## Output shape

- Milestone + blocker (one line each)
- Done since last resume
- Still blocked / unknown
- Next action (owner: Dan or agent)
- Whether `PROJECT_STATE.md` was updated
