# MtgUpdate

Independently maintained **Tabletop Simulator** Workshop table for **four-player MTG EDH**, based primarily on **Wrexz — MTG EDH 4 Players** ([Workshop `3525366816`](https://steamcommunity.com/sharedfiles/filedetails/?id=3525366816)), with **Oops I Baked a Pie** ([Workshop `2296042369`](https://steamcommunity.com/sharedfiles/filedetails/?id=2296042369)) as upstream context.

This repository holds **documentation, agent rules, and (later) extracted scripts / snapshots**. It is not a drop-in replacement for the Steam Workshop download yet.

## Current status

See [PROJECT_STATE.md](PROJECT_STATE.md).

**M1:** Immutable Wrexz snapshot is on disk under `refs/workshop/` (large JSON **gitignored**; see [refs/workshop/MANIFEST.md](refs/workshop/MANIFEST.md)). Isolated workspace instructions: [workspace/README.md](workspace/README.md). In-game smoke still needs a local TTS pass ([docs/BASELINE_BEHAVIOR.md](docs/BASELINE_BEHAVIOR.md)).

**Provisional architecture:** Option A (Wrexz = behavioral/target baseline; multi-source composite) through M1; M2+ reverse-engineers strands toward C/D. Details: [docs/DECISIONS.md](docs/DECISIONS.md), [docs/ROADMAP.md](docs/ROADMAP.md), [docs/M2_HANDOFF.md](docs/M2_HANDOFF.md).

## Quickstart (humans)

1. Read [AGENTS.md](AGENTS.md) if you use AI assistants on this repo.
2. Subscribe to the Wrexz Workshop item and load it once in TTS.
3. Confirm `Mods\Workshop\3525366816.json` exists (Documents or OneDrive Documents). See [docs/WORKSHOP.md](docs/WORKSHOP.md).
4. Do **not** edit the subscription file in place. M1 will copy it to `refs/workshop/` and use an isolated workspace save.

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
| [prompts/](prompts/) | Reusable agent task prompts |

## What this repo is not (yet)

- No gameplay Lua checked in
- No extract/inject build system
- No Steam Workshop publish from this tree
- The [TeamDman MTG TTS guide](https://github.com/TeamDman/Guides/blob/master/MTG/TabletopSimulator.md) linked from the original Workshop page is a **player guide**, not table source

## Credits

Upstream table authors and credited contributors (Oops I Baked a Pie, Wrexz, and those named on the Workshop pages) remain the source of the playable baseline. Redistribution / credit policy will be finalized before any independent Workshop release ([docs/PUBLISHING.md](docs/PUBLISHING.md)).
