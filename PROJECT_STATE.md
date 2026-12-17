# PROJECT_STATE

Living project status for Project Magic (`MtgUpdate`). Update at the end of every meaningful session. Keep concise.

**Last updated:** 2026-12-16 (America/Chicago)

---

## Current milestone

**M0 — Discovery and project initialization** (docs complete; remote push in progress)

Focus: essential repository docs, persistent AI instructions, reusable prompts, and configuration so local investigation can begin.

**Product intent (confirmed):** 1:1 clone/recreate the Wrexz Workshop table as an independently owned baseline, then fix bugs and add features. Forking/reuploading Workshop items is a common TTS pattern; treat subscription JSON → isolated save → own Workshop ID as the acquisition path (not a traditional git fork).

---

## Completed

- [x] Inspect existing repository (`verified`: stub `README.md` only on `main` @ `ce49074`)
- [x] Research Workshop projects + TTS KB/API (see [`docs/m0-discovery-assessment.md`](docs/m0-discovery-assessment.md))
- [x] Identify source material availability (local Workshop JSON required; no official full-table git)
- [x] Provisional architecture recommendation: Option A for M0–M1; M2 gate toward C/D ([`docs/DECISIONS.md`](docs/DECISIONS.md))
- [x] Authorize documentation implementation (user: proceed through M0; do not commit/push/publish yet)
- [x] Create `AGENTS.md`, essential `docs/*`, `prompts/*`, config files in working tree

---

## Verified findings (summary)

| Finding | Label |
|---------|-------|
| Repo was stub `# MtgUpdate` only before M0 docs | `verified` |
| TeamDman GitHub link is a player guide, not table source | `verified` |
| TTS Lua lives inside Workshop/save JSON | `verified` |
| External Editor API ports 39998 (editor) / 39999 (TTS) | `verified` |
| Wrexz ≈ 23 MB; Oops ≈ 2.3 MB; Wrexz = Oops reupload + Kirby precon content | `verified` / `inference` |
| Official Oops/Wrexz full-table git not found | `observed` |

Full register: [`docs/REFERENCES.md`](docs/REFERENCES.md).

---

## Active issues

None filed in-repo yet. Community-reported candidates (not yet reproduced locally):

- Deck importer broken / unreliable (`community report`, Wrexz)
- Kirby / “new security” issues (`community report`, Wrexz)
- TTS 2.0 permission prompts; Cascade/X bugs; Scryfall permission popups (`community report`, Oops lineage)

---

## Blockers

| Blocker | Blocks | Owner |
|---------|--------|-------|
| Local path to `3525366816.json` not yet confirmed | M1 snapshots + isolated baseline | Dan |
| Optional: local `2296042369.json` | M2 upstream diff | Dan |
| Docs not yet committed/pushed (explicit hold) | Shared remote visibility of M0 | Dan authorize when ready |

---

## Outstanding decisions

| Decision | Status |
|----------|--------|
| Permanent architecture A vs B vs C/D | Provisional A; gate at M2 |
| Keep all Kirby precons in v1 independent release? | Open |
| Public vs friends-only / hidden Workshop publish | Open (M6) |
| Legal comfort redistributing derivative Workshop content | Open (before M6) |

---

## Last validated functionality

None in-game. No Workshop JSON in this repository yet. Cloud agents cannot run TTS.

---

## Relevant paths

| Path | Role | Status |
|------|------|--------|
| `AGENTS.md` | Durable AI rules | Present (working tree) |
| `docs/ROADMAP.md` | Milestone checkboxes | Present |
| `docs/SETUP.md` | Windows subscribe / copy paths | Present |
| `refs/workshop/3525366816.json` | Immutable Wrexz snapshot | **Missing** — `needs local files` |
| `refs/workshop/2296042369.json` | Immutable Oops snapshot | **Missing** — optional for M1 |
| `workspace/` | Isolated editable save | Not created until M1 |

Expected local Windows locations (confirm actual path):

```text
%USERPROFILE%\Documents\My Games\Tabletop Simulator\Mods\Workshop\3525366816.json
%USERPROFILE%\OneDrive\Documents\My Games\Tabletop Simulator\Mods\Workshop\3525366816.json
```

---

## Missing local inputs checklist

- [ ] Full path + size of `3525366816.json` after subscribe + open once
- [ ] Optional: path + size of `2296042369.json`
- [ ] TTS version string (from game UI)
- [ ] Confirm Documents vs OneDrive Documents for TTS folders
- [ ] Optional: thumbnail asset if present beside Workshop JSON
- [ ] Any prior local edits already made to Wrexz (yes/no + location)

---

## Next actionable task

**Dan (M1 first manual step):** Subscribe to [MTG EDH 4 Players](https://steamcommunity.com/sharedfiles/filedetails/?id=3525366816), open it once in TTS, confirm `3525366816.json` on disk, and reply with the **full path** and **file size**. Details: [`docs/SETUP.md`](docs/SETUP.md).

After that (still needs explicit commit authorization when desired): commit M0 docs; then snapshot into `refs/workshop/` and create an isolated `workspace` save.
