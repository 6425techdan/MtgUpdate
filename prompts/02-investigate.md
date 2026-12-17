# Prompt 02 — Investigate

Use for Workshop/TTS/repo research without implementing fixes. Read [../AGENTS.md](../AGENTS.md).

## Checklist

1. Confirm whether local files are required; if missing, stop at `needs local files` and point to [../docs/WORKSHOP.md](../docs/WORKSHOP.md).
2. Prefer primary sources in [../docs/REFERENCES.md](../docs/REFERENCES.md) (Workshop pages, TTS API/KB).
3. Never treat TeamDman/Guides as table source.
4. Do not invent hashes, GUIDs, or API fields — mark `unknown` instead.
5. If JSON exists under `refs/workshop/`, inventory structure (object counts, script presence) without rewriting gameplay.
6. Record findings in the task reply; promote durable facts into `PROJECT_STATE.md` or [../docs/DECISIONS.md](../docs/DECISIONS.md) only when warranted.

## Output shape

- Question under investigation
- Sources consulted
- Findings table (fact → label)
- Still unknown
- Recommended next action
