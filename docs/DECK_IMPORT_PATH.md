# Deck import execution paths (Wrexz)

Static trace from `refs/workshop/3525366816.json`. **No in-game verification** (`needs in-game test`).

The table contains **multiple** import implementations. “Importer broken” comments may refer to any of them.

## Map of import UIs

| Nickname | GUID(s) | Primary network targets |
|----------|---------|-------------------------|
| rikrassen's MTG Deck/Draft/Cube Importer | `ddf5de`, `222541` (duplicate) | `https://importer.rikrassen.xyz` + `importer-static.rikrassen.xyz` |
| Card Importer 4.5 | `e83081` | Scryfall + Moxfield APIs |
| MTG Importer DX | `80c03d` | Scryfall collection API + GitHub raw Main.lua / ScriptVersions |
| MTG Deck Loader DX (mats) | `5aebeb`, `3ede22` | GitHub InfiniteDeckloaderMat + ScriptVersions |
| Deck Lister | `5006a4` | Helper / reimport messaging (ties to Amuzet ecosystem) |
| Global Scryfall helpers | *(Global LuaScript)* | `api.scryfall.com` search/named → spawn |

Oops Workshop text highlights **rikrassen’s GUI importer** as the one-button table importer; Wrexz retains that **and** additional Amuzet/DX stacks (`verified`).

---

## Path 1 — rikrassen GUI (credited primary)

**Objects:** `ddf5de` / `222541` (~32.5 KB Lua each, appears bundled/`__bundle_modules`).

### Boot

1. `onLoad` → `utils.set_guid(self.getGUID())`.
2. Creates button `click_show_import` (“Open Importer GUI”).
3. Env switch: `env = 'PROD'` → `BaseURL = 'https://importer.rikrassen.xyz'`; assets from `https://importer-static.rikrassen.xyz` (staging/dev alternatives commented).

### Version / remote script

4. `M.check_version(base_url, asset_base_url, cb)`:
   - `WebRequest.get(base_url .. '/version')`
   - If remote version ≠ `CLIENT_VERSION`, `WebRequest.get(asset_base_url .. '/importer.lua')` and may replace/update script text via callback.
5. **Implication:** runtime behavior can track rikrassen’s hosted script, not only the embedded Lua (`verified` code path; live network `needs in-game test`).

### Import submit

6. UI modules: `modal`, `api`, `utils`, `assets` (bundled requires).
7. Deck/draft/cube tabs render buttons → submit builds JSON request.
8. `WebRequest.custom(url, 'POST', true, JSON.encode(req), headers…)` with:
   - `Accept: application/x-ndjson`
   - `Content-Type: application/json`
   - `X-Client-Version`
   - `Accept-Language`
9. Response stream expected to drive card/deck spawning (details in bundled `api` module inside same Lua blob).

### Failure modes (hypotheses)

| Symptom | Plausible static cause |
|---------|------------------------|
| TTS 2.0 permission deny | Blocked HTTPS to rikrassen hosts |
| “Importer broken” | `/version` or POST errors; remote `importer.lua` fetch fail |
| Staging/prod mismatch | `env` stuck or CDN asset 404 |

---

## Path 2 — Amuzet Card Importer 4.5

**Object:** `e83081` (~62 KB).

1. User operates Card Importer UI (object script).
2. Resolves decks via **Moxfield** (`https://api.moxfield.com/v2/decks/all/…`) and/or **Scryfall** named/search/random URLs.
3. `WebRequest.get` / `WebRequest.custom` → `spawnDeck` / `spawnDeckFromScryfall` / `setCard` style handlers.
4. Also references `GITURL` + `WebRequest.get(GITURL, self, 'uVersion')` for self-update pattern.

**Static fixes:** BUG-001 (`WebRequrest`→`WebRequest`); BUG-002 (all Scryfall API hosts → `https://`, booster foil slots use `apiRnd`). See [IMPORTER_CALL_GRAPHS.md](IMPORTER_CALL_GRAPHS.md).  
**Remaining hypotheses:** Scryfall throttling, Moxfield API changes, TTS 2.0 permissions (`needs in-game test`).

---

## Path 3 — DXHHH101 MTG Importer

**Object:** `80c03d` (~51 KB); mats `5aebeb` / `3ede22`.

1. On load / update check: `WebRequest.get` GitHub raw `…/MTGImporter/Main.lua` and `ScriptVersions.json`.
2. Deck load: `loadDeckFromScryfall` / `createDeckObject`.
3. Scryfall **collection** API via `WebRequest.custom` POST to `https://api.scryfall.com/cards/collection`.

**Hypotheses:** GitHub permission prompts (TTS 2.0); ScriptVersions mismatch; collection API payload errors.

---

## Path 4 — Global Scryfall spawner (not full GUI importer)

**Location:** Global `LuaScript`.

1. Builds `https://api.scryfall.com/cards/search?…` or `cards/named?fuzzy=…`.
2. `WebRequest.get(requestUrl, …)` → `objectProccessor` / `getDeck`.
3. Global also checks `obj.getName() == "MTG Importer"` for object interaction.

Used for table-integrated spawn flows (search UI in Global XmlUI panels), parallel to object importers.

---

## Recommended debug order (M4+)

When Dan reproduces “import broken”:

1. Note **which object** was clicked (rikrassen tile vs Card Importer 4.5 vs DX).
2. Check TTS permission toasts for that host.
3. Only then patch that strand (Option **D**) — do not assume one importer owns all failures.

See [ANALYSIS.md](ANALYSIS.md) defect table and [ARCHITECTURE.md](ARCHITECTURE.md) layer C.
