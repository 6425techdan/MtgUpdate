# Agent instructions — MtgUpdate

## Mission

Maintain and eventually publish an independently owned **Tabletop Simulator** Steam Workshop four-player **MTG EDH** table. Behavioral baseline is **Wrexz — MTG EDH 4 Players** (`3525366816`). Upstream context / diff reference is **Oops I Baked a Pie — MTG 4 player table - scripted** (`2296042369`).

## Non-negotiables

1. **Plan before gameplay edits.** Do not change Lua, object scripts, or Workshop JSON until the current milestone in [PROJECT_STATE.md](PROJECT_STATE.md) allows it and acceptance criteria are stated.
2. **Label claims.** Use: `verified`, `observed`, `community report`, `inference`, `assumption`, `unknown`, `needs local files`, `needs in-game test`. Do not invent APIs, file hashes, Workshop changelog text, or TTS behavior.
3. **Wrexz is the baseline** until [docs/DECISIONS.md](docs/DECISIONS.md) records a change. Do not treat TeamDman/Guides as source — it is a **player guide**.
4. **Never overwrite the Steam subscription file in place.** Copy Workshop JSON into `refs/workshop/` (immutable) and edit only an isolated `workspace/` save.
5. **Windows-first paths.** Prefer PowerShell. Typical TTS roots:
   - `%USERPROFILE%\Documents\My Games\Tabletop Simulator\`
   - OneDrive twin: `%USERPROFILE%\OneDrive\Documents\My Games\Tabletop Simulator\`
6. **Credit upstream.** Preserve attribution to Oops, Wrexz, and credited contributors before any public republish. Licensing of the Workshop lineage is unclear — no naive “open source” claim.
7. **No secrets in git.** Tokens, Steam credentials, private saves with PII, and OneDrive sync junk stay out of the repo ([.gitignore](.gitignore)).
8. **Cloud agents cannot run TTS.** In-game verification and Workshop upload are Dan / local machine tasks.

## File ownership (do not duplicate rules)

| File | Owns |
|------|------|
| `AGENTS.md` | Permanent constraints (this file) |
| `PROJECT_STATE.md` | Current milestone, blockers, hashes, next action |
| `docs/*` | Human procedures and references |
| `prompts/*` | Task checklists — link here; do not restate these rules |

## Provisional architecture

- **M0–M1:** Option **A** — develop from the Wrexz baseline.
- **M2 gate:** Prefer evolve toward **C** (isolate Kirby / importer vs core) with **D** (replace broken components). Consider **B** (re-base on Oops) only if Wrexz is unsalvageable.
- Do not lock a permanent architecture before local JSON inventory.

## Safe default actions

- Update docs and `PROJECT_STATE.md` when facts change.
- Inventory JSON / extract scripts only after snapshots exist under `refs/workshop/`.
- Propose Lua fixes with evidence and a rollback path; do not publish to Workshop without an explicit human request.

## Forbidden without explicit authorization

- Editing gameplay Lua or object JSON in a way meant for players
- Adding a build/CI system before M3 tooling decisions
- Steam Workshop publish / update / visibility changes
- Committing live TTS `Saves/` or `Mods/` trees wholesale
