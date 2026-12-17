# Prompt 07 — Release prep (M6)

Use only when preparing an independent Workshop publish. Read [../AGENTS.md](../AGENTS.md) and [../docs/PUBLISHING.md](../docs/PUBLISHING.md).

## Preconditions

- Dan explicitly requested release prep or publish.
- Credits / redistribution comfort reviewed.
- Regression + multiplayer checks planned or done ([../docs/TESTING.md](../docs/TESTING.md)).

## Checklist

1. Identify the release-candidate save (workspace), not a subscription path.
2. Draft Workshop title, description, credits, known limitations.
3. Prefer hidden or friends-only for the first upload.
4. List manual TTS upload steps for Dan (agents do not drive Steam publish unless separately authorized with credentials Dan controls — default is **Dan uploads**).
5. Record post-publish: Workshop ID, visibility, date, git tag / commit SHA in `PROJECT_STATE.md`.
6. Define rollback (re-upload last good save or hide item).

## Forbidden

- Publishing without explicit human request
- Claiming an OSS license the lineage does not have
- Updating Wrexz’s or Oops’s Workshop IDs (publish **Dan’s** item only)
