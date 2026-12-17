# Workshop reference snapshots (local)

Immutable copies of Steam Workshop table JSON for MtgUpdate. **Do not edit these files** — treat as read-only provenance. Large `.json` files are **gitignored**; this manifest is tracked.

**Lineage:** Wrexz is the behavioral/target end-state product but a **multi-source composite** (Oops base, rikrassen importer, Kirby/precons, credited Encoder/modules/assets). See [../../docs/REFERENCES.md](../../docs/REFERENCES.md) and [../../docs/DECISIONS.md](../../docs/DECISIONS.md) D007.

## Capture record

| Field | Value |
|-------|-------|
| Capture date | 2026-12-16 (America/Chicago) |
| Captured by | Local agent (Danlake) after Dan authorization |
| Method | `Copy-Item` from Steam Workshop path → `refs/workshop/` (subscription file **not** modified) |

## Files

### Wrexz — MTG EDH 4 Players (`3525366816`)

| Field | Value |
|-------|-------|
| Repo path (local, gitignored) | `refs/workshop/3525366816.json` |
| Source path | `C:\Users\Danlake\Documents\My Games\Tabletop Simulator\Mods\Workshop\3525366816.json` |
| Size (bytes) | `45178659` |
| SHA-256 | `B7728FF2405ADF8C9C54400D3868ABD94190B9FEBABFDAFDBD473D1DE3890E89` |
| Source mtime | 2026-12-16 5:25:02 PM America/Chicago |
| Source vs copy | SHA-256 match after copy (`verified`) |

### Oops — MTG 4 player table (`2296042369`)

| Field | Value |
|-------|-------|
| Status | **Missing** — not present under Documents or OneDrive `Mods\Workshop\` at capture time |
| Action | Optional: subscribe, load once, re-run copy for M2 diff |

## Host / TTS evidence (not in-game UI string)

| Field | Value | Label |
|-------|-------|-------|
| Steam appid | `286160` | `verified` |
| Install library | `G:\SteamLibrary\steamapps\common\Tabletop Simulator` | `verified` |
| Steam `buildid` | `27433356` | `observed` (appmanifest) |
| EXE `ProductVersion` | `6000.7.0f1 (ea2b73bb28cf)` | `observed` (Unity player metadata — **not** the TTS marketing version label) |
| In-game version string | *needs Dan / in-game screenshot* | `needs in-game test` |

## Git policy

- Tracked: this `MANIFEST.md`
- Ignored: `refs/workshop/*.json` (see [../../.gitignore](../../.gitignore))
- Do **not** `git add -f` the ~43 MB JSON unless Dan explicitly asks to vendor binaries
