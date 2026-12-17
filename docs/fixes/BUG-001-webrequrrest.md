# BUG-001 — `WebRequrest.get` typo in Card Importer 4.5

| Field | Value |
|-------|-------|
| Status | **fixed-static** (not in-game confirmed) |
| Priority | P0 |
| Object | Card Importer 4.5 · GUID `e83081` · path `ObjectStates/248` |
| Source file | `src/objects/00222_d0_e83081_854FD9_Card_Importer_49D54F_4_5/LuaScript.lua` |

## RCA

On the `json.layout=='art_series'` branch the script called **`WebRequrest.get(...)`** (extra `r`). That global does not exist in TTS; Lua raises an error when that branch runs (e.g. art-series / related double-face art handling). Neighboring code correctly uses `WebRequest.get` / `ScryfallGet`.

**Confidence:** high — single misspelled identifier; falsifiable by importing an art-series card or forcing that layout path.

## Fix

```diff
- WebRequrest.get('http://api.scryfall.com/cards/named?fuzzy='..
+ WebRequest.get('http://api.scryfall.com/cards/named?fuzzy='..
```

No other `WebRequrest` occurrences under `src/`. Left `http://` on this line unchanged in this patch (see BUG-002 for scheme hardening).

## Verification (static)

- Injected to `workspace/TS_Save_MtgUpdate_Dev.json` via `tools/tts_roundtrip.py inject`
- Script hash diff vs ref: **exactly one** changed node — `ObjectStates/248/LuaScript`
- Subscription Workshop JSON SHA unchanged (`B7728FF2…0E89`)
- In-game confirmation: **`needs in-game test`**

## Rollback

```powershell
git checkout -- src/objects/00222_d0_e83081_854FD9_Card_Importer_49D54F_4_5/LuaScript.lua src/manifest.json src/objects/00222_d0_e83081_854FD9_Card_Importer_49D54F_4_5/meta.json
python tools/tts_roundtrip.py inject --in refs/workshop/3525366816.json --src src --out workspace/TS_Save_MtgUpdate_Dev.json
```

Or restore workspace from `refs/workshop/3525366816.json`.
