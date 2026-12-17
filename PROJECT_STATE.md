# Project state

**Last updated:** 2026-12-16 (America/Chicago) — lineage/attribution correction  
**Current milestone:** M0 complete locally → **M1** (baseline capture)  
**Repo:** [github.com/6425techdan/MtgUpdate](https://github.com/6425techdan/MtgUpdate)

## Status summary

M0 documentation is committed in the local checkout (`AGENTS.md`, docs, prompts, `.gitignore`, real `README.md`). **Wrexz Workshop JSON is on disk** (path confirmed this session). Next work is M1: copy an immutable snapshot into `refs/workshop/`, create an isolated workspace save, and smoke-test — still **no** gameplay Lua edits and **no** Workshop publish.

**Lineage note:** Wrexz is the desired end-state product, but the table is a **multi-source composite** (Oops base, rikrassen importer, Kirby/precons, credited Encoder/modules/assets). M2+ reverse-engineers that composite — Wrexz is behavioral/target baseline, not sole provenance ([docs/REFERENCES.md](docs/REFERENCES.md), [docs/DECISIONS.md](docs/DECISIONS.md) D007).

## Blocker status

| Need | Detail |
|------|--------|
| Local Wrexz Workshop JSON | **Found** — see hash log |
| Optional Oops JSON | Still missing (`2296042369.json` not under Documents or OneDrive Workshop folders) |
| Also useful | TTS version string from in-game UI (not recorded yet) |

Primary path blocker for M1 snapshotting is cleared. Remaining M1 work is copy + isolate + smoke-test.

## Milestone checklist (living)

### M0 — Discovery / docs foundation
- [x] Inspect stub repo; research Workshop + TTS domain (Project store assessment)
- [x] Provisional architecture: Option A for M0–M1; M2 gate toward C/D
- [x] Author `AGENTS.md`, `PROJECT_STATE.md`, essential `docs/*`, `prompts/*`, `.gitignore`
- [x] Confirm local path (+ size) for `3525366816.json`

### M1 — Functional baseline (next)
- [ ] Copy immutable snapshots → `refs/workshop/` + record hashes / TTS version in-repo copy note
- [ ] Create isolated `workspace/` save (Save As / copy — never edit subscription in place)
- [ ] Smoke-test in TTS; start `docs/BASELINE_BEHAVIOR.md`
- [ ] Confirm original Workshop subscription still loads unchanged
- [ ] Optional: subscribe/load Oops and capture `2296042369.json` for diff

### Later (see [docs/ROADMAP.md](docs/ROADMAP.md))
M2 inventory + architecture gate · M3 round-trip workflow · M4 first verified fix · M5 enhancements · M6 independent release · M7 maintenance

## Architecture stance

**Active:** Option **A** (Wrexz = behavioral/target baseline).  
**Composite:** Multi-source reverse engineering from M2+ (D007).  
**Gate:** End of M2 — prefer A→C with D for broken modules; revisit B only if needed.  
Recorded in [docs/DECISIONS.md](docs/DECISIONS.md).

## Known risks (from discovery)

- TTS 2.0 permission / networking prompts (`community report`)
- Deck importer / Kirby / Scryfall-related breakage (`community report` on Wrexz)
- No clear OSS license on the Oops lineage; **each incorporated project’s redistribution status `unknown`** until verified (`observed` / Dan correction)
- Wrexz may lag Oops fixes (`observed` update stamps)
- Large Kirby bundle → noisy diffs (`inference`) — local file ~43 MB supports this
- Incomplete credit chain (Oops admits unnamed “other tables and mods”) — M2 inventory must expand the register

## File / hash log

| Artifact | Path | SHA-256 | Notes |
|----------|------|---------|-------|
| Wrexz Workshop JSON | `C:\Users\Danlake\Documents\My Games\Tabletop Simulator\Mods\Workshop\3525366816.json` | `B7728FF2405ADF8C9C54400D3868ABD94190B9FEBABFDAFDBD473D1DE3890E89` | Size 45,178,659 bytes; mtime 2026-12-16 5:25:02 PM America/Chicago; **do not edit in place** |
| Oops Workshop JSON | *not found* under Documents or OneDrive Workshop dirs | — | Optional for M2 diff |
| Workspace save | *not created* | — | M1 |
| Repo `refs/workshop/` copy | *not created* | — | M1 |

## Next action (~15 minutes, Dan)

1. In TTS, note the **version string** from the UI.
2. **Save As** the Wrexz table to a new numbered save (or copy the JSON aside) — do **not** edit `Mods\Workshop\3525366816.json` in place.
3. Optionally: ask an agent session to copy the Workshop file into `refs/workshop/3525366816.json` and record the copy in git (large ~43 MB — confirm before committing binaries).

Agents: after that, continue with [prompts/03-baseline.md](prompts/03-baseline.md).
