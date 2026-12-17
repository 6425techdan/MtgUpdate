# Reference snapshot provenance

Immutable Workshop JSON snapshots belong in `refs/workshop/`. Do not edit them in place. Develop on copies under `workspace/` (M1+).

Related: [`../docs/SETUP.md`](../docs/SETUP.md) · [`../docs/REFERENCES.md`](../docs/REFERENCES.md)

---

## Expected files

| File | Source Workshop ID | Role |
|------|--------------------|------|
| `workshop/3525366816.json` | Wrexz — MTG EDH 4 Players | Behavioral baseline snapshot |
| `workshop/2296042369.json` | Oops — MTG 4 player table - scripted | Upstream diff reference |

Status: **3525366816 copied into `refs/workshop/`** (JSON + PNG). Optional `2296042369` still missing on disk.

---

## Capture log

### 3525366816.json

| Field | Value |
|-------|-------|
| Subscribe / capture date | Located 2026-12-16 (America/Chicago); LastWriteTime 2026-12-16 17:25:02 |
| Source path on disk | `C:\Users\Danlake\Documents\My Games\Tabletop Simulator\Mods\Workshop\3525366816.json` |
| TTS version | Save `VersionNumber` field `v14.2.1`; local autosaves show `v20.0.6` |
| File size (bytes) | 45,178,659 |
| SHA-256 | `B7728FF2405ADF8C9C54400D3868ABD94190B9FEBABFDAFDBD473D1DE3890E89` |
| Thumbnail | `3525366816.png` — 124,701 B; SHA-256 `FE6CC4230A09DAADFD2EEEF6183B1C8F5853EB926AC90B9E36779C292AE8667F` |
| Header | SaveName=`MTG EDH 4 Players`; GameMode=`MTG EDH 4-player (π)`; EpochTime=`1777939742` |
| Copied by | Danlake agent → `refs/workshop/` on 2026-12-16 18:22 (America/Chicago); SHA-256 verified match |
| Notes | Documents path is local (not OneDrive). Do not edit subscription file in place. JSON tracked via Git LFS (`refs/workshop/*.json`). |

### 2296042369.json

| Field | Value |
|-------|-------|
| Subscribe / capture date | Not present on Danlake as of 2026-12-16 |
| Source path on disk | — |
| TTS version | — |
| File size (bytes) | — |
| SHA-256 | — |
| Copied by | — |
| Notes | Subscribe + open once to materialize |

---

## Hash command (PowerShell)

```powershell
Get-FileHash -Algorithm SHA256 -Path .\refs\workshop\3525366816.json
```
