# Project state

**Last updated:** 2026-12-16 (America/Chicago) — Card importer bootstrap + scout follow-ups  
**Current milestone:** **M4** continued — static fixes BUG-001/002/004/012; Workshop packaging helpers landed; in-game confirmation still open  
**Repo:** [github.com/6425techdan/MtgUpdate](https://github.com/6425techdan/MtgUpdate)  
**Branch tip (this work):** `cursor/card-importer-bootstrap-e361`

## Status summary

Workshop packaging under `workshop/` (repo → inject → Saves → optional Upload). Static importer fixes: Amuzet **BUG-001/002**, DX **BUG-004** (collection error print), Deck Lister **BUG-012** (empty-tabs deadlock). Static tests: `tools/test_static_importers.py`. Dev save staged to TTS `Saves\TS_Save_MtgUpdate_Dev.json`. **Not claimed fixed in-game.**

## Blocker status

| Need | Detail |
|------|--------|
| In-game confirm BUG-001 / BUG-002 | Card Importer 4.5 art-series + any Scryfall path that used http |
| Which UI is “deck importer broken” | rikrassen vs Amuzet vs DX — `needs in-game test` |
| Oops JSON | Still missing (optional) |

## Milestone checklist

### M0–M3
- [x] Docs, snapshot, inventory, A→C/D gate, extract/inject round trip

### M4 — Stabilization (partial)
- [x] Bug tracker + ranked hypotheses
- [x] Static review of import/WebRequest paths
- [x] BUG-001 + BUG-002 static fixes on Amuzet + inject/Saves stage
- [x] BUG-004 (DX collection error message) + BUG-012 (Deck Lister empty tabs)
- [x] Workshop path map + staging helpers (no Steam publish)
- [ ] In-game verification of BUG-001 / BUG-002 / BUG-004 / BUG-012
- [ ] Repro-driven fix for primary “importer broken” report (if different strand)

## Architecture stance

**A** baseline · **C** isolation · **D** per-GUID fixes (Amuzet strand)

## File / hash log

| Artifact | Note |
|----------|------|
| Subscription / ref | SHA `B7728FF2…0E89` unchanged (do not edit) |
| Fixed script | `src/objects/00222_…_e83081_…/LuaScript.lua` |
| Workspace inject | `workspace/TS_Save_MtgUpdate_Dev.json` (gitignored) |
| Saves Dev copy | `Documents\…\Saves\TS_Save_MtgUpdate_Dev.json` |
| Path map | [docs/STEAM_PATHS.md](docs/STEAM_PATHS.md) |
| Call graphs | [docs/IMPORTER_CALL_GRAPHS.md](docs/IMPORTER_CALL_GRAPHS.md) |

## Next action

**Dan (~15 min):** Load `TS_Save_MtgUpdate_Dev` from Saved Games; exercise Card Importer 4.5 (art-series + normal named); try rikrassen + DX; note errors/permissions.  
**Agents:** After repro, continue M4 on the failing strand only — do not publish.
