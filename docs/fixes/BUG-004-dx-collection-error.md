# BUG-004 — DX Scryfall collection silent error body

| Field | Value |
|-------|-------|
| ID | BUG-004 |
| Priority | P1 |
| Locus | MTG Importer DX GUID `80c03d` |
| Status | **fixed-static** — `needs in-game test` |
| File | `src/objects/00228_d0_80c03d_00B4FF_MTG_Importer_-_EF8B06_DX_-/LuaScript.lua` (~1043) |

## Defect

On HTTP 200 with JSON `object=="error"`, the collection handler unlocked the importer and returned **without** `printError` or unlocking the deck-loader caller — silent failure vs 429/5xx paths that already message the player.

## Fix

`printError("Scryfall collection error: " .. details)` and `caller.call("lockSelf", false)` in that branch (same pattern as rate-limit / 5xx).

## Note

GitHub `response_code` checks were already present; this was the remaining silent gap on the collection POST body.
