# Steam Workshop + Tabletop Simulator development

Practical guide for software engineers new to TTS Workshop mods. Procedures for this project: [`SETUP.md`](SETUP.md) · [`PUBLISHING.md`](PUBLISHING.md) · [`TESTING.md`](TESTING.md).

Evidence labels follow [`../AGENTS.md`](../AGENTS.md).

---

## Mental model

A TTS “mod” / Workshop table is primarily a **serialized game save** (JSON) that includes:

- Global Lua script
- Per-object Lua scripts and object metadata (GUIDs, transforms, states)
- Optional XML UI
- References to images/models (local cache and/or URLs)

There is usually **no separate traditional source tree** published by the author. Lua lives **inside** the JSON (`verified` — [TTS API](https://api.tabletopsimulator.com/)).

Steam Workshop distributes that package. Subscribing downloads it under `Mods\Workshop\`. Editing the subscription file in place is fragile (updates overwrite; no clean rollback). This project keeps:

| Tree | Purpose |
|------|---------|
| `refs/workshop/` | Immutable snapshots of known Workshop IDs |
| `workspace/` | Isolated editable save (Save As / copy) |
| `src/` (later, M3) | Extracted editable scripts if tooling proves a no-change round trip |

---

## Workshop item lifecycle

```mermaid
flowchart LR
  subscribe[Subscribe] --> download[Local Workshop JSON + assets]
  download --> open[Open once in TTS]
  open --> snapshot[Copy to refs/]
  snapshot --> isolate[Save As / workspace copy]
  isolate --> edit[Edit via External Editor or tooling]
  edit --> test[Local / friends test]
  test --> upload[Workshop Upload — only when authorized]
```

1. **Subscribe** — Steam pulls content for your account.
2. **Open once** — forces asset/JSON materialization on disk.
3. **Snapshot** — copy `{workshopId}.json` into version control as a reference (large files; decide LFS later if needed).
4. **Isolate** — Save As a local save; develop only on that copy.
5. **Edit** — External Editor API or future extract/inject tooling.
6. **Publish** — in-game Workshop Upload creates a **new** Workshop identity unless updating an existing ID you own. See [`PUBLISHING.md`](PUBLISHING.md).

Official KB: [Steam Workshop](https://kb.tabletopsimulator.com/custom-content/steam-workshop/).

---

## Local storage (Windows)

Typical layout under Documents (OneDrive may redirect):

```text
My Games\Tabletop Simulator\
  Mods\
    Workshop\     # {id}.json subscriptions
    Images\
    Models\
  Saves\          # TS_Save_*.json local saves
```

Discovery commands: [`SETUP.md`](SETUP.md).

---

## Editing scripts externally

TTS External Editor API (`verified` — [External Editor API](https://api.tabletopsimulator.com/externaleditorapi/)):

| Process | Port |
|---------|------|
| External editor listens | `localhost:39998` |
| TTS listens | `localhost:39999` |

Official Atom plugin is the documented reference client; community VS Code extension `rolandostar.tabletopsimulator-lua` implements the same protocol (`observed`). Cursor can work with the API or with extracted files once M3 tooling exists.

**Workflow sketch:** load isolated save → Get Scripts into editor → edit → Save & Play → confirm behavior → save a new local save periodically.

Do not point the editor at the live subscription JSON as the only copy.

---

## Multiplayer and permissions

- Host runs authoritative scripts; clients sync state.
- TTS 2.0 introduced additional permission prompts for some network/script behaviors (`community report` on Oops lineage). Expect permission dialogs during importer/Scryfall flows.
- Always re-test seating and permissions after script changes ([`TESTING.md`](TESTING.md)).

---

## Assets and caching

- Images/models may live under `Mods\Images` / `Mods\Models` or be fetched from URLs.
- “Ghost cache” / stale asset issues appear in community reports for this lineage — if scripts break after updates, try clearing relevant caches or reloading (`community report`; validate before treating as root cause).

---

## Upstream items used by this project

| Role | Title | ID |
|------|-------|-----|
| Baseline | MTG EDH 4 Players (Wrexz) | `3525366816` |
| Reference | MTG 4 player table - scripted (Oops) | `2296042369` |

The GitHub link on the Oops page is a **player guide** ([TeamDman](https://github.com/TeamDman/Guides/blob/master/MTG/TabletopSimulator.md)), not table source (`verified`).

---

## What this project will not do casually

- Edit subscription files in place
- Publish or change visibility without explicit authorization
- Assume redistribution rights from public Workshop availability
- Introduce extract/inject tooling before a demonstrated no-change round trip
