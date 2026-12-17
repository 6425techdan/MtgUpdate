# BUG-012 — Deck Lister empty-notebook deadlock

| Field | Value |
|-------|-------|
| ID | BUG-012 |
| Priority | P1 |
| Locus | Deck Lister GUID `5006a4` |
| Status | **fixed-static** — `needs in-game test` |
| File | `src/objects/00014_d0_5006a4_Deck_Lister/LuaScript.lua` |

## Defect

`lister` set `proceed=false`, then only set `proceed=true` inside `for i,tab in pairs(tabs)` when `i==#tabs`. If `#tabs==0`, the loop never ran, `Wait.condition` never fired, and no notebook tab / reimport prompt appeared.

## Fix

Remove the `proceed` / `Wait.condition` gate. After removing matching color tabs (if any), always `Wait.time(..., 0.2)` to add the notebook tab and broadcast.

## Rollback

Restore the prior `proceed`/`Wait.condition` block from git history, then re-inject.
