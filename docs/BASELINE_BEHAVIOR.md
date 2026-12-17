# Baseline behavior (M1)

Behavioral/target baseline: **Wrexz** Workshop `3525366816` (multi-source composite — [REFERENCES.md](REFERENCES.md), [DECISIONS.md](DECISIONS.md) D007).

Snapshot: [../refs/workshop/MANIFEST.md](../refs/workshop/MANIFEST.md). Isolated save: [../workspace/README.md](../workspace/README.md).

## Capture status

| Item | Status |
|------|--------|
| Immutable `refs/workshop/3525366816.json` | Copied locally; gitignored; hash in MANIFEST |
| Oops `2296042369.json` | Missing |
| Isolated workspace JSON | `workspace/TS_Save_MtgUpdate_Dev.json` + TTS `Saves\TS_Save_MtgUpdate_Dev.json` |
| Subscription file edited? | **No** — source hash unchanged after copy |
| In-game smoke | **Not executed by agent** — `needs in-game test` |

## Load steps (for Dan)

1. Launch Tabletop Simulator (Steam app `286160`; install under `G:\SteamLibrary\…` on this machine).
2. Prefer loading **`TS_Save_MtgUpdate_Dev`** from Saves, or load Wrexz from Workshop then **Save As** to a new name (do not overwrite the subscription JSON).
3. Note the **in-game version string** and paste into [../PROJECT_STATE.md](../PROJECT_STATE.md).
4. Run the smoke checklist below; mark pass/fail with evidence.

## Smoke checklist (to verify in TTS)

| Check | Result | Notes |
|-------|--------|-------|
| Table loads | `needs in-game test` | |
| Four EDH seats usable | `needs in-game test` | |
| Importer UI opens | `needs in-game test` | rikrassen GUI; see defects below |
| One Kirby precon path | `needs in-game test` | |
| Draw / untap (or equiv.) | `needs in-game test` | |
| Original Workshop still loads unchanged | `needs in-game test` | Subscription hash currently matches snapshot |

## Baseline observations from Workshop comments (not verified passes)

These are **hypotheses** from public Workshop comments (`community report`). They are starting defect candidates for M4 — **not** confirmed on Dan’s machine yet.

### Wrexz (`3525366816`)

| Observation | Source |
|-------------|--------|
| Deck importer stopped working | Workshop comment (AgentSporange) |
| Kirby needs update for “new security” | Workshop comment (PnutsNUTS) |
| Scryfall / import integration may slow import servers | Workshop comment (BDMgg) |

### Oops lineage (`2296042369`) — likely still relevant inside composite

| Observation | Source |
|-------------|--------|
| TTS 2.0 permission prompts (GitHub/Scryfall/network) required for importers | Workshop comments |
| “Cascade for X” bugged after TTS 2.0 | Workshop comments |
| Ghost-cache scripts: restart TTS before hosting / reload table | Author description |
| Importer UI missing option text / import failures | Workshop comments |

## Host metadata (agent-observed)

| Fact | Value | Label |
|------|-------|-------|
| Steam buildid | `27433356` | `observed` |
| Unity ProductVersion on EXE | `6000.7.0f1 (ea2b73bb28cf)` | `observed` |
| In-game TTS version label | unknown | `needs in-game test` |

## Next

Complete in-game smoke → update this table with `verified` results → proceed to **M2 inventory** ([ROADMAP.md](ROADMAP.md), [../prompts/04-inventory.md](../prompts/04-inventory.md)).
