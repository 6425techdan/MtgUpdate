# MtgUpdate

Independently maintained **Tabletop Simulator** Workshop table for **four-player MTG EDH**, based primarily on **Wrexz — MTG EDH 4 Players** ([Workshop `3525366816`](https://steamcommunity.com/sharedfiles/filedetails/?id=3525366816)), with **Oops I Baked a Pie** ([Workshop `2296042369`](https://steamcommunity.com/sharedfiles/filedetails/?id=2296042369)) as upstream context.

This repository holds **documentation, agent rules, and (later) extracted scripts / snapshots**. It is not a drop-in replacement for the Steam Workshop download yet.

## Current status

See [PROJECT_STATE.md](PROJECT_STATE.md).

**M4 (partial):** Amuzet static fixes BUG-001 + BUG-002; Workshop staging helpers under [workshop/](workshop/). In-game confirmation still open — [docs/BUG_TRACKER.md](docs/BUG_TRACKER.md). Large JSON remains **gitignored**.

## Quickstart (humans)

1. Read [AGENTS.md](AGENTS.md) if you use AI assistants on this repo.
2. Subscribe to the Wrexz Workshop item and load it once in TTS.
3. Confirm `Mods\Workshop\3525366816.json` exists (Documents or OneDrive Documents). See [docs/WORKSHOP.md](docs/WORKSHOP.md) / [docs/STEAM_PATHS.md](docs/STEAM_PATHS.md).
4. Do **not** edit the subscription file in place. Develop via `src/` → inject → [workshop/Stage-DevSave.ps1](workshop/Stage-DevSave.ps1) → load `TS_Save_MtgUpdate_Dev` from Saved Games.

## Docs map

| Doc | Purpose |
|-----|---------|
| [AGENTS.md](AGENTS.md) | Durable AI / contributor constraints |
| [PROJECT_STATE.md](PROJECT_STATE.md) | Living milestone, blockers, hashes |
| [docs/ROADMAP.md](docs/ROADMAP.md) | M0–M7 checklist |
| [docs/WORKSHOP.md](docs/WORKSHOP.md) | Subscribe, local paths, safe edit practices |
| [docs/PUBLISHING.md](docs/PUBLISHING.md) | Independent Workshop publish (later) |
| [docs/REFERENCES.md](docs/REFERENCES.md) | Upstream links and related projects |
| [docs/DECISIONS.md](docs/DECISIONS.md) | Architecture and process decisions |
| [docs/TESTING.md](docs/TESTING.md) | How we verify (local TTS, claim labels) |
| [docs/ANALYSIS.md](docs/ANALYSIS.md) | M2 inventory of Wrexz JSON |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Layers + A→C/D gate |
| [docs/DECK_IMPORT_PATH.md](docs/DECK_IMPORT_PATH.md) | Import execution traces |
| [docs/IMPORTER_CALL_GRAPHS.md](docs/IMPORTER_CALL_GRAPHS.md) | Importer call graphs |
| [docs/STEAM_PATHS.md](docs/STEAM_PATHS.md) | Verified Steam / TTS Windows paths |
| [docs/DEVELOPMENT_WORKFLOW.md](docs/DEVELOPMENT_WORKFLOW.md) | Extract / edit / inject |
| [docs/BUG_TRACKER.md](docs/BUG_TRACKER.md) | Ranked defects / M4 status |
| [docs/M4_HANDOFF.md](docs/M4_HANDOFF.md) | M4 procedure |
| [workshop/](workshop/) | Stage Dev save / path helpers (no publish) |
| [prompts/](prompts/) | Reusable agent task prompts |

## What this repo is not (yet)

- No Steam Workshop publish from this tree (Dan + in-game Upload only)
- The [TeamDman MTG TTS guide](https://github.com/TeamDman/Guides/blob/master/MTG/TabletopSimulator.md) linked from the original Workshop page is a **player guide**, not table source

## Credits

Upstream table authors and credited contributors (Oops I Baked a Pie, Wrexz, and those named on the Workshop pages) remain the source of the playable baseline. Redistribution / credit policy will be finalized before any independent Workshop release ([docs/PUBLISHING.md](docs/PUBLISHING.md)).
