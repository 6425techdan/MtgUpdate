# M3 handoff — repeatable development workflow

M2 delivered static inventory + architecture gate recommendation ([ANALYSIS.md](ANALYSIS.md), [ARCHITECTURE.md](ARCHITECTURE.md), [DECK_IMPORT_PATH.md](DECK_IMPORT_PATH.md)). In-game smoke still optional/open for Dan.

## Goal

Edit scripts safely without corrupting `refs/workshop/` snapshots: External Editor API and/or extract→edit→inject round trip; prove **no-change** round trip.

## Inputs

| Input | Location |
|-------|----------|
| Immutable Wrexz JSON | `refs/workshop/3525366816.json` (gitignored) |
| Manifest | `refs/workshop/MANIFEST.md` |
| Workspace save | `workspace/TS_Save_MtgUpdate_Dev.json` + TTS Saves copy |
| Architecture layers | [ARCHITECTURE.md](ARCHITECTURE.md) A–D |
| Import paths | [DECK_IMPORT_PATH.md](DECK_IMPORT_PATH.md) |
| Prompt | [../prompts/](../prompts/) (extend or add tooling prompt as needed) |

## First M3 tasks

1. Choose edit path: TTS External Editor (ports 39998/39999) vs file extract/inject (Python/PowerShell).
2. Extract at least: Global Lua, Global XmlUI, and one object script (recommend rikrassen `ddf5de` **or** Encoder `02e062`) into `src/`-like layout **without** changing behavior.
3. Re-inject / Save & Play; compare SHA-256 of targeted script fields or full save.
4. Document recovery: restore from `refs/workshop/`.
5. Do **not** start feature fixes until round trip is proven (M4).

## Explicit non-goals for M3 start

- Workshop publish
- Committing the 43 MB JSON
- Rewriting Kirby contents
- Assuming Option B without Oops JSON

## Success criteria

- [ ] Documented edit loop on Windows
- [ ] No-change round trip evidenced (hash and/or behavioral smoke)
- [ ] `PROJECT_STATE.md` updated; subscription file still untouched
