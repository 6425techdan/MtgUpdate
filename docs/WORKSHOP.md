# Workshop and local TTS files

Practices for working with Steam Workshop tables without destroying the subscription copy. Agent rules: [../AGENTS.md](../AGENTS.md).

## Baseline IDs

| Role | Title | Workshop ID |
|------|-------|-------------|
| Behavioral baseline | Wrexz — MTG EDH 4 Players | [`3525366816`](https://steamcommunity.com/sharedfiles/filedetails/?id=3525366816) |
| Upstream context | Oops — MTG 4 player table - scripted | [`2296042369`](https://steamcommunity.com/sharedfiles/filedetails/?id=2296042369) |

Wrexz is described as a reupload of the Oops table **with Kirby containing every commander precon**. File size is much larger (~23 MB vs ~2.3 MB) — consistent with bundled precon content (`verified` / `inference`).

## Subscribe and first load

1. In Steam, subscribe to the Workshop item(s).
2. Launch Tabletop Simulator and open the table once so Steam downloads assets and the Workshop JSON lands locally.
3. Note the TTS version from the game UI (record in [../PROJECT_STATE.md](../PROJECT_STATE.md)).

## Where files live (Windows)

TTS content typically sits under:

```text
%USERPROFILE%\Documents\My Games\Tabletop Simulator\
```

If Documents is redirected to OneDrive, check:

```text
%USERPROFILE%\OneDrive\Documents\My Games\Tabletop Simulator\
```

| Kind | Relative path | Notes |
|------|---------------|-------|
| Workshop items | `Mods\Workshop\{id}.json` | Common naming; confirm on disk (`community report` consensus) |
| Workshop media | `Mods\Images`, `Mods\Models`, … | Downloaded assets |
| Saves | `Saves\TS_Save_*.json` (numbered) | Use Save As for an editable workspace |

Official KB: [Importing Mods](https://kb.tabletopsimulator.com/custom-content/importing-mods/), [Steam Workshop](https://kb.tabletopsimulator.com/custom-content/steam-workshop/).  
Verified Danlake path map: [STEAM_PATHS.md](STEAM_PATHS.md). Staging helpers: [../workshop/README.md](../workshop/README.md).

## Safe edit policy

1. **Never** open `Mods\Workshop\3525366816.json` as the long-term edit target.
2. Copy the Workshop JSON into this repo as `refs/workshop/3525366816.json` (immutable reference).
3. In TTS, **Save As** (or copy) to an isolated workspace save; point development at that file (later: `workspace/`).
4. After edits, verify the original Workshop subscription still loads unchanged.

## Scripts inside JSON

TTS stores Global and Object Lua as plain text **inside** the save/Workshop `.json`. There is no separate official full-table git for Oops or Wrexz (`observed` search negative).

External Editor API (for later M3): editor listens on `localhost:39998`, TTS on `39999` — see [External Editor API](https://api.tabletopsimulator.com/externaleditorapi/).

## Updating someone else’s Workshop item

You cannot “push” fixes into Wrexz or Oops. Independent release means **your** Workshop upload with credits — see [PUBLISHING.md](PUBLISHING.md).

## TeamDman link

The “text guide” on the Oops Workshop page points at [TeamDman/Guides … TabletopSimulator.md](https://github.com/TeamDman/Guides/blob/master/MTG/TabletopSimulator.md). That document is a **how-to-play** guide, not Lua/JSON source (`verified`).
