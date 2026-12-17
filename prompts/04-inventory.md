# Prompt 04 — Inventory and diff (M2)

Use after `refs/workshop/` snapshots exist. Read [../AGENTS.md](../AGENTS.md) and [../docs/DECISIONS.md](../docs/DECISIONS.md).

## Checklist

1. Inventory Global script and object scripts/GUIDs from Wrexz JSON.
2. Map dependencies: Encoder, deck importer, Kirby precon content, Scryfall/network touchpoints if present.
3. Diff against Oops snapshot when available: size, object counts, script hashes, feature list.
4. Document regression risks (TTS 2.0 perms, importer, Kirby bulk).
5. Prepare architecture gate recommendation: stay on A, evolve A→C with D, or switch to B — with evidence.
6. Draft or update `docs/ARCHITECTURE.md` / `docs/DIFF_OOPS_VS_WREXZ.md` when authorized to add those files.
7. Record the gate decision in [../docs/DECISIONS.md](../docs/DECISIONS.md) and [../PROJECT_STATE.md](../PROJECT_STATE.md) only after Dan agrees.

## Output shape

- Inventory summary
- Diff highlights (labeled)
- Risks
- Architecture recommendation for the M2 gate
- Explicit ask for Dan if a decision is required
