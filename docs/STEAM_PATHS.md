# Steam / TTS Windows path map

Verified on Danlake (America/Chicago) 2026-12-16 unless labeled otherwise.  
OneDrive Documents twin was **not** present for TTS on this host.

## TTS user content root

| Role | Path | Status |
|------|------|--------|
| Primary TTS root | `C:\Users\Danlake\Documents\My Games\Tabletop Simulator\` | `verified` |
| OneDrive twin | `C:\Users\Danlake\OneDrive\Documents\My Games\Tabletop Simulator\` | **absent** (`verified`) |
| Workshop JSON | `…\Mods\Workshop\{id}.json` | `verified` (Wrexz `3525366816.json` present) |
| Workshop media | `…\Mods\Images`, `Models`, `Assetbundles`, … | `verified` |
| Saves | `…\Saves\TS_Save_*.json` | `verified` |
| Cloud | `…\Cloud\` | present; not used by this workflow |
| Scripting (External Editor) | `…\Mods\Scripting\` | folder present; live editor optional |

## Steam libraries (from `libraryfolders.vdf`)

Steam client: `C:\Program Files\Steam` (`verified`).

| Library path | Notes |
|--------------|-------|
| `C:\Program Files\Steam` | Default library |
| `G:\SteamLibrary` | **TTS install** (`appid 286160`) — `G:\SteamLibrary\steamapps\common\Tabletop Simulator` (`verified`) |
| `F:\SteamLibrary` | Additional library |
| `D:\Program files` | Additional library (path as recorded by Steam) |
| `H:\SteamLibrary` | Additional library |
| `D:\SteamLibrary` | Exists on disk but **not** in `libraryfolders.vdf` apps list for TTS |

## Baseline IDs on disk

| Item | Path |
|------|------|
| Wrexz subscription | `C:\Users\Danlake\Documents\My Games\Tabletop Simulator\Mods\Workshop\3525366816.json` |
| Repo immutable ref | `C:\Users\Danlake\mtgdan\MtgUpdate\refs\workshop\3525366816.json` |
| Dev workspace inject | `C:\Users\Danlake\mtgdan\MtgUpdate\workspace\TS_Save_MtgUpdate_Dev.json` |
| Dev Saves copy | `C:\Users\Danlake\Documents\My Games\Tabletop Simulator\Saves\TS_Save_MtgUpdate_Dev.json` |
| Oops `2296042369` | **Missing** under Workshop locally |

Subscription SHA-256 (ref / MANIFEST): `B7728FF2405ADF8C9C54400D3868ABD94190B9FEBABFDAFDBD473D1DE3890E89`.

## TTS External Editor API (reference)

- Editor listens: `localhost:39998`
- TTS listens: `localhost:39999`
- Docs: [External Editor API](https://api.tabletopsimulator.com/externaleditorapi/)

File extract/inject under `src/` remains the git source of truth ([DEVELOPMENT_WORKFLOW.md](DEVELOPMENT_WORKFLOW.md)).

## Official KB

- [Steam Workshop](https://kb.tabletopsimulator.com/custom-content/steam-workshop/)
- [Importing Mods](https://kb.tabletopsimulator.com/custom-content/importing-mods/)

Upload is **in-game only** (UPLOAD → Workshop Upload). Repo files alone cannot publish.
