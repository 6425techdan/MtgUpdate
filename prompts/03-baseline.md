# Prompt 03 — Baseline capture (M1)

Use when capturing Wrexz (and optional Oops) snapshots into the repo. Read [../AGENTS.md](../AGENTS.md) and [../docs/WORKSHOP.md](../docs/WORKSHOP.md).

## Preconditions

- Dan has confirmed the full path to `3525366816.json` (Documents or OneDrive).
- Steam + TTS available for Save As / smoke tests.

## Checklist

1. Copy Workshop JSON to `refs/workshop/3525366816.json` (immutable). Optional: `2296042369.json`.
2. Record SHA-256, file size, TTS version, and capture date in [../PROJECT_STATE.md](../PROJECT_STATE.md).
3. Create an isolated workspace save (TTS Save As or file copy) — **do not** edit `Mods\Workshop\*.json` in place.
4. Run M1 smoke checks from [../docs/TESTING.md](../docs/TESTING.md).
5. Start `docs/BASELINE_BEHAVIOR.md` with observed behavior and visible errors (importer/Kirby/permissions).
6. Confirm the original Workshop subscription still loads unchanged.
7. Update roadmap checkboxes in `PROJECT_STATE.md` / [../docs/ROADMAP.md](../docs/ROADMAP.md).

## Forbidden

- Gameplay “fixes” during baseline capture
- Committing the entire `Mods/` or `Saves/` tree
- Workshop publish
