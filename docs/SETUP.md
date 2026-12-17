# Setup — local Workshop files (Windows)

For engineers new to TTS/Workshop. Prefer PowerShell. Do not edit subscribed Workshop files in place.

Related: [`WORKSHOP.md`](WORKSHOP.md) · [`PROJECT_STATE.md`](../PROJECT_STATE.md) · [`ROADMAP.md`](ROADMAP.md)

---

## 1. Install prerequisites

1. Install [Steam](https://store.steampowered.com/) and [Tabletop Simulator](https://store.steampowered.com/app/286160/).
2. Confirm you can launch TTS and create/join a single-player game.
3. Clone this repo somewhere convenient (example: `C:\src\MtgUpdate`).

---

## 2. Subscribe and download the baseline table

1. In Steam/TTS, subscribe to **[MTG EDH 4 Players](https://steamcommunity.com/sharedfiles/filedetails/?id=3525366816)** (Workshop ID `3525366816`).
2. Optional for later diffs: subscribe to **[MTG 4 player table - scripted](https://steamcommunity.com/sharedfiles/filedetails/?id=2296042369)** (`2296042369`).
3. In TTS, open the subscribed table once (Games → Workshop / Mods) so Steam downloads assets and writes the Workshop JSON.
4. Note TTS version from the game UI if visible (helpful for [`REFERENCES.md`](REFERENCES.md)).

---

## 3. Locate Workshop JSON on disk

TTS commonly stores Workshop items here:

```text
%USERPROFILE%\Documents\My Games\Tabletop Simulator\Mods\Workshop\
```

If that folder is missing, check OneDrive redirection:

```text
%USERPROFILE%\OneDrive\Documents\My Games\Tabletop Simulator\Mods\Workshop\
```

Expected file: `3525366816.json` (optional: `2296042369.json`).

### PowerShell — find and report path + size

```powershell
$candidates = @(
  "$env:USERPROFILE\Documents\My Games\Tabletop Simulator\Mods\Workshop",
  "$env:USERPROFILE\OneDrive\Documents\My Games\Tabletop Simulator\Mods\Workshop"
)

Get-ChildItem -Path $candidates -Filter '3525366816.json' -ErrorAction SilentlyContinue |
  Select-Object FullName, Length, LastWriteTime
```

**Expected result:** one row with `FullName` and `Length` (bytes). Wrexz is large on the order of ~23 MB (`observed` from Workshop page); exact size will vary.

If nothing is returned: re-open the table once in TTS, wait for downloads, re-run. Confirm Steam library / TTS install completed.

---

## 4. What to send back (unblocks M1)

Reply with:

1. Full path to `3525366816.json`
2. File size (bytes or MB)
3. Optional: TTS version string
4. Optional: path to `2296042369.json` if present

No repository edits required for this step.

---

## 5. After path confirmation (M1 — do not skip)

1. Copy immutable snapshots into `refs/workshop/` (preserve originals; record hashes in [`../refs/NOTES.md`](../refs/NOTES.md)).
2. Create an **isolated** development save (TTS Save As, or copy JSON into `workspace/`) — never overwrite the subscription file.
3. Load the isolated save; smoke-test seats, importer UI, one Kirby precon, draw/untap.
4. Document behavior and visible errors in `docs/BASELINE_BEHAVIOR.md` (created during M1).
5. Confirm the original subscription still loads unchanged.

Hash example (PowerShell):

```powershell
Get-FileHash -Algorithm SHA256 -Path 'C:\path\to\3525366816.json'
```

---

## 6. Saves vs Workshop

| Location | Role |
|----------|------|
| `Mods\Workshop\{id}.json` | Subscribed Workshop content — treat as read-only |
| `Saves\TS_Save_*.json` | Local saves — use Save As for isolated dev copies |

Import/export paths are documented by Berserk Games: [Importing Mods](https://kb.tabletopsimulator.com/custom-content/importing-mods/), [Steam Workshop](https://kb.tabletopsimulator.com/custom-content/steam-workshop/).

---

## Recovery

- If a bad edit lands in `workspace/`: restore from `refs/workshop/` snapshot.
- If the subscription file was edited by mistake: unsubscribe/resubscribe or verify Steam file integrity / re-download Workshop item, then recopy refs if needed.
