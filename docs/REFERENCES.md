# References and evidence register

Capture dates in America/Chicago unless noted. Update hashes when snapshots land in `refs/workshop/`.

Claim labels: see [`../AGENTS.md`](../AGENTS.md).

---

## Workshop items

| Role | Title | Author | ID | URL | Page size (approx) | Notes | Label |
|------|-------|--------|----|-----|--------------------|-------|-------|
| Upstream reference | MTG 4 player table - scripted | Oops I Baked a Pie | `2296042369` | [Steam](https://steamcommunity.com/sharedfiles/filedetails/?id=2296042369) | ~2.3 MB | Posted ~2020; features Cascade/Reveal/Fetch, importer (rikrassen), Encoder credits | `verified` / `observed` |
| Behavioral baseline | MTG EDH 4 Players | Wrexz | `3525366816` | [Steam](https://steamcommunity.com/sharedfiles/filedetails/?id=3525366816) | ~23 MB | Reupload of Oops + Kirby with commander precons | `verified` |

### Local snapshot capture

| File | Captured | TTS / save version | SHA-256 | Path in repo | Label |
|------|----------|--------------------|---------|--------------|-------|
| `3525366816.json` | Located 2026-12-16 on Danlake; **repo copy pending** | save `v14.2.1` (autosaves `v20.0.6`) | `B7728FF2405ADF8C9C54400D3868ABD94190B9FEBABFDAFDBD473D1DE3890E89` | `refs/workshop/3525366816.json` (pending) | `verified` on disk |
| `3525366816.png` | Same | — | `FE6CC4230A09DAADFD2EEEF6183B1C8F5853EB926AC90B9E36779C292AE8667F` | `refs/workshop/3525366816.png` (pending) | `verified` on disk |
| `2296042369.json` | Not on machine | — | — | `refs/workshop/2296042369.json` | `verified` absent |

**Source path (Wrexz):** `C:\Users\Danlake\Documents\My Games\Tabletop Simulator\Mods\Workshop\3525366816.json` (45,178,659 bytes).

Provenance narrative: [`../refs/NOTES.md`](../refs/NOTES.md).

---

## Official documentation

| Resource | URL | Use | Label |
|----------|-----|-----|-------|
| TTS API | https://api.tabletopsimulator.com/ | Lua API, scripting model | `verified` |
| External Editor API | https://api.tabletopsimulator.com/externaleditorapi/ | Ports 39998/39999; Get Scripts / Save & Play | `verified` |
| Knowledge Base | https://kb.tabletopsimulator.com/ | Operator docs | `verified` |
| Steam Workshop KB | https://kb.tabletopsimulator.com/custom-content/steam-workshop/ | Subscribe / upload / update | `verified` |
| Importing Mods KB | https://kb.tabletopsimulator.com/custom-content/importing-mods/ | Saves / Mods folder layout | `verified` |

---

## Guides and related repositories

| Resource | URL | Availability | Role | Label |
|----------|-----|--------------|------|-------|
| TeamDman TTS MTG guide | https://github.com/TeamDman/Guides/blob/master/MTG/TabletopSimulator.md | Public | Player how-to — **not** table source | `verified` |
| klrmngr/mtg-edh-4player | https://github.com/klrmngr/mtg-edh-4player | Public | χ fork patterns: modular Lua, push tooling | `observed` |
| EggsLeggs/riftbound-tcg-tts | https://github.com/EggsLeggs/riftbound-tcg-tts | Public | extract/inject patterns; notes original has no stated OSS license | `observed` |
| Amuzet/Tabletop-Simulator-Scripts | https://github.com/Amuzet/Tabletop-Simulator-Scripts | Public | Related Magic importer scripts / history | `observed` |

---

## Community reports (not yet reproduced here)

| Topic | Source | Label |
|-------|--------|-------|
| Deck importer broken on Wrexz | Workshop comments | `community report` |
| Kirby needs update for “new security” | Workshop comments | `community report` |
| TTS 2.0 permission prompts; Cascade/X; Scryfall popups | Oops page comments / lineage | `community report` |

---

## Attribution / permission status

| Item | Status |
|------|--------|
| Oops table components & credits | Named on Workshop page; redistribution rights **unclear** |
| Wrexz derivative + Kirby content | Derivative of Oops lineage; rights **unclear** |
| Third-party scripts (Encoder, rikrassen importer, assets) | Per-component review required before public republish |
| This repo’s intent | Document and develop; publish only with explicit authorization after review |

See [`../NOTICE`](../NOTICE).

---

## Discovery record

Full M0 assessment (2026-12-16): [`m0-discovery-assessment.md`](m0-discovery-assessment.md).
