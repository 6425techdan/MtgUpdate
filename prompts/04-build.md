# Prompt — Build / tooling / round-trip (M3)

Use when designing extract/inject tooling, External Editor workflow, or deployment helpers. Read [`../AGENTS.md`](../AGENTS.md), [`../docs/WORKSHOP.md`](../docs/WORKSHOP.md).

---

## Objective

Establish a repeatable edit workflow that can complete a **no-change round trip** without meaningful behavioral or structural differences.

## Checklist

1. Confirm M1 baseline and M2 inventory exist (or state gaps).
2. Choose path: External Editor live push and/or extract-inject scripts (PowerShell/Python preferred).
3. Before trusting tooling: prove no-change round trip (extract → reinject → load) with evidence.
4. Preserve unknown JSON fields, hierarchies, GUIDs, UI definitions, and script state.
5. Document recovery from `refs/workshop/`.
6. Do not introduce automation for its own sake; prefer transparency and reversibility.
7. Place tools under `tools/` and editable sources under `src/` only when justified.
8. Update docs (`DEVELOPMENT_WORKFLOW` / `BUILD` only when content is real) and `PROJECT_STATE.md`.

## Done when

Documented workflow + demonstrated no-change round trip + recovery steps; roadmap M3 updated.
