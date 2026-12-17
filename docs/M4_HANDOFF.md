# M4 handoff — first verified fix

M3 established extract/inject round trip ([DEVELOPMENT_WORKFLOW.md](DEVELOPMENT_WORKFLOW.md), [ROUNDTRIP_EVIDENCE.md](ROUNDTRIP_EVIDENCE.md)). Do not ship gameplay changes without inject + verify.

## Goal

Fix the highest-impact **reproducible** defect with evidence and a rollback path (restore from `refs/workshop/`).

## Likely first targets (from [ANALYSIS.md](ANALYSIS.md) / [DECK_IMPORT_PATH.md](DECK_IMPORT_PATH.md))

Pick **one** strand after Dan reproduces which UI fails (`needs in-game test`):

| Priority hypothesis | Code locus | Notes |
|---------------------|------------|-------|
| rikrassen importer / TTS 2.0 perms | `src/objects/*_ddf5de_*` or `*_222541_*` | Hosts `importer.rikrassen.xyz` + remote `importer.lua` fetch |
| Amuzet Card Importer 4.5 | object GUID `e83081` | Scryfall + Moxfield |
| DXHHH101 MTG Importer | GUID `80c03d` | GitHub raw + Scryfall collection |
| Kirby / “new security” | Content bag `8b870b` (little Lua on bag) | May be perms/assets, not a one-line script fix |
| Cascade for X | `src/global/LuaScript.lua` | Oops-lineage comments |

## M4 procedure

1. Reproduce in TTS on workspace save; capture error text / which object clicked.
2. Branch or commit point on current `src/`.
3. Edit only the owning files under `src/`.
4. `inject` → `verify` against ref (expect scripts **not** equal — only intended paths should change; optionally add a targeted diff helper later).
5. Load injected save in TTS; confirm fix + no obvious regressions.
6. Document in `docs/BASELINE_BEHAVIOR.md` or a short `docs/fixes/` note; update `PROJECT_STATE.md`.

## Out of scope

- Workshop publish
- Mass Kirby re-authoring
- Switching to Option B without Oops JSON
