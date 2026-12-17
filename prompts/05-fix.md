# Prompt 05 — Bugfix (M4+)

Use for a single reproducible defect with evidence. Read [../AGENTS.md](../AGENTS.md) and [../docs/TESTING.md](../docs/TESTING.md).

## Preconditions

- M1 baseline documented; editable workspace save exists.
- Defect is reproducible (`needs in-game test` steps written).
- Milestone allows gameplay edits (not M0).

## Checklist

1. Write repro steps, expected vs actual, and severity.
2. Identify the smallest component to change (prefer Option D hotspots: importer / Kirby / permission paths).
3. Propose the fix with acceptance criteria and rollback (restore from `refs/` or prior workspace copy).
4. Implement only after plan acceptance if the change is large or architectural.
5. Verify in TTS; do not claim fixed from static reading alone.
6. Add a short regression note (where the team keeps test notes — `BASELINE_BEHAVIOR` or TESTING).
7. Update `PROJECT_STATE.md` open defects.

## Forbidden

- Drive-by refactors unrelated to the defect
- Editing the Steam subscription JSON in place
- Workshop publish as part of the fix unless Dan explicitly requests it
