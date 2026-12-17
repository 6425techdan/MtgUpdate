# Project state

**Last updated:** 2026-12-16 (America/Chicago) — M4 partial (static fix BUG-001)  
**Current milestone:** **M4** partially complete — one static P0 fix shipped; in-game confirmation + other importer bugs still open  
**Repo:** [github.com/6425techdan/MtgUpdate](https://github.com/6425techdan/MtgUpdate)

## Status summary

M3 round-trip tooling remains green. M4 added [docs/BUG_TRACKER.md](docs/BUG_TRACKER.md) and applied **BUG-001**: typo `WebRequrest` → `WebRequest` in Amuzet Card Importer 4.5 (`e83081`). Inject shows a single-script delta. **Not claimed fixed in-game.** Remaining importer/Kirby/TTS2 issues need Dan repro.

## Blocker status

| Need | Detail |
|------|--------|
| In-game confirm BUG-001 | Art-series (or layout path) import via Card Importer 4.5 |
| Which UI is “deck importer broken” | rikrassen vs Amuzet vs DX — `needs in-game test` |
| Oops JSON | Still missing (optional) |

## Milestone checklist

### M0–M3
- [x] Docs, snapshot, inventory, A→C/D gate, extract/inject round trip

### M4 — Stabilization (partial)
- [x] Bug tracker + ranked hypotheses
- [x] Static review of import/WebRequest paths
- [x] One high-confidence static fix (BUG-001) + inject delta check
- [ ] In-game verification of BUG-001
- [ ] Repro-driven fix for primary “importer broken” report (if different strand)

## Architecture stance

**A** baseline · **C** isolation · **D** per-GUID fixes (BUG-001 is Option D on Amuzet strand)

## File / hash log

| Artifact | Note |
|----------|------|
| Subscription / ref | SHA `B7728FF2…0E89` unchanged |
| Fixed script | `src/objects/00222_…_e83081_…/LuaScript.lua` |
| Workspace inject | `workspace/TS_Save_MtgUpdate_Dev.json` (gitignored) |

## Next action

**Dan (~15 min):** Load injected workspace save; exercise Card Importer 4.5 art-series path; separately try rikrassen + DX and note errors/permissions.  
**Agents:** After repro, continue M4 on the failing strand only.
