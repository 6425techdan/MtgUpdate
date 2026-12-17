# Publishing an independent Workshop table

Procedures for when M6 (or an explicit human request) authorizes a Dan-owned Workshop release. Do **not** publish from agents without that authorization ([../AGENTS.md](../AGENTS.md)).

## Goals

- Ship a table Dan controls (update, visibility, description).
- Preserve credit to Oops, Wrexz, and Workshop-listed contributors.
- Prefer a cautious first visibility (hidden or friends-only) before public.

## Preconditions

- [ ] Redistribution comfort reviewed (Oops lineage has **no clear OSS license** — `observed` via related project notices)
- [ ] Credits / NOTICE text drafted and accurate
- [ ] Regression smoke + at least one multiplayer check ([TESTING.md](TESTING.md))
- [ ] Workspace save is the intended release candidate (not a half-edited subscription file)
- [ ] Dan explicitly requests publish / update

## Gap: repo → inject → Saves → Upload

Git alone cannot publish. The workable path:

```text
refs/workshop/3525366816.json  +  src/
        ▼  python tools/tts_roundtrip.py inject
workspace/TS_Save_MtgUpdate_Dev.json
        ▼  workshop/Stage-DevSave.ps1   (Saves only — never Mods\Workshop\3525366816.json)
Documents\…\Saves\TS_Save_MtgUpdate_Dev.json
        ▼  TTS load → QA
UPLOAD → Workshop Upload   (Dan only; new item ID)
```

Optional local candidate (still not Steam): `workshop/Stage-WorkshopCandidate.ps1` → `workshop/staging/MtgUpdate_Independent_Candidate.json`.  
Path details: [STEAM_PATHS.md](STEAM_PATHS.md), [../workshop/README.md](../workshop/README.md).

## In-game Workshop upload (summary)

Per [TTS KB — Steam Workshop](https://kb.tabletopsimulator.com/custom-content/steam-workshop/):

1. Prepare the table in TTS from the release-candidate save (injected Dev save, not the Wrexz subscription file).
2. Use **UPLOAD → Workshop Upload** (may be hidden until enabled in UI).
3. For **updates**, you need the Workshop ID of *your* item — not Wrexz’s or Oops’s.
4. Set title, description, visibility, and preview image carefully.
5. Record the new Workshop ID, visibility, and date in [../PROJECT_STATE.md](../PROJECT_STATE.md).

Exact menu labels can change with TTS versions — verify in-game (`needs in-game test`).

## Description / credits expectations

Workshop description should:

- State that this is an independently maintained table derived from the Oops / Wrexz lineage
- Link original Workshop IDs for attribution
- List known limitations (importer, Kirby, TTS 2.0 prompts, etc.) honestly
- Avoid claiming official endorsement or an OSS license we do not have

## Rollback

- Keep immutable `refs/workshop/` snapshots and tagged git states for the release candidate scripts/docs.
- If a bad update ships, re-upload from the last known-good save or hide the Workshop item.
- Never “fix” a bad publish by editing players’ subscribed Wrexz/Oops files.

## Out of scope for M0–M1

No Workshop publish, no Steam page automation, no cloud-agent upload. Local docs and baseline capture come first ([ROADMAP.md](ROADMAP.md)).
