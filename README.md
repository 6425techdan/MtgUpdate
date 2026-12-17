# MtgUpdate

**Project Magic** — independently maintained four-player Magic: The Gathering Commander/EDH table for [Tabletop Simulator](https://www.tabletopsimulator.com/), derived from existing Steam Workshop tables.

| | |
|--|--|
| Repository | [github.com/6425techdan/MtgUpdate](https://github.com/6425techdan/MtgUpdate) |
| Behavioral baseline | [Wrexz — MTG EDH 4 Players](https://steamcommunity.com/sharedfiles/filedetails/?id=3525366816) (`3525366816`) |
| Upstream reference | [Oops I Baked a Pie — MTG 4 player table - scripted](https://steamcommunity.com/sharedfiles/filedetails/?id=2296042369) (`2296042369`) |
| Current milestone | **M0** — discovery + documentation (local Workshop JSON not yet captured) |

---

## Purpose

**Primary goal:** 1:1 clone/recreate the Wrexz table as an independently owned Workshop item, then fix bugs and add features. (Workshop “forks” are common; this is subscription JSON → isolated save → own Workshop ID, not a traditional git fork.)

Version-control, understand, debug, and improve from that baseline. Wrexz is the preferred behavioral baseline; Oops is for architecture context and diffs. Publish only with explicit authorization.

---

## Current status

- Repository documentation, AI instructions, and reusable prompts are in place for M0.
- No Workshop JSON snapshots or extracted Lua are in the repo yet (`needs local files`).
- Provisional architecture: develop from Wrexz (Option A) through M1; re-evaluate at M2 toward modular isolation (C) and targeted replacements (D). See [`docs/DECISIONS.md`](docs/DECISIONS.md).
- Living status: [`PROJECT_STATE.md`](PROJECT_STATE.md).

---

## Prerequisites

- Windows PC with Steam + Tabletop Simulator
- Git + GitHub access to this repo
- Cursor (or compatible editor); PowerShell preferred for local commands
- Ability to subscribe to Workshop items `3525366816` and (optionally) `2296042369`

---

## Quick start

1. Read [`AGENTS.md`](AGENTS.md) and [`PROJECT_STATE.md`](PROJECT_STATE.md).
2. Follow [`docs/SETUP.md`](docs/SETUP.md) to subscribe to Wrexz and locate `3525366816.json`.
3. Reply with the full JSON path and size (unblocks M1).
4. After snapshots exist: copy immutable refs, create an isolated Save As workspace, smoke-test in TTS — see [`docs/ROADMAP.md`](docs/ROADMAP.md) M1.

Do **not** edit subscribed Workshop files in place.

---

## Documentation index

| Document | Description |
|----------|-------------|
| [`AGENTS.md`](AGENTS.md) | Persistent AI / developer working agreement |
| [`PROJECT_STATE.md`](PROJECT_STATE.md) | Current milestone, blockers, next task |
| [`NOTICE`](NOTICE) | Attribution and redistribution notes |
| [`docs/SETUP.md`](docs/SETUP.md) | Windows paths, subscribe, copy JSON |
| [`docs/WORKSHOP.md`](docs/WORKSHOP.md) | Workshop + TTS development overview |
| [`docs/PUBLISHING.md`](docs/PUBLISHING.md) | Independent publish / update / rollback |
| [`docs/TESTING.md`](docs/TESTING.md) | Baseline and regression testing procedures |
| [`docs/ROADMAP.md`](docs/ROADMAP.md) | M0–M7 checkbox roadmap |
| [`docs/DECISIONS.md`](docs/DECISIONS.md) | Architectural decision log |
| [`docs/REFERENCES.md`](docs/REFERENCES.md) | Sources, evidence, capture metadata |
| [`docs/m0-discovery-assessment.md`](docs/m0-discovery-assessment.md) | Full M0 discovery assessment |
| [`refs/NOTES.md`](refs/NOTES.md) | Provenance notes for reference snapshots |
| [`prompts/`](prompts/) | Reusable AI session prompts |

Deferred until evidence exists: architecture deep-dive, baseline behavior log, Oops↔Wrexz diff, build tooling docs.

---

## Repository layout

```text
MtgUpdate/
  AGENTS.md PROJECT_STATE.md README.md NOTICE
  docs/  prompts/  refs/workshop/   # snapshots added in M1
  workspace/                         # isolated editable save — M1
  src/ tools/                        # deferred to M3
```

---

## Known limitations

- Source of truth is local TTS Workshop/save JSON; cloud agents cannot run TTS or download Workshop binaries.
- Original lineage has no clear OSS license; redistribution requires care before any public publish.
- Community-reported importer / Kirby / TTS 2.0 permission issues are not yet reproduced in this project.

---

## Attribution

This project builds on work by **Oops I Baked a Pie**, **Wrexz**, and credited contributors named on those Workshop pages (Encoder, importers, assets, etc.). See [`NOTICE`](NOTICE) and [`docs/REFERENCES.md`](docs/REFERENCES.md). Public availability does not equal permission to redistribute.
