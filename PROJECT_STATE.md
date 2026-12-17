# Project state

**Last updated:** 2026-12-16 (America/Chicago) — M3 round-trip tooling  
**Current milestone:** **M3** complete → **M4** first verified fix  
**Repo:** [github.com/6425techdan/MtgUpdate](https://github.com/6425techdan/MtgUpdate)

## Status summary

M3 extract/inject tooling proves **no-change round trip**: `scripts_equal` + `parsed_trees_equal` (`verified`). Raw file SHA differs benignly (JSON formatting). Editable sources live under `src/`. Subscription Workshop file untouched. Next: M4 defect fix with evidence ([docs/M4_HANDOFF.md](docs/M4_HANDOFF.md)).

**Lineage:** Multi-source composite (D007). Architecture: A → C + D (D004/D008).

## Blocker status

| Need | Detail |
|------|--------|
| Round-trip tooling | **Done** — see [docs/ROUNDTRIP_EVIDENCE.md](docs/ROUNDTRIP_EVIDENCE.md) |
| In-game smoke / which importer fails | Still `needs in-game test` (blocks choosing M4 target) |
| Oops JSON | Still missing (optional for B) |

## Milestone checklist

### M0–M2
- [x] Docs, baseline snapshot, static inventory, A→C/D gate

### M3 — Repeatable workflow
- [x] `src/` layout (global + 246 scripted object nodes)
- [x] `tools/tts_roundtrip.py` extract / inject / verify
- [x] No-change round trip proven (parsed tree + script hashes)
- [x] [docs/DEVELOPMENT_WORKFLOW.md](docs/DEVELOPMENT_WORKFLOW.md) + recovery notes
- [x] M4 handoff

### M4 — Stabilization (next)
- [ ] Reproduce one defect in TTS
- [ ] Fix owning `src/` files; inject + verify; in-game confirm
- [ ] Regression note

## Architecture stance

**A** runtime baseline · **C** isolate strands · **D** per-GUID fixes · **B** deferred

## File / hash log

| Artifact | SHA-256 / note |
|----------|----------------|
| Wrexz ref + subscription | `B7728FF2405ADF8C9C54400D3868ABD94190B9FEBABFDAFDBD473D1DE3890E89` (match) |
| Round-trip | PASS — [docs/ROUNDTRIP_EVIDENCE.md](docs/ROUNDTRIP_EVIDENCE.md) |
| `src/` | ~1.8 MB extracted scripts (tracked) |
| Large JSON | gitignored |

## Next action

**Dan:** In-game smoke — note which importer/object fails (rikrassen vs Amuzet vs DX) + TTS UI version.  
**Agents:** After repro, M4 per [docs/M4_HANDOFF.md](docs/M4_HANDOFF.md).
