# Prompt — Functional baseline (M1)

Use to establish an isolated, independently loadable development copy of the Wrexz table. Read [`../AGENTS.md`](../AGENTS.md), [`../PROJECT_STATE.md`](../PROJECT_STATE.md), [`../docs/SETUP.md`](../docs/SETUP.md), [`../docs/TESTING.md`](../docs/TESTING.md).

---

## Objective

Meet M1 acceptance: modified implementation can be loaded and tested without modifying the original subscription.

## Checklist

1. Confirm local path to `3525366816.json` (OneDrive-aware). Optional: `2296042369.json`.
2. Copy immutable snapshots into `refs/workshop/`; record size, SHA-256, TTS version in [`../refs/NOTES.md`](../refs/NOTES.md) and [`../docs/REFERENCES.md`](../docs/REFERENCES.md).
3. Create isolated save via TTS Save As or copy into `workspace/` — **never** edit the subscription file in place.
4. Load isolated save; run smoke suite SMK-01–SMK-06 in [`../docs/TESTING.md`](../docs/TESTING.md).
5. Create/update `docs/BASELINE_BEHAVIOR.md` with observed behavior and defects (baseline observations, not premature fixes).
6. Confirm subscribed Workshop item still loads unchanged.
7. Do not intentionally change gameplay behavior in this phase.
8. Update [`../PROJECT_STATE.md`](../PROJECT_STATE.md) and M1 checkboxes in [`../docs/ROADMAP.md`](../docs/ROADMAP.md).

## Done when

Isolated save smoke-tested; refs hashed; subscription intact; baseline doc started; next task named.
