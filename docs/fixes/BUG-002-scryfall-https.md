# BUG-002 — Amuzet Scryfall `http://` → `https://`

| Field | Value |
|-------|-------|
| ID | BUG-002 |
| Priority | P1 |
| Locus | Card Importer 4.5 GUID `e83081` |
| Status | **fixed-static** — `needs in-game test` |
| File | `src/objects/00222_d0_e83081_854FD9_Card_Importer_49D54F_4_5/LuaScript.lua` |

## Defect

Eleven call sites used `http://api.scryfall.com/...` while the rest of the same script (and Global / DX) already used `https://`. Mixed protocol is a high-confidence TTS 2.0 / redirect / permission failure mode.

## Fix

1. Replace every `http://api.scryfall.com` with `https://api.scryfall.com`.
2. Replace booster foil-slot `u:sub(1,39)..` with `apiRnd..` so the base URL length is not hard-coded to the old `http` (39-char) prefix. After https, that prefix is 40 characters; leaving `sub(1,39)` would drop the `=` and break queries.

## Lines touched (post-fix anchors)

| Area | Approx. lines | Change |
|------|---------------|--------|
| `art_series` locale fetch | ~375 | `WebRequest.get('https://api.scryfall.com/cards/named?…')` |
| `apiRnd` constant | ~710 | https random base |
| `Booster.ADAMS` / `STANDARD` / `MANAMARKET` | ~786–815 | https URLs + `apiRnd..` foil slot |
| `Booster.PLANAR` | ~823 | https random base |
| `Legalities` / `Legal` | ~1140–1144 | https named |
| `Mystery` booster | ~1199–1209 | https random / cmb1 / fmb1 |

Exact line numbers can shift; use `rg "http://api.scryfall.com" src` — expect **zero** hits after this fix.

## Rollback

`git checkout HEAD~ -- src/objects/00222_…_e83081_…/LuaScript.lua` (or restore from pre-fix commit), then re-inject.

## Verification (static)

```powershell
python tools/test_static_importers.py
python tools/tts_roundtrip.py inject --in refs/workshop/3525366816.json --src src --out workspace/TS_Save_MtgUpdate_Dev.json
python tools/tts_roundtrip.py verify --a refs/workshop/3525366816.json --b workspace/TS_Save_MtgUpdate_Dev.json --report workspace/roundtrip_report.json
```

Expect: scripts differ only on edited Amuzet node; subscription ref SHA unchanged.

## Still needs in-game

Art-series path, random/booster helpers, Legalities/Legal chat commands under TTS 2.0 permission prompts.
