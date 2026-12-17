# Prompt — Compare / reverse engineer (M2)

Use for inventory, Oops↔Wrexz comparison, and the architecture gate. Read [`../AGENTS.md`](../AGENTS.md), [`../PROJECT_STATE.md`](../PROJECT_STATE.md), [`../docs/DECISIONS.md`](../docs/DECISIONS.md).

---

## Objective

Document major components, differences, dependencies, and execution paths to the extent evidence supports. Complete the M2 architecture gate recommendation.

## Preconditions

- `refs/workshop/3525366816.json` present
- Prefer `refs/workshop/2296042369.json` for upstream diff

## Checklist

1. Inventory Global script + object scripts/GUIDs from Wrexz JSON (only what exists).
2. Map Encoder / importer / Kirby / external URL dependencies.
3. Compare Oops vs Wrexz with semantic awareness (ignore pure transform/timestamp noise where possible).
4. Produce feature comparison: shared / modified / added / removed / possible regressions.
5. Trace at least one path end-to-end if evidence allows (prefer deck import).
6. Draft or update architecture notes when justified (`docs/ARCHITECTURE.md` / `docs/DIFF_OOPS_VS_WREXZ.md` — create only with real content).
7. Architecture gate: recommend confirm A→C/D, stay on A, or switch to B — with evidence.
8. Record the decision (or decision request) in [`../docs/DECISIONS.md`](../docs/DECISIONS.md).
9. Update roadmap M2 checkboxes and `PROJECT_STATE.md`.

## Avoid

Raw-only diffs of entire multi‑MB JSON as the sole analysis method; inventing components not present in files.
