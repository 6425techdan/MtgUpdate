# References

Primary links for Project Magic / MtgUpdate. Prefer official TTS docs and Workshop pages over secondary blogs.

## Lineage stance

**Wrexz (`3525366816`) is the desired end-state product** (behavioral / target baseline). It is **not** a clean single-repo fork. Both Workshop descriptions credit other projects they incorporated. M2+ work is **reverse engineering a multi-source composite** (Oops base, rikrassen importer, Kirby/precons, Encoder/modules, room/assets, etc.). See [DECISIONS.md](DECISIONS.md) D007 and the attribution register below.

Redistribution / permission status for incorporated pieces is **`unknown`** unless separately verified. Do not assume OSS rights from Workshop presence alone.

## Workshop baselines

| Item | URL |
|------|-----|
| Wrexz — MTG EDH 4 Players (`3525366816`) | https://steamcommunity.com/sharedfiles/filedetails/?id=3525366816 |
| Oops — MTG 4 player table - scripted (`2296042369`) | https://steamcommunity.com/sharedfiles/filedetails/?id=2296042369 |

## Attribution / incorporated projects register

Sources: Workshop descriptions (`verified` fetch 2026-12-16), discovery assessment, and **M2 static inventory** of Wrexz JSON ([ANALYSIS.md](ANALYSIS.md)).

### From Wrexz description (`3525366816`)

| Credited / incorporated | Role in composite | Redistribution / permission |
|-------------------------|-------------------|------------------------------|
| Oops I Baked a Pie — MTG 4 player table (`2296042369`) | Stated base: “Reupload Of Oops… with added Kirby…” | `unknown` (no clear OSS license; `observed` via related project notices) |
| Kirby (commander precon content) | Bundled precons; major size delta vs Oops | `unknown` (origin/author of Kirby pack not spelled out on Wrexz page) |

### M2 JSON mapping (Wrexz file evidence)

| Strand | In-save evidence | Redistribution / permission |
|--------|------------------|------------------------------|
| Kirby / “Commander Kriby” bag `8b870b` | 161 precon bags; ~16k nested cards (`verified`) | `unknown` |
| rikrassen importer | GUIDs `ddf5de`/`222541`; hosts `importer.rikrassen.xyz` / `importer-static.rikrassen.xyz` | `unknown` |
| Amuzet Card Importer 4.5 | GUID `e83081`; Scryfall + Moxfield APIs | `unknown` |
| DXHHH101 MTG Importer (+ deck mats) | GUID `80c03d` (+ `5aebeb`/`3ede22`); GitHub `DXHHH101/TabletopSimulatorScripts` | `unknown` |
| DXHHH101 morph | “Morphin' Time” `ad044a` | `unknown` |
| Jophire / Tipsy Hobbit Encoder | GUID `02e062`; raw GitHub Encoder Core | `unknown` |
| TyrantNomad Easy Modules Unified | GUID `b93b40` (largest object script) | `unknown` |
| Sticker Encoder | GUID `c5ea55` (likely zachstover lineage) | `unknown` |
| Global Oops-style table script | 92,937 B Global Lua + XmlUI search panels | `unknown` |

Wrexz page does **not** re-list the Oops kudos chain; M2 shows those strands (and **extra** importers) embedded in the composite (`verified`).

### From Oops description (`2296042369`) — kudos / incorporated

| Credited / incorporated | Role (per author) | Redistribution / permission |
|-------------------------|-------------------|------------------------------|
| rikrassen — GUI importer | Deck/cube/draft importer (author: not Oops’s scripts; limited support) | `unknown` |
| Anile8er — table | Design starting point; Oops added scripting | `unknown` |
| Tyrant — Easy Modules for MtG Encoder | Major Encoder stack component | `unknown` |
| Tipsy Hobbit — Encoder | Major Encoder stack component | `unknown` |
| zachstover — sticker module | Stickers | `unknown` |
| DXHHH101 — morph module | Morph | `unknown` |
| ulia — room | Background / room that grounds the table | `unknown` |
| Amuzet / Izzet / schoob — tables | Further inspiration, assets, ideas | `unknown` |
| Wizards of the Coast | Fan Content Policy disclaimer (card IP) | Fan-content constraints apply; not a code license |
| TeamDman guide (linked “text guide”) | Player how-to — **not** table source | N/A for Lua/JSON provenance |

Oops also states components/scripts were pulled from “a bunch of other tables and mods” beyond the named list (`verified` description text). M2 reduced unknowns for **named** hotspots; unnamed strands may remain.

### Related public repos (patterns only — not drop-in Wrexz)

| Project | URL | Relevance |
|---------|-----|-----------|
| klrmngr/mtg-edh-4player | https://github.com/klrmngr/mtg-edh-4player | Modular Lua; χ fork of Oops lineage (`observed`) |
| EggsLeggs/riftbound-tcg-tts | https://github.com/EggsLeggs/riftbound-tcg-tts | extract/inject; notes unclear OSS on original (`observed`) |
| Amuzet/Tabletop-Simulator-Scripts | https://github.com/Amuzet/Tabletop-Simulator-Scripts | Related Magic importer scripts (`observed`); URL referenced in-save |
| Jophire Encoder (raw) | https://github.com/Jophire/Tabletop-Simulator-Workshop-Items | Encoder Core URLs in-save (`verified`) |
| TyrantNomad TTS-MTG-Modules | https://github.com/TyrantNomad/TTS-MTG-Modules | unifiedModules.lua referenced in-save (`verified`) |
| DXHHH101 TabletopSimulatorScripts | https://github.com/DXHHH101/TabletopSimulatorScripts | MTGImporter + morph update URLs in-save (`verified`) |
| rikrassen importer (hosted) | https://importer.rikrassen.xyz | PROD API used by GUIDs `ddf5de`/`222541` (`verified`) |

## Player guide (not source)

| Item | URL | Note |
|------|-----|------|
| TeamDman MTG TTS guide | https://github.com/TeamDman/Guides/blob/master/MTG/TabletopSimulator.md | How-to-play; linked from Oops page |
| Raw markdown | https://raw.githubusercontent.com/TeamDman/Guides/master/MTG/TabletopSimulator.md | Same content |

## Tabletop Simulator (official)

| Topic | URL |
|-------|-----|
| API home | https://api.tabletopsimulator.com/ |
| External Editor API | https://api.tabletopsimulator.com/externaleditorapi/ |
| Knowledge Base | https://kb.tabletopsimulator.com/ |
| Steam Workshop (KB) | https://kb.tabletopsimulator.com/custom-content/steam-workshop/ |
| Importing Mods (KB) | https://kb.tabletopsimulator.com/custom-content/importing-mods/ |

## This repository

| Item | URL |
|------|-----|
| GitHub | https://github.com/6425techdan/MtgUpdate |

## Community tooling (optional, later)

| Tool | Note |
|------|------|
| VS Code extension `rolandostar.tabletopsimulator-lua` | Community External Editor client (`observed`) |
| Official Atom plugin | Documented legacy path (`verified` via TTS docs) |
