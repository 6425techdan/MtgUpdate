# Testing

Procedures for baseline validation, regression, and multiplayer checks. Adapt cases to features actually discovered in local JSON — do not invent behavior.

Rules from [`../AGENTS.md`](../AGENTS.md): never mark a test passed unless performed; label evidence; no intentional gameplay changes before M1 baseline.

Related: [`SETUP.md`](SETUP.md) · [`ROADMAP.md`](ROADMAP.md)

---

## Environments

| Environment | Use |
|-------------|-----|
| Subscribed Workshop `3525366816` | Read-only reference; confirm still loads after workspace work |
| Isolated `workspace/` / Save As | Primary test target |
| Cloud agent VM | Docs/tooling only — **cannot** run TTS |

Record for each session: TTS version, Windows path of save, git commit (if any), host/client roles.

---

## Test result vocabulary

| Status | Meaning |
|--------|---------|
| pass | Executed; met expected outcome |
| fail | Executed; did not meet expected outcome |
| blocked | Could not run (missing files, permissions, crash) |
| untested | Not yet run |
| baseline observation | Defect present on unmodified baseline — document, don’t “fix” yet |

---

## M1 smoke suite (minimum)

Run on the **isolated** save after first load.

| ID | Area | Steps | Expected |
|----|------|-------|----------|
| SMK-01 | Load | Open isolated save | Table loads; no hard lock; note script errors |
| SMK-02 | Seats | Seat 4 colors / zones | Seats usable |
| SMK-03 | Importer | Open deck importer UI | UI opens; record errors (`needs in-game test`) |
| SMK-04 | Kirby | Load one precon from Kirby (if present) | Deck appears or error noted |
| SMK-05 | Draw/untap | Draw and untap from a seat | Cards move / state updates |
| SMK-06 | Subscription intact | Load subscribed `3525366816` separately | Still loads; unchanged vs prior observation |

Document results in `docs/BASELINE_BEHAVIOR.md` when created (M1).

---

## Regression framework (expand during M2+)

For each test record: ID, preconditions, steps, expected, actual, status, environment, logs, regression notes.

### Initialization

- Table loading; script init; missing assets; runtime errors; duplicate handlers; UI init

### Player interaction

- Seating; colors; zones; permissions; spectator behavior

### Deck and card management

- Import; precon retrieval; spawn/search; tokens/counters; cleanup

### Gameplay

- Turn helpers; context menus; automated actions; multiplayer sync

### Persistence

- Save / reload; script state; object references

### Reliability

- Invalid input; external API failure; timeouts; disconnect/reconnect; host migration

---

## Multiplayer

1. Host loads isolated save; client joins.
2. Repeat SMK-02–SMK-05 from host and one client seat.
3. Note permission dialogs (TTS 2.0) — `community report` that these appear on this lineage.
4. Host save → client reload path if relevant.

Do not treat single-player pass as multiplayer pass.

---

## Automated vs in-game

| Kind | Examples | Authority |
|------|----------|-----------|
| Automated | JSON parse, SHA-256, script extract diff, lint | Useful; not gameplay proof |
| In-game | Smoke / regression above | Required for behavioral claims |

---

## Defect logging

Keep reported vs verified defects separate. For each item: ID, severity, repro, expected vs actual, evidence, hypothesis, status. Prefer a future `docs/BUG_TRACKER.md` once volume warrants; until then use [`../PROJECT_STATE.md`](../PROJECT_STATE.md) + session notes.
