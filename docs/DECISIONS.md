# Decisions

Record durable choices here. Mutable status stays in [../PROJECT_STATE.md](../PROJECT_STATE.md).

## D001 — Behavioral baseline is Wrexz

- **Date:** 2026-12-16
- **Decision:** Use Workshop `3525366816` (Wrexz — MTG EDH 4 Players) as the behavioral / **target end-state** baseline.
- **Context:** Dan selected Wrexz; it includes Kirby with commander precons. Oops `2296042369` is upstream context / diff reference, not the starting playable target. Wrexz is **not** sole provenance — see D007.
- **Status:** Active

## D002 — TeamDman repo is not table source

- **Date:** 2026-12-16
- **Decision:** Treat the GitHub link on the Oops Workshop page as a player guide only.
- **Evidence:** [TeamDman/Guides … TabletopSimulator.md](https://github.com/TeamDman/Guides/blob/master/MTG/TabletopSimulator.md) is how-to-play content (`verified`).
- **Status:** Active

## D003 — Provisional architecture Option A (M0–M1)

- **Date:** 2026-12-16
- **Decision:** Develop from the Wrexz baseline (**Option A**) for M0–M1. Do **not** lock a permanent architecture.
- **Options considered:**
  - **A** — Keep modified Workshop (Wrexz) as development baseline
  - **B** — Prefer fresher Oops upstream; re-port Wrexz enhancements
  - **C** — Modular isolation of project-specific content
  - **D** — Incrementally replace broken components
- **Rationale:** Matches Dan’s preferred behavior; lowest early regression risk; no shared VCS history to “git fork.” Importer/Kirby pain implies A alone is insufficient long-term.
- **Status:** Superseded by D004/D008 at M2 exit (A remains runtime baseline)

## D004 — M2 architecture gate (prefer A→C with D)

- **Date:** 2026-12-16 (scheduled); **executed** 2026-12-16 with file evidence
- **Decision:** Keep **Option A** as the playable/target baseline (Wrexz workspace). Evolve toward **Option C** (isolate layers: table core / Encoder-modules / importers / Kirby content). Use **Option D** for hotspot fixes (one importer or module at a time). Revisit **Option B** only after Oops JSON exists and shows Wrexz core unsalvageable.
- **Evidence (static, `verified`):** see D008 / [ANALYSIS.md](ANALYSIS.md) / [ARCHITECTURE.md](ARCHITECTURE.md).
- **Status:** Active recommendation (Dan may override)

## D005 — Never edit Workshop subscription files in place

- **Date:** 2026-12-16
- **Decision:** Immutable copies under `refs/workshop/`; editable work only via isolated saves / `workspace/`.
- **Status:** Active (also in [../AGENTS.md](../AGENTS.md))

## D006 — M0 is documentation only

- **Date:** 2026-12-16
- **Decision:** M0 lands docs, agent rules, and prompts. No gameplay Lua, no build system, no Workshop publish.
- **Status:** Active for M0; superseded when later milestones authorize those workstreams

## D007 — Multi-source composite; reverse engineer from M2+

- **Date:** 2026-12-16
- **Decision:** Treat the playable table as a **composite lineage**, not a clean single-repo fork of one author. Wrexz is the desired product behavior; provenance spans Oops base, rikrassen importer, Kirby/precons, Encoder (Tyrant / Tipsy Hobbit), and other credited modules/assets (see [REFERENCES.md](REFERENCES.md) attribution register).
- **Implication for M2+:** Inventory and diffs must map **which incorporated project** owns each hotspot (importer, Kirby, Encoder, room, etc.). Architecture Option C/D is about isolating those strands. Redistribution/permission for each strand stays `unknown` until verified — blocks naive republish claims ([PUBLISHING.md](PUBLISHING.md)).
- **Status:** Active

## D008 — M2 inventory findings that drive C/D

- **Date:** 2026-12-16
- **Decision:** Treat the following as established from Wrexz JSON for planning (not in-game proof):
  1. **Kirby bulk** is bag `8b870b` nickname `Commander Kriby` (161 precon bags; ~16k nested cards) — isolate from script diffs.
  2. **Import surface is plural:** rikrassen (`ddf5de`/`222541`), Amuzet Card Importer 4.5 (`e83081`), DXHHH101 MTG Importer (`80c03d`) + mats, Deck Lister, plus Global Scryfall helpers — Option D fixes must name the GUID/stack ([DECK_IMPORT_PATH.md](DECK_IMPORT_PATH.md)).
  3. **Encoder stack** is present as Jophire Encoder (`02e062`) + TyrantNomad Easy Modules (`b93b40`) with live GitHub raw URLs.
  4. **Oops compare blocked** until `2296042369.json` is captured — do not choose B yet.
- **Status:** Active
