# M2 analysis — Wrexz composite inventory

**Source:** local gitignored `refs/workshop/3525366816.json`  
**SHA-256:** `B7728FF2405ADF8C9C54400D3868ABD94190B9FEBABFDAFDBD473D1DE3890E89` (see [../refs/workshop/MANIFEST.md](../refs/workshop/MANIFEST.md))  
**Analyzed:** 2026-12-16 (America/Chicago)  
**Labels:** static parse of Workshop JSON = `verified` (file contents); Workshop comments = `community report`; in-game behavior = still `needs in-game test`

Wrexz is the **behavioral/target** product and a **multi-source composite** ([DECISIONS.md](DECISIONS.md) D007, [REFERENCES.md](REFERENCES.md)). This doc inventories what is actually inside the save.

## Save metadata

| Field | Value |
|-------|-------|
| SaveName | MTG EDH 4 Players |
| WorkshopID | `3525366816` |
| VersionNumber | `v14.2.1` |
| GameMode | MTG EDH 4-player (π) |
| Table / Sky | Custom table + Regal sky (Steam UGC URLs) |
| Top-level `ObjectStates` | **254** |
| Objects with Lua and/or XmlUI | **113** |
| Global `LuaScript` | **92,937** bytes |
| Global `XmlUI` | **13,963** bytes (5 Panels, search/type UI, etc.) |
| `CustomUIAssets` | 25 |
| `SnapPoints` | 24 |
| Contained objects (nested walk) | ~tens of thousands of cards inside bags (Kirby alone ≈ 16k Card entries) |

## Script size leaders (object Lua)

| Bytes | GUID | Nickname (abbrev.) | Strand |
|------:|------|--------------------|--------|
| 119,201 | `b93b40` | TyrantNomad's Easy Modules Unified | Encoder / Tyrant modules (+ pulls Amuzet/Jophire URLs) |
| 62,611 | `e83081` | Card Importer 4.5 | Amuzet-style Scryfall/Moxfield importer |
| 51,649 | `80c03d` | MTG Importer DX | DXHHH101 importer (GitHub live-update) |
| 45,687 | `02e062` | Encoder | Jophire/Tipsy Hobbit Encoder core |
| 32,540 | `ddf5de` / `222541` | rikrassen MTG Deck/Draft/Cube Importer | rikrassen remote GUI (×2 tiles) |
| 24,219 | `ae12d3` | πKeywords | Table tooling |
| 16,254 | `ad044a` | Morphin' Time | DXHHH101 morph |
| 92,937 | *(Global)* | Global script | Table ops + Scryfall spawn helpers |

## Component inventory by lineage strand

| Strand | Evidence in JSON | Key GUIDs / notes |
|--------|------------------|-------------------|
| **Oops / table core** | Global Lua (Cascade/Scry/Mill/hotkeys), Global XmlUI search panels, π-prefixed tools, GameMode “π” | Global; `c369d7` πMenu; `de4346` πScry; etc. Workshop link to `2296042369` appears in object scripts |
| **rikrassen importer** | Custom tiles; `BaseURL = https://importer.rikrassen.xyz`; static assets `importer-static.rikrassen.xyz`; bundled Lua modules (`modal`,`api`,`utils`) | `ddf5de`, `222541` (duplicate tiles) |
| **Amuzet Card Importer 4.5** | Large object script; `api.scryfall.com`, `api.moxfield.com` | `e83081` |
| **DXHHH101 MTG Importer / Deck Loader** | GitHub raw `DXHHH101/TabletopSimulatorScripts`; Scryfall collection API | `80c03d`, mats `5aebeb` / `3ede22` |
| **Deck Lister** | Smaller Amuzet-related helper | `5006a4` |
| **Encoder (Jophire / Tipsy Hobbit)** | Object “Encoder”; raw GitHub Encoder Core + modules | `02e062` + color/phasing addons |
| **TyrantNomad Easy Modules** | Largest single object script; references Encoder + Amuzet Importer URLs | `b93b40` |
| **Morph (DXHHH101)** | “Morphin' Time” | `ad044a` |
| **Sticker Encoder** | “Sticker Encoder” | `c5ea55` (aligns with zachstover credit on Oops page) |
| **Kirby / precons** | Bag nickname **`Commander Kriby`** (spelling in file); 161 nested precon bags; ~154 Decks / ~16,102 Card entries nested | GUID `8b870b` — **bulk of file size** |
| **Life / commander UX** | Life Tracker ×4; Commander Damage tokens; Commander Zones | Multiple GUIDs |
| **Planechase / dungeons / ring** | Scripted specialty cards | Various |

**Inference:** Wrexz did not replace Oops’s importer story with a single tool — the save carries **several** importer implementations plus Kirby bulk.

## External URLs / APIs (static)

| Endpoint / host | Role | Where |
|-----------------|------|-------|
| `https://importer.rikrassen.xyz` | PROD importer API | rikrassen tiles |
| `https://importer-static.rikrassen.xyz` | Static assets / remote `importer.lua` | rikrassen version check |
| `https://importer-staging.rikrassen.xyz` | Staging (commented env) | rikrassen |
| `https://api.scryfall.com/...` | Card search/named/collection | Global + Amuzet + DX importers |
| `http://api.scryfall.com/...` | Legacy http Scryfall | Amuzet importer |
| `https://api.moxfield.com/v2/decks/all/` | Deck fetch | Amuzet importer |
| `raw.githubusercontent.com/Jophire/.../Encoder` | Encoder core/modules | Encoder object |
| `raw.githubusercontent.com/TyrantNomad/TTS-MTG-Modules/...` | Unified modules | Easy Modules |
| `raw.githubusercontent.com/Amuzet/.../Importer.lua` | Amuzet importer source ref | Easy Modules |
| `raw.githubusercontent.com/DXHHH101/TabletopSimulatorScripts/...` | DX importer + ScriptVersions | DX importer/mats |
| Steam UGC / Workshop IDs | Assets; links to Oops `2296042369`, Encoder workshop, etc. | Various |

These hosts are why TTS 2.0 **permission prompts** for network/GitHub/Scryfall are plausible (`community report` + `verified` URL presence).

## Global script role (summary)

- Table automation: Cascade, Scry, Mill, ramp helpers, zone/deck utilities (`verified` function names).
- Scryfall-oriented spawn path: builds `api.scryfall.com` URLs and uses `WebRequest.get` → `objectProccessor` / `getDeck` (`verified`).
- References an object named `"MTG Importer"` by `getName()` (`verified`) — coordination with object scripts, not the sole import UI.

## Kirby / precon hotspot

| Fact | Label |
|------|-------|
| Top-level bag GUID `8b870b`, nickname **Commander Kriby** | `verified` |
| 161 child bags named like official precon titles (Heavenly Inferno, Mirror Mastery, …) | `verified` |
| Nested ≈ 154 Decks, ≈ 16,102 Cards | `verified` (count walk) |
| No Lua on the outer Kirby bag itself | `verified` |
| Explains ~10× Workshop size vs Oops | `inference` (matches Wrexz description) |

## Community defects → hypothesized code paths

| Hypothesis (`community report`) | Likely code path (`verified` static tie) |
|---------------------------------|------------------------------------------|
| Deck importer broken / UI text missing | rikrassen remote GUI (`importer.rikrassen.xyz` + asset fetch) and/or Amuzet/DX Scryfall importers — **multiple** candidates |
| Kirby needs update for “new security” | Bag `8b870b` content + any scripts that spawn from nested decks; security may mean TTS 2.0 perms around assets/network |
| Scryfall/import slows servers | Global + Amuzet + DX `WebRequest` fan-out to Scryfall; rikrassen POST API |
| TTS 2.0 permission popups (GitHub/Scryfall) | Encoder/DX/Amuzet **raw.githubusercontent.com** + Scryfall/rikrassen HTTPS |
| Cascade for X bugs | Global `cardCascade` / `deckCascade` (and related) — Oops comments; present in Global |

None of the above are in-game `verified` failures on Dan’s machine yet.

## Oops compare

**Blocked:** `refs/workshop/2296042369.json` not present. See [DIFF_OOPS_VS_WREXZ.md](DIFF_OOPS_VS_WREXZ.md). Inventory proceeds on Wrexz alone.

## Related docs

- [ARCHITECTURE.md](ARCHITECTURE.md) — structural view + gate
- [DECK_IMPORT_PATH.md](DECK_IMPORT_PATH.md) — import execution trace
- [M3_HANDOFF.md](M3_HANDOFF.md) — next workflow milestone
