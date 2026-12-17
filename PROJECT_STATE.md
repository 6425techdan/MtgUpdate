# PROJECT_STATE

Living project status for Project Magic (`MtgUpdate`). Update at the end of every meaningful session. Keep concise.

**Last updated:** 2026-12-16 (America/Chicago)

---

## Current milestone

**M1 — Functional baseline** (in progress; M0 docs + Wrexz snapshot on PR [#1](https://github.com/6425techdan/MtgUpdate/pull/1))

Focus: create isolated workspace Save As, smoke-test in TTS, document baseline behavior.

**Product intent (confirmed):** 1:1 clone/recreate the Wrexz Workshop table as an independently owned baseline, then fix bugs and add features. Forking/reuploading Workshop items is a common TTS pattern; treat subscription JSON → isolated save → own Workshop ID as the acquisition path (not a traditional git fork).

---

## Completed

- [x] Inspect existing repository (`verified`: stub `README.md` only on `main` @ `ce49074`)
- [x] Research Workshop projects + TTS KB/API (see [`docs/m0-discovery-assessment.md`](docs/m0-discovery-assessment.md))
- [x] Identify source material availability (local Workshop JSON required; no official full-table git)
- [x] Provisional architecture recommendation: Option A for M0–M1; M2 gate toward C/D ([`docs/DECISIONS.md`](docs/DECISIONS.md))
- [x] Authorize + create `AGENTS.md`, essential `docs/*`, `prompts/*`, config; push via PR #1
- [x] Locate local `3525366816.json` on Danlake (`verified` 2026-12-16)
- [x] Copy immutable snapshot + thumbnail into `refs/workshop/` (LFS; SHA-256 verified)

---

## Verified findings (summary)

| Finding | Label |
|---------|-------|
| Repo was stub `# MtgUpdate` only before M0 docs | `verified` |
| TeamDman GitHub link is a player guide, not table source | `verified` |
| TTS Lua lives inside Workshop/save JSON | `verified` |
| External Editor API ports 39998 (editor) / 39999 (TTS) | `verified` |
| Local Wrexz JSON: 45,178,659 bytes @ Danlake Documents path (see below) | `verified` |
| Local Oops `2296042369.json` not present | `verified` |
| Official Oops/Wrexz full-table git not found | `observed` |
| Steam `C:\Program Files\Steam`; TTS at `G:\SteamLibrary\steamapps\common\Tabletop Simulator` | `verified` |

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
| Isolated `workspace` save not created | Editable baseline | **Dan** (TTS Save As) |
| Optional: local `2296042369.json` | M2 upstream diff | Dan (subscribe + open once) |

---

## Outstanding decisions

| Decision | Status |
|----------|--------|
| Permanent architecture A vs B vs C/D | Provisional A; gate at M2 |
| Keep all Kirby precons in v1 independent release? | Open (default lean: yes for 1:1 clone) |
| Public vs friends-only / hidden Workshop publish | Open (M6) |
| Legal comfort redistributing derivative Workshop content | Open (before M6) |
| Git LFS for ~45 MB Workshop JSON? | Pending (file under GitHub 100 MB hard limit) |

---

## Last validated functionality

None in-game smoke tests yet. Wrexz Workshop file present on disk with header SaveName `MTG EDH 4 Players`, VersionNumber `v14.2.1`. Autosaves show VersionNumber `v20.0.6` (TTS client field — distinct from save content version).

---

## Relevant paths

| Path | Role | Status |
|------|------|--------|
| `C:\Users\Danlake\Documents\My Games\Tabletop Simulator\Mods\Workshop\3525366816.json` | Live subscription JSON | **Found** — 45,178,659 B; SHA-256 `B7728FF2405ADF8C9C54400D3868ABD94190B9FEBABFDAFDBD473D1DE3890E89` |
| `...\Workshop\3525366816.png` | Thumbnail | **Found** — 124,701 B |
| `refs/workshop/3525366816.json` | Immutable Wrexz snapshot | **Present** (Git LFS; SHA verified) |
| `refs/workshop/3525366816.png` | Thumbnail | **Present** |
| `refs/workshop/2296042369.json` | Immutable Oops snapshot | **Missing** — not subscribed locally |
| `workspace/` | Isolated editable save | Not created |
| TTS install | Runtime | `G:\SteamLibrary\steamapps\common\Tabletop Simulator` |

Documents path is local (`C:\Users\Danlake\Documents`); OneDrive TTS folders absent (`verified`).

---

## Missing local inputs checklist

- [x] Full path + size of `3525366816.json`
- [x] Documents vs OneDrive confirmed (local Documents)
- [x] Thumbnail present (`3525366816.png`)
- [ ] Optional: path + size of `2296042369.json` (subscribe Oops)
- [ ] TTS version string from game UI (autosave field suggests v20.0.6)
- [ ] Any prior local edits already made to Wrexz beyond subscription download
- [ ] Isolated Save As workspace created

---

## Next actionable task

**Dan (required for M1):** In TTS, load [MTG EDH 4 Players](https://steamcommunity.com/sharedfiles/filedetails/?id=3525366816), then **Save As** an isolated development save (e.g. name `MtgUpdate Dev`). Do **not** edit the Workshop subscription file in place.

Optional next: subscribe to [Oops `2296042369`](https://steamcommunity.com/sharedfiles/filedetails/?id=2296042369) and open once for later M2 diff.
