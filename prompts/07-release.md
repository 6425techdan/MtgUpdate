# Prompt — Release readiness (M6)

Use before any independent Workshop publish or update. Read [`../AGENTS.md`](../AGENTS.md), [`../docs/PUBLISHING.md`](../docs/PUBLISHING.md), [`../docs/TESTING.md`](../docs/TESTING.md), [`../NOTICE`](../NOTICE).

---

## Objective

Assess whether the project is ready for an **explicitly authorized** independent Workshop release (usually hidden first).

## Checklist

1. Confirm Dan authorized this publish/visibility change (stop if not).
2. Redistribution and credit review complete; attribution text prepared.
3. Release candidate is an isolated, validated save — not a subscription file.
4. Regression + multiplayer results recorded; critical defects addressed or accepted.
5. Thumbnail, description, version/tag, changelog plan ready.
6. Rollback path identified (last known-good snapshot + re-upload).
7. Update [`../docs/REFERENCES.md`](../docs/REFERENCES.md) with new Workshop ID after first upload.
8. Prefer visibility ladder: hidden → friends-only → public (each step authorized).
9. Update `PROJECT_STATE.md` and M6 roadmap checkboxes.

## Hard stop

No upload, ID reuse, or visibility change without explicit instruction from Dan.
