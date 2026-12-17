# Diff: Oops vs Wrexz

## Status: blocked

| Item | State |
|------|-------|
| Wrexz `refs/workshop/3525366816.json` | Present (gitignored); analyzed in [ANALYSIS.md](ANALYSIS.md) |
| Oops `refs/workshop/2296042369.json` | **Missing** — not on disk under Documents/OneDrive Workshop at M1/M2 |
| Script hash / object-count diff | **Not run** |

## What we can still say without Oops JSON

| Claim | Label |
|-------|-------|
| Wrexz Workshop page: reupload of Oops + Kirby precons | `verified` (Workshop text) |
| Wrexz JSON contains link/reference to Workshop `2296042369` | `verified` (URL in object scripts) |
| Kirby bulk present as `Commander Kriby` bag `8b870b` | `verified` |
| Multiple importers beyond a single rikrassen tile | `verified` in Wrexz; unknown how many exist in current Oops |

## When Oops JSON arrives

1. Copy to `refs/workshop/2296042369.json` (gitignored) and extend [../refs/workshop/MANIFEST.md](../refs/workshop/MANIFEST.md).
2. Diff: file size, `ObjectStates` count, Global Lua/Xml SHA-256, presence/GUIDs of rikrassen/Amuzet/DX/Encoder, Kirby bag absence/presence.
3. Update this doc with a results table; revisit Option **B** only if Wrexz core is unsalvageable vs Oops.
