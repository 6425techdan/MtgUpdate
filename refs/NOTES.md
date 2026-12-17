# Reference snapshot provenance

Immutable Workshop JSON snapshots belong in `refs/workshop/`. Do not edit them in place. Develop on copies under `workspace/` (M1+).

Related: [`../docs/SETUP.md`](../docs/SETUP.md) · [`../docs/REFERENCES.md`](../docs/REFERENCES.md)

---

## Expected files

| File | Source Workshop ID | Role |
|------|--------------------|------|
| `workshop/3525366816.json` | Wrexz — MTG EDH 4 Players | Behavioral baseline snapshot |
| `workshop/2296042369.json` | Oops — MTG 4 player table - scripted | Upstream diff reference |

Status: **not yet captured** (`needs local files`).

---

## Capture log

Record each snapshot when added:

### 3525366816.json

| Field | Value |
|-------|-------|
| Subscribe / capture date | |
| Source path on disk | |
| TTS version | |
| File size (bytes) | |
| SHA-256 | |
| Copied by | |
| Notes | |

### 2296042369.json

| Field | Value |
|-------|-------|
| Subscribe / capture date | |
| Source path on disk | |
| TTS version | |
| File size (bytes) | |
| SHA-256 | |
| Copied by | |
| Notes | |

---

## Hash command (PowerShell)

```powershell
Get-FileHash -Algorithm SHA256 -Path .\refs\workshop\3525366816.json
```
