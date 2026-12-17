# Workspace (isolated editable save)

Development copies of the table save. **Never edit** `Mods\Workshop\3525366816.json` in place.

## Local file (gitignored)

| Field | Value |
|-------|-------|
| Path | `workspace/TS_Save_MtgUpdate_Dev.json` |
| Origin | Byte-identical copy of `refs/workshop/3525366816.json` at M1 capture |
| SHA-256 | `B7728FF2405ADF8C9C54400D3868ABD94190B9FEBABFDAFDBD473D1DE3890E89` |
| Git | Ignored (`workspace/*.json`) |

## TTS Saves copy (outside repo)

Also copied (no overwrite of existing numbered saves) to:

`C:\Users\Danlake\Documents\My Games\Tabletop Simulator\Saves\TS_Save_MtgUpdate_Dev.json`

TTS may not list this file in the Games UI until you **Save As** from inside the game or the save index refreshes. Prefer: load Workshop or this save → **Save As** with a clear name → point future edits at that save only.

## Load steps (smoke)

1. Confirm Workshop subscription file still present and unchanged (hash in [../refs/workshop/MANIFEST.md](../refs/workshop/MANIFEST.md)).
2. In TTS: Games → **Saved Games** (or Workshop) → open the isolated save / Wrexz table.
3. Accept any TTS 2.0 permission prompts if they appear (`community report`).
4. Smoke checklist: four seats; open importer UI; try one Kirby precon path; draw/untap (or equivalent controls).
5. Record results in [../docs/BASELINE_BEHAVIOR.md](../docs/BASELINE_BEHAVIOR.md).

In-game verification requires Dan/local TTS (`needs in-game test`). Agents cannot complete smoke passes from cloud alone.
