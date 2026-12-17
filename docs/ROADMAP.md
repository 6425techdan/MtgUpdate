# Roadmap (M0–M7)

Living checklist. Status detail lives in [../PROJECT_STATE.md](../PROJECT_STATE.md). Architecture decisions: [DECISIONS.md](DECISIONS.md).

## M0 — Discovery and project initialization

- [x] Inspect repository (was stub README only)
- [x] Research Wrexz `3525366816` + Oops `2296042369` + TTS KB/API
- [x] Confirm TeamDman link is a player guide, not source
- [x] Provisional architecture: Option A (M0–M1); M2 gate toward C/D
- [x] Repo docs foundation: `AGENTS.md`, `PROJECT_STATE.md`, essential `docs/*`, `prompts/*`, `.gitignore`
- [x] Record confirmed local path for `3525366816.json` in `PROJECT_STATE.md`

**Exit:** Coherent plan in-repo; missing local inputs listed; ready for local investigation.

## M1 — Functional baseline

- [x] Locate Workshop JSON for `3525366816` (optional Oops still missing)
- [x] Copy immutable snapshot to `refs/workshop/` + [MANIFEST.md](../refs/workshop/MANIFEST.md) (JSON gitignored; Steam/Unity metadata recorded)
- [x] Create isolated `workspace/` + TTS Saves copy (never edit subscription in place)
- [x] Draft `docs/BASELINE_BEHAVIOR.md` (load steps + Workshop-comment observations)
- [ ] Smoke-test seats, importer open, one Kirby precon, draw/untap (`needs in-game test`)
- [ ] Confirm original Workshop subscription still loads unchanged in TTS (`needs in-game test`)

**Exit:** Editable isolated save + documented baseline behavior (in-game smoke still open).

## M2 — Reverse engineering and comparison

Wrexz is the **behavioral/target** baseline, not sole provenance. M2+ reverse-engineers a **multi-source composite** (Oops + rikrassen importer + Kirby/precons + Encoder/modules + credited assets — [REFERENCES.md](REFERENCES.md), [DECISIONS.md](DECISIONS.md) D007). Deliverables: [ANALYSIS.md](ANALYSIS.md), [ARCHITECTURE.md](ARCHITECTURE.md), [DECK_IMPORT_PATH.md](DECK_IMPORT_PATH.md).

- [x] Inventory Global + object scripts / GUIDs / URLs from Wrexz JSON
- [x] Map components back to incorporated projects (Encoder / plural importers / Kirby / morph / …)
- [x] Diff vs Oops snapshot — **blocked** (Oops JSON missing); see [DIFF_OOPS_VS_WREXZ.md](DIFF_OOPS_VS_WREXZ.md)
- [x] Document architecture + regression risks ([ARCHITECTURE.md](ARCHITECTURE.md))
- [x] **Architecture gate:** A baseline → C isolation + D hotfixes; B deferred ([DECISIONS.md](DECISIONS.md) D004/D008)
- [x] M3 handoff ([M3_HANDOFF.md](M3_HANDOFF.md))

**Exit:** Written inventory tying hotspots to lineage strands + explicit architecture choice for M3+.

## M3 — Repeatable development workflow

See [DEVELOPMENT_WORKFLOW.md](DEVELOPMENT_WORKFLOW.md), [ROUNDTRIP_EVIDENCE.md](ROUNDTRIP_EVIDENCE.md), [M3_HANDOFF.md](M3_HANDOFF.md).

- [x] Choose edit path: file extract/inject (`tools/tts_roundtrip.py`); External Editor optional later
- [x] Organize editable source under `src/`
- [x] Prove no-change round trip (script SHA + parsed-tree equality; raw SHA may differ)
- [x] Document recovery from `refs/workshop/`
- [x] M4 handoff ([M4_HANDOFF.md](M4_HANDOFF.md))

**Exit:** Safe edit → load loop without corrupting refs.

## M4 — Stabilization

See [M4_HANDOFF.md](M4_HANDOFF.md), [BUG_TRACKER.md](BUG_TRACKER.md), [IMPORTER_CALL_GRAPHS.md](IMPORTER_CALL_GRAPHS.md), [../workshop/README.md](../workshop/README.md).

- [x] Prioritize defects in bug tracker (static + community)
- [x] High-confidence static fix BUG-001 (`WebRequrest` → `WebRequest` in Card Importer 4.5) — **not in-game confirmed**
- [x] High-confidence static fix BUG-002 (Scryfall `http`→`https` + `apiRnd` base) — **not in-game confirmed**
- [x] BUG-004 DX collection error print + BUG-012 Deck Lister empty-tabs deadlock — **not in-game confirmed**
- [x] Workshop packaging helpers + [STEAM_PATHS.md](STEAM_PATHS.md) + PUBLISHING gap (repo→inject→Saves→Upload)
- [x] Static importer tests (`tools/test_static_importers.py`)
- [ ] In-game verify BUG-001 / BUG-002 / BUG-004 / BUG-012 + reproduce primary importer failure strand
- [ ] Further Option-D fixes with evidence + regression notes
- [ ] Update [TESTING.md](TESTING.md) cases as needed

**Exit:** At least one **in-game** verified fix with rollback notes (static-only ≠ exit).

## M5 — Enhancements

- [ ] Prioritized UX / reliability / performance changes
- [ ] Each change has acceptance criteria and rollback

**Exit:** Agreed enhancement set shipped to the workspace save.

## M6 — Independent release

- [ ] Redistribution / credit review ([PUBLISHING.md](PUBLISHING.md))
- [ ] Regression + multiplayer smoke
- [ ] Workshop publish prep (prefer hidden / friends-only first)

**Exit:** Independent Workshop item Dan controls (visibility as agreed).

## M7 — Ongoing maintenance

- [ ] Issue tracking habit
- [ ] Watch Oops / Scryfall / TTS platform changes
- [ ] Iterate releases

**Exit:** Sustainable maintenance loop (ongoing).
