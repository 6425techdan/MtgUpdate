# Workshop packaging layout

How repo artifacts relate to Steam / TTS paths, and how to stage a **Dan-owned** loadable save without touching the Wrexz subscription file.

## Pipeline (repo → TTS → optional Upload)

```text
refs/workshop/3525366816.json     immutable Wrexz snapshot (gitignored)
        +
src/                              edited Lua / XmlUI (git)
        │
        ▼  python tools/tts_roundtrip.py inject
workspace/TS_Save_MtgUpdate_Dev.json   injected working save (gitignored)
        │
        ▼  workshop/Stage-DevSave.ps1  (or Copy-Item)
Documents\…\Saves\TS_Save_MtgUpdate_Dev.json
        │
        ▼  TTS → Games → Saved Games → load
In-game QA
        │
        ▼  (M6 only, explicit Dan auth) UPLOAD → Workshop Upload
Dan-owned Workshop item  (NEW id — never overwrite 3525366816)
```

Agents must **not** publish. See [../docs/PUBLISHING.md](../docs/PUBLISHING.md).

## Directory roles

| Path | Role |
|------|------|
| `refs/workshop/{id}.json` | Immutable provenance snapshot |
| `src/` | Editable scripts extracted from the ref |
| `workspace/*.json` | Inject outputs / round-trip scratch (gitignored) |
| `workshop/` | Path config + staging helpers (this folder) |
| `workshop/staging/` | Optional local copies for a future independent item (gitignored JSON) |
| TTS `Saves\` | What TTS lists under Saved Games |
| TTS `Mods\Workshop\{id}.json` | Steam subscription — **read-only** |

## Distinct staging name / ID policy

- Dev save name: `TS_Save_MtgUpdate_Dev.json` (Saves only).
- Never write into `Mods\Workshop\3525366816.json`.
- Optional Workshop staging uses a **placeholder filename** under `workshop/staging/` (e.g. `MtgUpdate_Independent_Candidate.json`) — not a real Steam ID until Dan uploads and records the new ID in `PROJECT_STATE.md`.
- `Stage-WorkshopCandidate.ps1` copies into `workshop/staging/` only; it does **not** drop files into `Mods\Workshop\`.

## Helpers

| Script | Purpose |
|--------|---------|
| [paths.ps1](paths.ps1) | Resolves TTS / Steam / repo paths on this machine |
| [Stage-DevSave.ps1](Stage-DevSave.ps1) | Inject (optional) → copy workspace → `Saves\` |
| [Stage-WorkshopCandidate.ps1](Stage-WorkshopCandidate.ps1) | Copy injected save → `workshop/staging/` under a non-subscription name |
| [Verify-SubscriptionIntact.ps1](Verify-SubscriptionIntact.ps1) | SHA-256 check vs `refs/workshop/MANIFEST.md` |

## Path map

See [../docs/STEAM_PATHS.md](../docs/STEAM_PATHS.md) for the verified Windows path map.
