# Importer call graphs (static)

Reverse-engineered from `src/` (Wrexz extract). **No in-game verification** unless noted.  
Companion: [DECK_IMPORT_PATH.md](DECK_IMPORT_PATH.md), [BUG_TRACKER.md](BUG_TRACKER.md).

## Summary matrix

| Strand | GUID(s) | Boot | Primary network | Spawn / handler |
|--------|---------|------|-----------------|-----------------|
| rikrassen | `ddf5de`, `222541` | `onLoad` → button `click_show_import` | `https://importer.rikrassen.xyz` + static CDN | Bundled `api` NDJSON → deck objects |
| Amuzet 4.5 | `e83081` | Object UI / chat modes | Scryfall + Moxfield (+ optional GIT self-update) | `setCard` / `spawnDeck` / `Card` |
| DX Importer | `80c03d` | Load + version check | GitHub raw Main.lua / ScriptVersions + Scryfall collection | `createDeckObject` / collection POST |
| DX mats | `5aebeb`, `3ede22` | Mat scripts | GitHub InfiniteDeckloaderMat + Scryfall named/search | Deck loader helpers |
| Deck Lister | `5006a4` | Helper UI | Messaging / reimport (Amuzet ecosystem) | List / reimport prompts |
| Global Scryfall | *(Global)* | XmlUI / chat | `https://api.scryfall.com` search/named | `objectProccessor` / `getDeck` |

---

## 1. rikrassen (`ddf5de` / `222541`)

```text
onLoad
  └─ createButton(click_show_import)
click_show_import
  └─ modal UI (deck/draft/cube)
       └─ version gate: WebRequest.get(BaseURL..'/version')
            └─ optional: WebRequest.get(asset_base_url..'/importer.lua')  # may replace script
       └─ submit: WebRequest.custom(POST, JSON, Accept: NDJSON)
            └─ api module streams cards → spawn
```

**PROD URLs:** `https://importer.rikrassen.xyz`, `https://importer-static.rikrassen.xyz`  
**DEV only:** `http://localhost:8080` / `8082` (behind `env ~= PROD`)  
**Static defects:** none high-confidence without network. Failures likely TTS permissions / remote host (BUG-003, BUG-005).

---

## 2. Amuzet Card Importer 4.5 (`e83081`)

```text
UI / chat mode dispatch
  ├─ Deck URL routers (moxfield, tappedout, mtggoldfish, cubecobra, scryfall CSV)
  │    └─ WebRequest → spawnDeck / spawnDeckFromScryfall / spawnCSV
  ├─ Scryfall named / search / set / random (apiRnd, apiSet, Booster.*)
  │    └─ ScryfallGet / WebRequest.get → setCard → Card(...)
  ├─ art_series branch → WebRequest.get(named?fuzzy=face1) → setCard / Card
  ├─ Legalities / Legal / Text / Rules / Prints / Mystery
  └─ optional GITURL → uVersion self-update
```

**Fixes applied (static):**

| Bug | Change |
|-----|--------|
| BUG-001 | `WebRequrest` → `WebRequest` on `art_series` path |
| BUG-002 | All `http://api.scryfall.com` → `https://`; booster `u:sub(1,39)` → `apiRnd` |

---

## 3. DXHHH101 (`80c03d` + mats)

```text
onLoad / update
  └─ WebRequest.get(GitHub raw Main.lua)
  └─ WebRequest.get(ScriptVersions.json)
loadDeckFromScryfall
  └─ WebRequest.custom POST https://api.scryfall.com/cards/collection
       └─ createDeckObject
```

Mats (`5aebeb` / `3ede22`): Scryfall ID / multiverse / set-num / search / named bases are already **https**.  
**Static fix BUG-004:** collection POST HTTP 200 + `object=="error"` now `printError` + unlock caller (was silent).

---

## 4. Deck Lister (`5006a4`)

Helper / reimport messaging tied to Amuzet-style flows. No Scryfall `http://` API host found in static scan.

**Static fix BUG-012:** empty notebook (`#tabs==0`) no longer deadlocks on `proceed`/`Wait.condition` — always schedules the notebook tab after removing matching color tabs.

---

## 5. Global Scryfall

```text
search / named URL build (https://api.scryfall.com/...)
  └─ WebRequest.get → objectProccessor / getDeck
```

Protocol already https. Internal names `objectProccessor` / `deckSeach` are consistent misspellings (BUG-010) — do not rename without call-site audit.

---

## Debug order (unchanged)

1. Which object was clicked?
2. TTS permission toast for that host?
3. Patch that strand only (Option D).
