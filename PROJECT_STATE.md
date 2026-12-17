# Project state

**Last updated:** 2026-12-16 (America/Chicago) — M2 reverse engineering  
**Current milestone:** **M2** complete (static) → **M3** workflow next; in-game smoke still open for Dan  
**Repo:** [github.com/6425techdan/MtgUpdate](https://github.com/6425techdan/MtgUpdate)

## Status summary

M2 inventoried local gitignored Wrexz JSON: Global/object scripts, URLs, Kirby bag, plural importers. Docs: [docs/ANALYSIS.md](docs/ANALYSIS.md), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), [docs/DECK_IMPORT_PATH.md](docs/DECK_IMPORT_PATH.md). Architecture gate: **A baseline → C isolation + D hotfixes** ([docs/DECISIONS.md](docs/DECISIONS.md) D004/D008). Oops compare **blocked** (no `2296042369.json`). No subscription file edits; no in-game tests claimed.

**Lineage note:** Multi-source composite (D007). Kirby in-file nickname is **Commander Kriby** (`8b870b`).

## Blocker status

| Need | Detail |
|------|--------|
| Wrexz JSON | Present under `refs/workshop/` (gitignored) |
| Oops JSON | Missing — blocks formal Oops↔Wrexz diff |
| In-game smoke | Still `needs in-game test` |
| M3 tooling | Not started — see [docs/M3_HANDOFF.md](docs/M3_HANDOFF.md) |

## Milestone checklist (living)

### M0 — Docs foundation
- [x] Complete (on `origin/main`)

### M1 — Functional baseline
- [x] Snapshot + MANIFEST + workspace copies
- [x] `docs/BASELINE_BEHAVIOR.md` drafted
- [ ] In-game smoke (`needs in-game test`)
- [ ] Optional Oops capture

### M2 — Reverse engineering
- [x] Inventory Global + object scripts / GUIDs / URLs
- [x] Map strands (Kirby, rikrassen, Amuzet, DX, Encoder, Tyrant, morph, …)
- [x] Document architecture + import paths
- [x] Architecture gate writeup (A→C with D; B deferred)
- [x] Oops diff blocked & documented
- [x] M3 handoff written

### Later
M3 round-trip workflow · M4 first verified fix · …

## Architecture stance

**Runtime baseline:** Option **A** (Wrexz).  
**Evolution:** Option **C** (layer isolation) + Option **D** (per-GUID hotspot fixes).  
**Option B:** Deferred until Oops JSON exists.

## File / hash log

| Artifact | Path | SHA-256 | Notes |
|----------|------|---------|-------|
| Wrexz subscription | `…\Mods\Workshop\3525366816.json` | `B7728FF2…0E89` | Do not edit |
| Repo ref / workspace | gitignored copies | same | See MANIFEST |
| Oops | missing | — | |
| Manifest | `refs/workshop/MANIFEST.md` | — | Tracked |

## Next action

**Agents:** Start M3 per [docs/M3_HANDOFF.md](docs/M3_HANDOFF.md) (External Editor and/or extract/inject; prove no-change round trip).  
**Dan (~15 min, when available):** In-game smoke + TTS UI version; optionally subscribe Oops for diff.
