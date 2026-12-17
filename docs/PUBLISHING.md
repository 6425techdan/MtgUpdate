# Publishing — independent Steam Workshop release

Step-by-step guide for publishing **this** project as Dan’s own Workshop item. **Do not publish, update, or change visibility without explicit authorization.**

Related: [`WORKSHOP.md`](WORKSHOP.md) · [`TESTING.md`](TESTING.md) · [`ROADMAP.md`](ROADMAP.md) M6 · [`../NOTICE`](../NOTICE)

Official reference: [KB — Steam Workshop](https://kb.tabletopsimulator.com/custom-content/steam-workshop/).

---

## Preconditions

Before any upload:

1. Redistribution / credit review complete ([`NOTICE`](../NOTICE), [`REFERENCES.md`](REFERENCES.md)).
2. Release candidate is an isolated save (not a raw subscription file).
3. Regression + multiplayer testing recorded ([`TESTING.md`](TESTING.md)).
4. Thumbnail, description, and attribution text prepared.
5. Explicit instruction from Dan to publish (visibility: hidden / friends-only / public).

Public Workshop availability of Oops/Wrexz does **not** grant redistribution rights (`assumption` pending legal comfort).

---

## Concepts

| Concept | Meaning |
|---------|---------|
| Workshop ID | Steam shared-file ID for an item (e.g. `3525366816`) |
| New item | First Upload creates a **new** ID under your Steam account |
| Update | Subsequent uploads tied to an ID you own |
| Visibility | Hidden by default on create; change only when authorized |
| Subscription | Other players’ local copy — updates overwrite their Workshop JSON |

---

## Create an independent Workshop identity (first publish)

High-level TTS flow (`verified` via KB; exact UI labels may vary by TTS version):

1. Load the **release candidate** save (isolated, validated).
2. Open Workshop Upload from TTS (UPLOAD → Workshop Upload).
3. Provide title, description, thumbnail.
4. Include clear attribution to Oops, Wrexz, and component authors ([`NOTICE`](../NOTICE)).
5. Upload. Note the new Workshop ID immediately into [`REFERENCES.md`](REFERENCES.md) and [`../PROJECT_STATE.md`](../PROJECT_STATE.md).
6. Leave **hidden** until private validation completes.

Record: upload date, TTS version, git tag / commit of release candidate, SHA-256 of uploaded JSON if retained.

---

## Private and friends-only testing

1. Hidden: only you (and Steam rules for collaborators if any).
2. Friends-only: invite trusted testers; run [`TESTING.md`](TESTING.md) multiplayer suite.
3. Collect defects into the backlog; do not widen visibility until critical issues are addressed or accepted.

---

## Updating a published item

1. Produce a new validated release candidate from `workspace/` / release branch.
2. Tag git (`vX.Y.Z` when versioning starts).
3. Update changelog (create `CHANGELOG.md` when first release is authorized).
4. Workshop Upload → update existing owned ID.
5. Note subscriber impact: their subscription updates on Steam sync; local saves they already made are separate.

Breaking changes: document migration; prefer additive fixes early.

---

## Visibility changes

Never flip to public without authorization. Prefer:

`hidden` → `friends-only` → `public`

Each step requires a deliberate go-ahead.

---

## Rollback

| Situation | Action |
|-----------|--------|
| Bad update just uploaded | Upload last known-good JSON to the same Workshop ID; announce |
| Need to abandon an ID | Unlist/hide; document; new ID only if necessary |
| Local corruption | Restore from `refs/workshop/` or release tags |

Keep last known-good snapshot hashed and tagged in git.

---

## Description / page checklist

- What the table is (4-player EDH / Commander TTS)
- How it differs from Oops / Wrexz (honest scope)
- Known limitations
- Attribution block
- Link to this GitHub repo (optional)
- Support expectations (single maintainer)

---

## Maintenance after release

- Watch TTS patches and permission model changes
- Watch Scryfall / importer dependency behavior
- Review Oops updates for portable fixes (architecture Option B/C gate)
- Iterate via M7 backlog

Milestone readiness: [`ROADMAP.md`](ROADMAP.md) M6–M7.
