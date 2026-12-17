# Project state

**Last updated:** 2026-12-16 (America/Chicago) — M1 baseline capture  
**Current milestone:** **M1** largely complete (docs/snapshots); in-game smoke → Dan → then **M2** inventory  
**Repo:** [github.com/6425techdan/MtgUpdate](https://github.com/6425techdan/MtgUpdate)

## Status summary

M0 docs are on `origin/main`. M1 copied an immutable Wrexz snapshot to `refs/workshop/` (JSON **gitignored**; [refs/workshop/MANIFEST.md](refs/workshop/MANIFEST.md) tracked), created isolated workspace + TTS Saves copies, and drafted [docs/BASELINE_BEHAVIOR.md](docs/BASELINE_BEHAVIOR.md). Subscription Workshop file was **not** modified. In-game smoke still `needs in-game test`.

**Lineage note:** Wrexz is the desired end-state product, but the table is a **multi-source composite** (Oops base, rikrassen importer, Kirby/precons, credited Encoder/modules/assets). M2+ reverse-engineers that composite — Wrexz is behavioral/target baseline, not sole provenance ([docs/REFERENCES.md](docs/REFERENCES.md), [docs/DECISIONS.md](docs/DECISIONS.md) D007).

## Blocker status

| Need | Detail |
|------|--------|
| Local Wrexz Workshop JSON | **Found + copied** to `refs/workshop/` |
| Optional Oops JSON | Still missing |
| In-game smoke + TTS UI version | Pending Dan |
| Git large JSON | Intentionally **not** committed (~43 MB gitignored) |

## Milestone checklist (living)

### M0 — Discovery / docs foundation
- [x] Inspect stub repo; research Workshop + TTS domain
- [x] Provisional architecture: Option A for M0–M1; M2 gate toward C/D
- [x] Author `AGENTS.md`, `PROJECT_STATE.md`, essential `docs/*`, `prompts/*`, `.gitignore`
- [x] Confirm local path (+ size) for `3525366816.json`
- [x] Push M0 commits to `origin/main`

### M1 — Functional baseline
- [x] Locate Workshop JSON for `3525366816` (Oops still missing)
- [x] Copy immutable snapshot → `refs/workshop/` + MANIFEST (hashes; Steam/Unity metadata)
- [x] Create isolated `workspace/` + TTS `Saves\TS_Save_MtgUpdate_Dev.json` (subscription untouched)
- [x] Draft `docs/BASELINE_BEHAVIOR.md` (load steps + Workshop-comment observations)
- [ ] In-game smoke-test seats / importer / Kirby / draw-untap (`needs in-game test`)
- [ ] Confirm original Workshop subscription still loads in TTS UI (`needs in-game test`; file hash still matches snapshot)
- [ ] Optional: capture Oops `2296042369.json`

### Later
M2 inventory — see [docs/M2_HANDOFF.md](docs/M2_HANDOFF.md) and [docs/ROADMAP.md](docs/ROADMAP.md).

## Architecture stance

**Active:** Option **A** (Wrexz = behavioral/target baseline).  
**Composite:** Multi-source reverse engineering from M2+ (D007).  
**Gate:** End of M2 — prefer A→C with D for broken modules; revisit B only if needed.

## Known risks (from discovery)

- TTS 2.0 permission / networking prompts (`community report`)
- Deck importer / Kirby / Scryfall-related breakage (`community report` on Wrexz)
- Each incorporated project’s redistribution status `unknown` until verified
- Wrexz may lag Oops fixes; large Kirby bundle → noisy diffs
- Incomplete credit chain — M2 inventory must expand the register

## File / hash log

| Artifact | Path | SHA-256 | Notes |
|----------|------|---------|-------|
| Wrexz subscription (do not edit) | `C:\Users\Danlake\Documents\My Games\Tabletop Simulator\Mods\Workshop\3525366816.json` | `B7728FF2405ADF8C9C54400D3868ABD94190B9FEBABFDAFDBD473D1DE3890E89` | mtime 2026-12-16 5:25:02 PM America/Chicago |
| Repo ref copy (gitignored) | `refs/workshop/3525366816.json` | same | Match verified after copy |
| Workspace (gitignored) | `workspace/TS_Save_MtgUpdate_Dev.json` | same | Isolated edit target |
| TTS Saves copy | `…\Saves\TS_Save_MtgUpdate_Dev.json` | same | May need in-game Save As to appear in UI |
| Oops | *missing* | — | Optional for M2 |
| Manifest (tracked) | `refs/workshop/MANIFEST.md` | — | Authoritative tracked metadata |

## TTS host evidence

| Field | Value | Label |
|-------|-------|-------|
| Steam buildid | `27433356` | `observed` |
| EXE ProductVersion | `6000.7.0f1 (ea2b73bb28cf)` | `observed` |
| Install | `G:\SteamLibrary\steamapps\common\Tabletop Simulator` | `verified` |
| In-game version string | *unknown* | `needs in-game test` |

## Next action (~15 minutes, Dan)

1. Open TTS; load `TS_Save_MtgUpdate_Dev` (or Workshop → **Save As**).
2. Note in-game version; run smoke checklist in [docs/BASELINE_BEHAVIOR.md](docs/BASELINE_BEHAVIOR.md).
3. Reply with pass/fail + version string.

Agents: after smoke notes land, start [prompts/04-inventory.md](prompts/04-inventory.md) / [docs/M2_HANDOFF.md](docs/M2_HANDOFF.md).
