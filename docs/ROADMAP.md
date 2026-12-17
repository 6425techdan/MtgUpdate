# Roadmap — Project Magic

Checkbox roadmap for milestones M0–M7. Update status when work completes. Details: [`../PROJECT_STATE.md`](../PROJECT_STATE.md) · [`../AGENTS.md`](../AGENTS.md) · [`m0-discovery-assessment.md`](m0-discovery-assessment.md)

**Provisional architecture:** Option A (Wrexz baseline) for M0–M1; architecture gate at end of M2 (prefer A→C with D replacements).

---

## M0 — Discovery and project initialization

**Goal:** Coherent plan + sufficient documentation to begin local investigation.

**Dependencies:** None for docs; local JSON not required to finish docs.

| Task | Status |
|------|--------|
| Inspect existing repository | [x] |
| Research both Workshop projects + TTS KB/API | [x] |
| Identify source material availability | [x] |
| Recommend development architecture (provisional) | [x] |
| Authorize documentation implementation | [x] |
| Create `AGENTS.md`, `PROJECT_STATE.md`, essential `docs/*`, `prompts/*` | [x] working tree |
| Record missing local inputs in `PROJECT_STATE.md` | [x] |
| Commit / push M0 docs | [x] authorized 2026-12-16 |

**Deliverables:** README, AGENTS, PROJECT_STATE, SETUP/WORKSHOP/PUBLISHING/TESTING/ROADMAP/DECISIONS/REFERENCES, prompts 01–07, NOTICE, `.gitignore`, refs notes, discovery assessment.

**Acceptance:** Repository contains a coherent plan and docs to begin local investigation. *(Met in working tree; remote update pending commit auth.)*

**Risks:** Docs drift if Workshop JSON later contradicts assumptions — reconcile during M1–M2.

---

## M1 — Functional baseline

**Goal:** Modified implementation independently loadable without modifying the subscription.

**Dependencies:** Local `3525366816.json` path (Dan).

| Task | Status |
|------|--------|
| Locate local Workshop JSON for `3525366816` (optional `2296042369`) | [x] Wrexz found; Oops not subscribed |
| Copy immutable snapshots into `refs/workshop/` + record hashes/TTS version | [x] Wrexz JSON+PNG (LFS); Oops still absent |
| Create isolated `workspace` save (Save As / copy) | [ ] **Dan next** |
| Load isolated save; smoke-test seats, importer, one precon, draw/untap | [ ] |
| Document baseline behavior + visible errors (`BASELINE_BEHAVIOR.md`) | [ ] |
| Confirm original subscription still loads unchanged | [ ] |

**Acceptance:** Isolated save loads and is testable; subscription untouched.

**Risks:** OneDrive path confusion; incomplete asset download; large JSON awkward in git (evaluate LFS if needed).

---

## M2 — Reverse engineering and comparison

**Dependencies:** M1 snapshots.

| Task | Status |
|------|--------|
| Inventory Global + object scripts/GUIDs from Wrexz JSON | [ ] |
| Map Encoder / importer / Kirby dependencies | [ ] |
| Diff vs Oops snapshot (size, objects, script hashes, features) | [ ] |
| Document architecture + regression risks | [ ] |
| **Architecture gate:** confirm A→C/D or switch to B | [ ] |

**Acceptance:** Major components, differences, dependencies, and execution paths documented to the extent evidence supports.

**Risks:** Noisy JSON diffs; mistaking runtime state for authorial change.

---

## M3 — Repeatable development workflow

**Dependencies:** M2 inventory; architecture direction.

| Task | Status |
|------|--------|
| Choose edit path: External Editor and/or extract-inject tooling | [ ] |
| Organize editable source; prove **no-change round trip** | [ ] |
| Document recovery (restore from `refs/`) | [ ] |

**Acceptance:** Maintain via repeatable workflow without unintended functional changes.

**Risks:** Tooling that drops unknown JSON fields; GUID churn.

---

## M4 — Stabilization

| Task | Status |
|------|--------|
| Prioritize reproducible defects (importer, Kirby security, Cascade, TTS 2.0 perms) | [ ] |
| Fix highest-impact issue with evidence; add regression notes | [ ] |

**Acceptance:** First verified defect resolved with evidence; no identified adjacent regression.

---

## M5 — Enhancements

| Task | Status |
|------|--------|
| Prioritized UX / reliability / perf changes with acceptance + rollback each | [ ] |

**Acceptance:** Each enhancement has criteria, validation, docs, rollback.

---

## M6 — Independent release

| Task | Status |
|------|--------|
| Redistribution/credit review | [ ] |
| Regression + multiplayer test | [ ] |
| Workshop publish prep (hidden first) — **explicit auth required** | [ ] |

**Acceptance:** Technically and operationally ready for authorized independent release.

---

## M7 — Ongoing maintenance

| Task | Status |
|------|--------|
| Issue tracking; watch Oops / Scryfall / TTS changes; iterate releases | [ ] |

---

## Milestone flow

```mermaid
flowchart LR
  m0[M0 docs] --> m1[M1 baseline]
  m1 --> m2[M2 inventory + arch gate]
  m2 --> m3[M3 round-trip]
  m3 --> m4[M4 first fix]
  m4 --> m5[M5 enhancements]
  m5 --> m6[M6 release prep]
  m6 --> m7[M7 maintain]
```
