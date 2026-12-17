# Decisions

Record durable choices here. Mutable status stays in [../PROJECT_STATE.md](../PROJECT_STATE.md).

## D001 — Behavioral baseline is Wrexz

- **Date:** 2026-12-16
- **Decision:** Use Workshop `3525366816` (Wrexz — MTG EDH 4 Players) as the behavioral baseline.
- **Context:** Dan selected Wrexz; it includes Kirby with commander precons. Oops `2296042369` is upstream context / diff reference, not the starting playable target.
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
- **Status:** Active until M2 gate

## D004 — M2 architecture gate (prefer A→C with D)

- **Date:** 2026-12-16
- **Decision:** At end of M2 inventory/diff, prefer evolving **A → C** (isolate Kirby/importer vs core scripts) with **D** replacements for confirmed broken modules. Revisit **B** only if Wrexz JSON is unsalvageable versus a freshly saved Oops table.
- **Status:** Scheduled (execute at M2 exit)

## D005 — Never edit Workshop subscription files in place

- **Date:** 2026-12-16
- **Decision:** Immutable copies under `refs/workshop/`; editable work only via isolated saves / `workspace/`.
- **Status:** Active (also in [../AGENTS.md](../AGENTS.md))

## D006 — M0 is documentation only

- **Date:** 2026-12-16
- **Decision:** M0 lands docs, agent rules, and prompts. No gameplay Lua, no build system, no Workshop publish.
- **Status:** Active for M0; superseded when later milestones authorize those workstreams
