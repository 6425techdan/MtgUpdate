# M2 handoff — inventory next

M1 left immutable Wrexz JSON on disk (gitignored) + tracked [../refs/workshop/MANIFEST.md](../refs/workshop/MANIFEST.md). In-game smoke still needs Dan.

## Goal

Reverse-engineer the **multi-source composite** (not a clean fork). Wrexz = behavioral/target baseline; map scripts/objects to incorporated projects ([REFERENCES.md](REFERENCES.md), [DECISIONS.md](DECISIONS.md) D007).

## Inputs

| Input | Location |
|-------|----------|
| Wrexz snapshot | `refs/workshop/3525366816.json` (local) |
| Manifest / hashes | `refs/workshop/MANIFEST.md` |
| Workspace save | `workspace/TS_Save_MtgUpdate_Dev.json` |
| Oops snapshot | **Missing** — capture `2296042369.json` if diff desired |
| Prompt | [../prompts/04-inventory.md](../prompts/04-inventory.md) |

## First inventory tasks

1. Parse Global script vs object scripts / GUIDs from Wrexz JSON.
2. Tag hotspots: rikrassen importer, Kirby/precons, Encoder (Tyrant / Tipsy Hobbit), morph, stickers, room.
3. If Oops JSON arrives: size / object-count / script-hash diff.
4. Draft architecture notes; prepare A→C/D (or B) gate recommendation for Dan.
5. Expand attribution register where inventory finds unnamed strands.

## Out of scope for M2 start

- Gameplay “fixes” without repro evidence
- Workshop publish
- Force-adding the ~43 MB JSON to git
