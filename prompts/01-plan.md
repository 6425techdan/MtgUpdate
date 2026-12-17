# Prompt — Plan / discovery

Use for research, architectural analysis, and planning. Read [`../AGENTS.md`](../AGENTS.md) and [`../PROJECT_STATE.md`](../PROJECT_STATE.md) first.

---

## Objective

Produce or update a technically sound plan for the current milestone without unauthorized implementation.

## Checklist

1. Inspect git status and reconcile docs with the repository.
2. Identify the active milestone in [`../docs/ROADMAP.md`](../docs/ROADMAP.md).
3. Research only what the task requires; prefer official TTS/Steam sources ([`../docs/REFERENCES.md`](../docs/REFERENCES.md)).
4. Label every claim (`verified`, `observed`, `community report`, `inference`, `assumption`, `unknown`, `needs local files`, `needs in-game test`).
5. Never invent APIs, code, hashes, or test results.
6. Evaluate architecture Options A–D only when the question is architectural; respect ADR-001 provisional A until the M2 gate ([`../docs/DECISIONS.md`](../docs/DECISIONS.md)).
7. Separate autonomous work from manual Dan/TTS steps.
8. Name blockers and the single next ~15-minute action.
9. Do not commit, push, publish, or modify Workshop subscription files unless explicitly authorized.
10. Update `PROJECT_STATE.md` / roadmap only when this session produced durable status changes (and only if file edits are in scope).

## Deliverable shape

Executive verdict → findings table → recommendation → risks → next action.
