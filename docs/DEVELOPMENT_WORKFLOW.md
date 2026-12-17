# Development workflow (M3)

Edit TTS table scripts via **extract → edit → reinject**, not by hand-editing the 43 MB Workshop JSON and never by editing the Steam subscription file.

## Layout

| Path | Role |
|------|------|
| `refs/workshop/3525366816.json` | Immutable snapshot (gitignored) — restore source |
| `refs/workshop/MANIFEST.md` | Tracked hashes / capture notes |
| `src/global/LuaScript.lua` | Extracted Global Lua |
| `src/global/XmlUI.xml` | Extracted Global XmlUI |
| `src/objects/<id>/` | Per-node `LuaScript.lua`, optional `XmlUI.xml`, `meta.json` |
| `src/manifest.json` | Path tokens + SHA-256 for every extracted node |
| `workspace/*.json` | Working saves / roundtrip outputs (gitignored) |
| `workshop/` | Path config + Stage-DevSave / staging helpers (no Steam publish) |
| `tools/tts_roundtrip.py` | Extract / inject / verify |
| `tools/test_static_importers.py` | URL / typo scans (no TTS) |

**Identity:** `path_tokens` in `meta.json` / `manifest.json` (e.g. `ObjectStates/12/ContainedObjects/0`). GUIDs are **not** unique inside Kirby bags.

## Commands (PowerShell, repo root)

```powershell
# Extract scripts from immutable ref into src/
python tools/tts_roundtrip.py extract `
  --in refs/workshop/3525366816.json `
  --out src

# After editing files under src/, reinject into a new workspace save
python tools/tts_roundtrip.py inject `
  --in refs/workshop/3525366816.json `
  --src src `
  --out workspace/TS_Save_MtgUpdate_Dev.json

# Prove scripts + parsed tree match (raw file SHA may differ)
python tools/tts_roundtrip.py verify `
  --a refs/workshop/3525366816.json `
  --b workspace/TS_Save_MtgUpdate_Dev.json `
  --report workspace/roundtrip_report.json

# One-shot extract → inject → verify
python tools/tts_roundtrip.py roundtrip `
  --in refs/workshop/3525366816.json `
  --src src `
  --out workspace/roundtrip_out.json `
  --report workspace/roundtrip_report.json
```

Stage into TTS Saves (preferred):

```powershell
.\workshop\Stage-DevSave.ps1          # inject + copy to Saves\TS_Save_MtgUpdate_Dev.json
.\workshop\Verify-SubscriptionIntact.ps1
python tools/test_static_importers.py
```

Or copy manually. Do **not** overwrite `Mods\Workshop\3525366816.json`. Path map: [STEAM_PATHS.md](STEAM_PATHS.md).

## Round-trip guarantees

| Check | Meaning |
|-------|---------|
| `scripts_equal` | Every `LuaScript` / `XmlUI` SHA-256 matches |
| `parsed_trees_equal` | `json.load` trees are deeply equal (all fields, GUIDs, ContainedObjects) |
| `raw_bytes_equal` | Often **false** — TTS formatting vs compact `json.dump` (key order / whitespace). **Benign** if the two checks above pass |

Script files are written/read as **raw UTF-8 bytes** so Windows does not rewrite Lua `\r\n` into `\n\n`.

Evidence from M3: [ROUNDTRIP_EVIDENCE.md](ROUNDTRIP_EVIDENCE.md).

## Recovery

1. Stop editing the broken workspace save.
2. Re-copy from ref:  
   `Copy-Item refs\workshop\3525366816.json workspace\TS_Save_MtgUpdate_Dev.json -Force`
3. Or re-extract + reinject from a known-good `src/` git revision.
4. Confirm subscription hash still matches [../refs/workshop/MANIFEST.md](../refs/workshop/MANIFEST.md).

## External Editor (optional later)

TTS External Editor API (ports 39998/39999) can push live scripts while the game runs. File extract/inject remains the **source of truth** for git. Prefer proving inject → load in TTS before relying on live push.

## What not to do

- Edit `Documents\...\Mods\Workshop\3525366816.json` in place
- `git add -f` the large JSON
- Commit `workspace/roundtrip_out.json`
- Start gameplay “fixes” without a failing verify after inject (M4+)
