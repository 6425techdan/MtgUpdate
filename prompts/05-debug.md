# Prompt — Debug one defect (M4+)

Use for structured investigation of a single issue. Read [`../AGENTS.md`](../AGENTS.md), [`../docs/TESTING.md`](../docs/TESTING.md).

---

## Objective

Find root cause and apply the smallest appropriate fix when authorized — with evidence and adjacent regression checks.

## Method

1. Define observed vs expected behavior.
2. Reproduce on the isolated baseline/save; record environment (TTS version, save path, host/client).
3. Identify affected components from inventory (not guesses).
4. Trace execution to the first divergence.
5. Form a falsifiable hypothesis; test it.
6. Determine whether origin is original Oops, Wrexz change, TTS update, external API, config, or sync.
7. Propose smallest remediation; wait for authorization if gameplay change is required.
8. Implement when authorized; validate original failure; run adjacent regression smoke.
9. Document resolution and rollback.
10. Update backlog / `PROJECT_STATE.md` / roadmap.

## Avoid

Speculative rewrites; drive-by refactors; claiming pass without in-game evidence; editing subscription files.
