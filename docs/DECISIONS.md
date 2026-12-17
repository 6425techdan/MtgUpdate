# Architectural decision log

Record significant decisions. Update when revisited.

Template fields: ID · Date · Context · Options · Selected · Rationale · Consequences · Revisit when.

---

## ADR-001 — Provisional development baseline (Options A–D)

| Field | Content |
|-------|---------|
| **ID** | ADR-001 |
| **Date** | 2026-12-16 (America/Chicago) |
| **Context** | Two Workshop tables exist. Dan prefers Wrexz behavior (Kirby precon table). Oops is upstream context. No shared git history. Repo was empty of source. Need a starting architecture without locking permanently before local JSON analysis. |
| **Options** | **A** Keep Wrexz as development baseline. **B** Prefer fresher upstream (Oops); re-implement Wrexz enhancements. **C** Modular isolation of project-specific enhancements. **D** Incrementally replace broken components while preserving behavior. |
| **Selected** | **Provisional A for M0–M1.** At end of **M2**, prefer evolving **A → C** with **D** replacements for confirmed broken modules (importer / Kirby / related). Consider **B** only if Wrexz is unsalvageable. |
| **Rationale** | Matches Dan’s stated behavioral baseline; lowest effort to reach M1; comments indicate importer/Kirby pain so A alone is not long-term; Oops update stamp appears newer (`observed`) but re-porting full Kirby precon bulk is high unknown cost without files. Evidence labeled in [`m0-discovery-assessment.md`](m0-discovery-assessment.md) §5. |
| **Consequences** | Early work targets Wrexz JSON snapshots and isolated saves. Diff tooling vs Oops is mandatory before permanent structure. Risk of missing Oops-only fixes until M2. |
| **Revisit when** | M2 inventory complete; Wrexz JSON unreadable/unsalvageable; legal/redistribution constraints force a clean-room approach; or Dan explicitly selects B/C/D. |

---

## ADR-002 — Source acquisition path

| Field | Content |
|-------|---------|
| **ID** | ADR-002 |
| **Date** | 2026-12-16 (America/Chicago) |
| **Context** | No official Oops/Wrexz full-table git found. TeamDman link is a player guide (`verified`). |
| **Options** | Wait for upstream git; reverse from Workshop JSON; use community forks (χ / Riftbound) as drop-in baseline. |
| **Selected** | Steam subscribe → local Workshop JSON → copy into `refs/workshop/` → isolate workspace save → extract scripts later (M3). Community forks are **reference patterns only**. |
| **Rationale** | Only path that yields the actual Wrexz baseline Dan wants. |
| **Consequences** | M1 blocked on Dan’s local files. Cloud agents cannot obtain Workshop binaries alone. |
| **Revisit when** | An official source repo appears, or legal constraints forbid retaining snapshots. |

---

## ADR-004 — 1:1 clone then iterate

| Field | Content |
|-------|---------|
| **ID** | ADR-004 |
| **Date** | 2026-12-16 (America/Chicago) |
| **Context** | Dan clarified the primary product goal: independently own a faithful copy of the preferred table, then fix bugs and add features. Workshop “forks” (reuploads / derivatives) are common; there is no shared git history with Oops/Wrexz. |
| **Options** | Clean-room rewrite; selective feature port onto Oops; **1:1 clone of Wrexz then iterate**; hybrid modular extract first. |
| **Selected** | **1:1 clone/recreate Wrexz (`3525366816`) as the independent baseline**, then address bugs and add features. Aligns with provisional Option A through M1. |
| **Rationale** | Matches stated goal and behavioral baseline; lowest path to a working owned table; modularization (C) and component replacement (D) remain available after M2 inventory. |
| **Consequences** | M1 prioritizes complete snapshot + isolated loadable save over early refactors. Publishing still requires redistribution/credit review (NOTICE). |
| **Revisit when** | Legal constraints block derivative republish; Wrexz JSON unsalvageable; or M2 gate chooses B. |

---

## ADR-003 — Documentation before tooling

| Field | Content |
|-------|---------|
| **ID** | ADR-003 |
| **Date** | 2026-12-16 (America/Chicago) |
| **Context** | Temptation to build extract/inject tooling early. |
| **Options** | Tooling-first; docs/baseline-first; hybrid. |
| **Selected** | Docs + persistent AI instructions in M0; isolated baseline in M1; tooling only in M3 after no-change round-trip design. |
| **Rationale** | Master prompt and discovery assessment: no gameplay/tooling before baseline; avoid destroying serialized fields. |
| **Consequences** | `src/` and `tools/` deferred. External Editor may be used for live edits before full extract tooling. |
| **Revisit when** | M3 starts or External Editor proves insufficient. |
