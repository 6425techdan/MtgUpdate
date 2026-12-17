# M0 Discovery Assessment — Project Magic

**Status:** Discovery assessment (planning complete; repo docs authorized 2026-12-16 — see PROJECT_STATE)  
**Repo:** [github.com/6425techdan/MtgUpdate](https://github.com/6425techdan/MtgUpdate)  
**Assessment date:** 2026-12-16 (America/Chicago)  
**Companion plan:** implemented via [`ROADMAP.md`](ROADMAP.md) · [`DECISIONS.md`](DECISIONS.md) · [`../PROJECT_STATE.md`](../PROJECT_STATE.md)

**Note:** Status header below reflected planning-only at authorship; M0 repo docs were authorized 2026-12-16.

**Claim labels used throughout:** `verified` · `observed` · `community report` · `inference` · `assumption` · `unknown` · `needs local files` · `needs in-game test`

**Deferral (explicit):** Repo files such as `AGENTS.md`, `PROJECT_STATE.md`, `docs/WORKSHOP.md`, `docs/PUBLISHING.md`, `docs/ROADMAP.md`, reusable prompts, build tooling, and any mod rewrite are **not** authored in git until Dan authorizes documentation/implementation. This store deliverable is planning only.

---

## 1. Executive summary

Dan wants an independently maintained TTS Steam Workshop EDH table based primarily on **Wrexz — MTG EDH 4 Players** (`3525366816`), using **Oops I Baked a Pie — MTG 4 player table - scripted** (`2296042369`) as upstream context/diff reference. The GitHub repo `6425techdan/MtgUpdate` exists but contains only a stub README — no Workshop JSON, Lua, or agent docs (`verified`).

Neither Workshop item publishes its full table source as a git repo. The GitHub link on the original Workshop page is a **player guide** ([TeamDman/Guides … TabletopSimulator.md](https://github.com/TeamDman/Guides/blob/master/MTG/TabletopSimulator.md)), not source (`verified`). Source of truth for both tables is TTS Workshop/save JSON on a Windows machine with Steam + TTS (`verified` via TTS KB/API).

**Provisional architecture recommendation:** Option **A** for M0–M1 (treat Wrexz as the behavioral baseline), with a mandatory re-evaluation at M2 toward **C** (modular isolation of project-specific content) using **D**-style component replacement for broken pieces (importer / Kirby / Scryfall-related paths). Do **not** lock a permanent architecture yet.

**Hard blocker before useful engineering:** Dan must subscribe, load, save, and provide (or point at) local Workshop/save JSON for `3525366816` (and ideally `2296042369`) — `needs local files`.

---

## 2. Current repository assessment

| Item | Finding | Label |
|------|---------|-------|
| Path | `/agent/repos/MtgUpdate` | `verified` |
| Remote | `origin` → `https://github.com/6425techdan/MtgUpdate` | `verified` |
| Branch | `main` @ `ce49074` (“Initial commit”), clean, tracking `origin/main` | `verified` |
| Files | Only `README.md` contents: `# MtgUpdate` | `verified` |
| GitHub metadata | Public; created 2026-12-16; size 0; no issues; no language detected | `verified` |
| AGENTS.md / PROJECT_STATE / docs / scripts | Absent | `verified` |
| Workshop saves / extracted Lua / object JSON | Absent | `verified` |
| Build / CI | Absent | `verified` |

**Inference:** Safe greenfield for planning; nothing to overwrite. Do not `git init` again.

---

## 3. Verified research findings (Workshop + TTS domain)

### 3.1 Original Workshop — Oops I Baked a Pie (`2296042369`)

| Fact | Label |
|------|-------|
| Title: “MTG 4 player table - scripted”; author Oops I Baked a Pie | `verified` (Workshop page fetch 2026-12-16) |
| Size ~2.296 MB; posted Nov 23, 2020; page shows Updated “Dec 11 @ 1:37pm” | `observed` (page text; year not shown on stamp) |
| Features: context-menu Cascade/Reveal/Fetch; pow/tou/loyalty buttons; playmat chat command; Mulligan/Untap/Draw/Scry/Mill/Reveal; numpad hotkeys | `verified` (author description) |
| Importer: rikrassen GUI importer (author says not theirs / limited support) | `verified` |
| Credits: Anile8er, Tyrant/Tipsy Hobbit Encoder, zachstover stickers, DXHHH101 morph, ulia room; inspiration Amuzet/Izzet/schoob | `verified` |
| Linked “text guide” → TeamDman player guide (not source) | `verified` |
| Recent comments: TTS 2.0 permission prompts; Cascade for X bugs; ghost-cache script breakage; Scryfall/github permission popups | `community report` |

### 3.2 Modified baseline — Wrexz (`3525366816`)

| Fact | Label |
|------|-------|
| Title: “MTG EDH 4 Players”; description: reupload of Oops table **with Kirby containing every commander precon**; links original `2296042369` | `verified` |
| Size ~23.055 MB; posted Jul 13, 2025; Updated “May 4 @ 5:09pm” | `observed` |
| ~33 ratings; 3 comments | `observed` |
| Comments: deck importer broken; Kirby needs update for “new security”; Scryfall/import server slowdown speculation | `community report` |
| Author display name on page fetch was thin/empty in markdown extract | `unknown` (page showed “Created by” without clear handle in fetched text; Workshop URL attributes to Wrexz per project brief) |

**Inference:** ~10× file size vs original is consistent with bundled precon Kirby content, not script-only delta.

### 3.3 Linked guide — TeamDman

| Fact | Label |
|------|-------|
| [raw TabletopSimulator.md](https://raw.githubusercontent.com/TeamDman/Guides/master/MTG/TabletopSimulator.md) is a **how-to-play** guide (subscribe, lobby, load decks, tips) | `verified` |
| Repo [TeamDman/Guides](https://github.com/TeamDman/Guides) description: tutorials/explanations | `verified` |
| Guide links Workshop `2296042369` as example table | `verified` |
| **Not** a source repository for table Lua/JSON | `verified` |

### 3.4 TTS platform (API + KB)

| Fact | Label |
|------|-------|
| Game = Global Script + optional Object Scripts; Lua stored as plain text **inside** the game’s `.json` save; Workshop uploads same model | `verified` ([api.tabletopsimulator.com](https://api.tabletopsimulator.com/)) |
| External Editor API: editor listens `localhost:39998`, TTS listens `39999`; Get Scripts / Save & Play JSON messages | `verified` ([External Editor API](https://api.tabletopsimulator.com/externaleditorapi/)) |
| Official Atom plugin documented; community VS Code extension `rolandostar.tabletopsimulator-lua` implements same protocol | `verified` / `observed` |
| Subscribe/upload/update Workshop via in-game UPLOAD → Workshop Upload; hidden by default; need Workshop ID to update | `verified` ([KB Steam Workshop](https://kb.tabletopsimulator.com/custom-content/steam-workshop/)) |
| Import: Saves → `Documents/My Games/Tabletop Simulator/Saves` (numbered); Mods → `…/Mods/{Images,Models,Workshop}` | `verified` ([KB Importing Mods](https://kb.tabletopsimulator.com/custom-content/importing-mods/)) |
| Workshop item files commonly named `{workshopId}.json` under `Mods/Workshop` | `community report` (long-standing Steam forum consensus) |
| OneDrive may redirect Documents path | `community report` |

### 3.5 Related public source (not Dan’s baseline; reference only)

| Project | Relevance | Label |
|---------|-----------|-------|
| [klrmngr/mtg-edh-4player](https://github.com/klrmngr/mtg-edh-4player) | Modular Lua + split objects + Makefile/Python TTS push; Workshop χ fork of Oops lineage | `observed` |
| [EggsLeggs/riftbound-tcg-tts](https://github.com/EggsLeggs/riftbound-tcg-tts) | extract/inject Lua from JSON; credits Oops table; states original has **no stated OSS license** | `observed` |
| [Amuzet/Tabletop-Simulator-Scripts](https://github.com/Amuzet/Tabletop-Simulator-Scripts) | Related Magic importer scripts; Oops contributor history | `observed` |

---

## 4. Source availability assessment

| Source | Availability | Usable as git baseline? |
|--------|--------------|-------------------------|
| Oops Workshop `2296042369` | Public subscribe | Yes, **after** local JSON capture (`needs local files`) |
| Wrexz Workshop `3525366816` | Public subscribe | Yes — **preferred behavioral baseline** per Dan (`needs local files`) |
| TeamDman guide | Public markdown | No (docs only) |
| Official Oops full-table git | Not found | No (`observed` search; no official repo located) |
| Wrexz git | Not found | No (`unknown` / search negative) |
| Community forks (χ, Riftbound) | Public | Reference patterns only — **not** drop-in Wrexz baseline |

**Conclusion:** Source acquisition path is **Steam subscribe → local Workshop JSON → copy into repo as reference snapshot**, then extract scripts for editing. Cloud agents cannot obtain Workshop binaries without Dan’s files.

---

## 5. Initial architectural recommendation (Options A–D)

Definitions from master prompt §7:

| Option | Meaning |
|--------|---------|
| **A** | Keep modified Workshop (Wrexz) as permanent development baseline |
| **B** | Prefer more current upstream; re-implement desired enhancements from modified version |
| **C** | Modular architecture isolating project-specific enhancements from upstream |
| **D** | Incrementally replace problematic components while preserving behavior |

### Evaluation (evidence-backed)

| Criterion | A | B | C | D |
|-----------|---|---|---|---|
| Matches Dan’s preferred behavior (Kirby precon table) | Strong | Weak until Kirby ported | Medium (after split) | Medium |
| Upstream freshness | Weak — Oops page shows newer update stamp than Wrexz (`observed`) | Strong | Medium | Medium |
| Effort to start M1 | Lowest | High | Deferred | Medium |
| Maintainability long-term | Poor if monolithic JSON only | Better if tracking Oops | Best | Good for hotspots |
| Regression risk early | Lowest if no edits | High (re-port Kirby) | Later | Localized |
| Licensing/redistribution | Same unknown Workshop-derivative constraints for all (`observed` Riftbound NOTICE; `needs` legal review before publish) | same | same | same |

### Recommendation (provisional — not permanent)

**Recommend Option A for M0–M1**, then **force an architecture decision gate at end of M2**.

**Evidence:**

1. Dan explicitly set Wrexz as the **behavioral baseline** and Oops as context/diff (`verified` master prompt).
2. No shared VCS history; treating Wrexz as “git fork of Oops” is false (`inference` from independent Workshop IDs/sizes/descriptions).
3. Wrexz comments indicate importer/Kirby/security pain (`community report`) — so A alone is insufficient long-term; plan **D** for those components and **C** once inventory exists.
4. Option B is attractive because Oops appears more recently updated and TTS 2.0 discussion concentrates there (`observed`/`community report`), but re-adding “every commander precon” Kirby is large unknown effort without local files.

**At M2 decision gate, prefer evolving A → C** (extract core table scripts vs Kirby/importer packs) with **D** replacements for confirmed broken modules. Revisit B only if Wrexz JSON is unsalvageable vs a freshly saved Oops table.

---

## 6. Proposed repository structure

Adapt when implementation is authorized — no empty placeholder commits now. Target layout once Wrexz JSON exists:

```text
MtgUpdate/
  README.md                 # project purpose, quickstart, links
  AGENTS.md                 # durable AI rules (after auth)
  PROJECT_STATE.md          # living status (after auth)
  LICENSE / NOTICE          # credits + redistribution notes
  .gitignore                # TTS caches, OneDrive junk, secrets
  refs/
    workshop/
      2296042369.json       # Oops reference snapshot (read-only)
      3525366816.json       # Wrexz reference snapshot (read-only)
    NOTES.md                # provenance: subscribe date, TTS version, hashes
  workspace/
    TS_Save_Dev.json        # isolated editable save (or symlink instructions)
  src/                      # introduced in M3 if extract tooling lands
    global.lua
    ui/
    objects/
  tools/                    # M3: extract/inject or External Editor helpers
  docs/                     # see §8 — authored after authorization
  prompts/                  # reusable agent prompts after authorization
```

**Rationale:** Keep immutable Workshop snapshots separate from the working save; delay `src/` until a no-change round-trip is designed (M3). Pattern informed by public χ/Riftbound layouts (`observed`), not copied blindly.

---

## 7. Recommended development toolchain (Windows-first)

| Tool | Role | Notes |
|------|------|-------|
| **Steam + TTS** | Load Workshop, Save, Workshop Upload | Required host for all runtime verification (`verified`) |
| **Cursor** | Edit Lua/docs/tools; agent sessions | Already in use |
| **Git** | Version control for extracted source + snapshots | Repo already exists |
| **PowerShell** | Copy Workshop JSON, hash files, path checks | Prefer over bash on Dan’s Windows box |
| **VS Code TTS Lua extension** *or* Cursor + External Editor API | Get Scripts / Save & Play via ports 39998/39999 | Atom is official legacy path (`verified`); VS Code extension is community (`observed`) |
| **Optional later** | Python/PowerShell extract-inject; Make only if wanted | Defer to M3 |

**Assumption:** Primary development machine is Windows with Documents (or OneDrive Documents) TTS folders.

---

## 8. Proposed documentation structure (now vs later)

### Now (this Project store only — already here)

| File | Purpose |
|------|---------|
| `docs/m0-discovery-assessment.md` | This assessment |
| `plans/m0-discovery.plan.md` | Executable plan + todos |

### After Dan authorizes documentation implementation (repo)

| File | When |
|------|------|
| `README.md` (real content) | Immediate post-auth |
| `AGENTS.md`, `PROJECT_STATE.md` | Immediate post-auth |
| `docs/SETUP.md` (Windows paths, subscribe, copy JSON) | Immediate post-auth |
| `docs/WORKSHOP.md` | After auth — Workshop subscribe/edit/upload practices |
| `docs/PUBLISHING.md` | After auth — independent Workshop publish/update/rollback |
| `docs/ROADMAP.md` | After auth — M0–M7 living checklist |
| `docs/ARCHITECTURE.md` | After M2 inventory |
| `docs/BASELINE_BEHAVIOR.md` | During M1 |
| `docs/DIFF_OOPS_VS_WREXZ.md` | During M2 |
| `prompts/*` | After auth |

**Do not** create the deferred docs in git during planning.

---

## 9. Persistent AI instruction strategy

Avoid duplicate rules across files:

| File | Owns |
|------|------|
| `AGENTS.md` | Non-negotiables: planning gates, claim labeling, no invented APIs/hashes, Wrexz baseline until changed, Windows path conventions, never overwrite Workshop subscription in place, credit upstream authors |
| `PROJECT_STATE.md` | Mutable: current milestone, open defects, file hashes, last TTS version tested, decisions log |
| `prompts/` | Task-shaped checklists (baseline capture, extract round-trip, bugfix) — **link** to AGENTS, do not restated |
| `docs/*` | Human procedures; agents read when task needs them |

**Rule of thumb:** If a sentence is a permanent constraint → `AGENTS.md`. If it changes weekly → `PROJECT_STATE.md`. If it is a procedure → `docs/`.

---

## 10. Prioritized implementation roadmap (M0–M7)

Session-sized checkboxes. **Planning store complete ≠ M0 repo acceptance** (see §14).

### M0 — Discovery and project initialization
- [x] Inspect existing repository (`verified` stub)
- [x] Research both Workshop projects + TTS KB/API
- [x] Identify source material availability
- [x] Recommend architecture (provisional A → C/D)
- [ ] Dan authorizes documentation implementation
- [ ] Create `AGENTS.md`, `PROJECT_STATE.md`, essential `docs/*`, `prompts/*` **in repo**
- [ ] Record missing local inputs checklist in `PROJECT_STATE.md`

### M1 — Functional baseline
- [ ] Locate local Workshop JSON for `3525366816` (and optionally `2296042369`)
- [ ] Copy immutable snapshots into `refs/workshop/` + record hashes/TTS version
- [ ] Create isolated `workspace` save (Save As / copy — do not edit subscription file in place)
- [ ] Load isolated save in TTS; smoke-test seats, importer open, one precon Kirby, draw/untap
- [ ] Document baseline behavior + visible errors (`docs/BASELINE_BEHAVIOR.md`)
- [ ] Confirm original subscription still loads unchanged

### M2 — Reverse engineering and comparison
- [ ] Inventory Global + object scripts/GUIDs from Wrexz JSON
- [ ] Map Encoder/importer/Kirby dependencies
- [ ] Diff vs Oops snapshot (size, object counts, script hashes, feature list)
- [ ] Document architecture + regression risks
- [ ] **Architecture gate:** confirm A→C/D or switch to B

### M3 — Repeatable development workflow
- [ ] Choose edit path: External Editor live push and/or extract-inject tooling
- [ ] Organize editable source; prove no-change round trip
- [ ] Document recovery (restore from `refs/`)

### M4 — Stabilization
- [ ] Prioritize reproducible defects (importer, Kirby security, Cascade, TTS 2.0 perms)
- [ ] Fix highest-impact issue with evidence; add regression notes

### M5 — Enhancements
- [ ] Prioritized UX/reliability/perf changes with acceptance + rollback each

### M6 — Independent release
- [ ] Redistribution/credit review; regression + multiplayer test; Workshop publish prep (hidden first)

### M7 — Ongoing maintenance
- [ ] Issue tracking; watch Oops/Scryfall/TTS changes; iterate releases

---

## 11. Dependencies, risks, unknowns

| Item | Type | Notes |
|------|------|-------|
| Local Workshop/save JSON | Dependency | Blocks M1+ |
| Steam + TTS install (Windows) | Dependency | Runtime + publish |
| TTS 2.0 permission / networking changes | Risk | `community report` on both tables |
| Scryfall / importer breakage | Risk | Comments on Wrexz + broader MTG TTS ecosystem |
| Ghost-cache scripts | Risk | Documented by Oops; host restart / reload |
| No OSS license on original lineage | Risk | Blocks naive “open source republish” (`observed` Riftbound NOTICE) |
| Wrexz vs Oops drift | Risk | Original may have fixes absent from Wrexz |
| Kirby asset bulk | Risk | Large JSON; noisy diffs; possible stale card images |
| Cloud agent without TTS | Constraint | Cannot run in-game tests here |
| Exact Wrexz↔Oops script diff | Unknown | `needs local files` |
| Whether rikrassen importer inside Wrexz matches current Oops | Unknown | `needs local files` |

---

## 12. Required local files and information from Dan

**Files (preferred):**

1. `%USERPROFILE%\Documents\My Games\Tabletop Simulator\Mods\Workshop\3525366816.json` (or OneDrive equivalent)
2. Matching thumbnail if present
3. Optionally `2296042369.json` for diff
4. After Save As: a numbered `Saves\TS_Save_*.json` used as the editable workspace
5. TTS version string (from game) and Windows username/path confirmation if OneDrive

**Information:**

1. Confirm Steam ownership of TTS and ability to subscribe to both Workshop IDs  
2. Goals for v1 independent Workshop: keep all Kirby precons? importer-only fixes?  
3. Willingness to publish publicly vs friends-only/hidden  
4. Any prior local edits already made to Wrexz  
5. Authorization to write docs/AGENTS into `MtgUpdate` (separate from gameplay work)

---

## 13. Autonomous vs manual task split

| Autonomous (agents, once files/auth exist) | Manual (Dan / local TTS) |
|--------------------------------------------|---------------------------|
| Repo docs, AGENTS, roadmap markdown | Steam subscribe, first load, asset download |
| JSON inventory, GUID maps, script extraction design | In-game smoke tests, multiplayer checks |
| Diff analysis Oops vs Wrexz snapshots | Workshop Upload / visibility / Steam page text |
| Draft Lua fixes, tooling scripts | Confirm Save & Play; permission dialogs |
| PR hygiene, planning updates | Provide local files or sync them into the workspace |
| Credit/NOTICE drafting | Legal comfort to redistribute derivative Workshop content |

---

## 14. First milestone (M0) acceptance criteria

Master prompt M0 acceptance: *“The repository contains a coherent development plan and sufficient documentation to begin local investigation.”*

**Split for this planning gate:**

| Criterion | Status |
|-----------|--------|
| Coherent development plan with labeled evidence | **Met in Project store** (this doc + plan) |
| Essential repo documentation (`AGENTS.md`, setup/workshop/publishing/roadmap) | **Deferred** until Dan authorizes |
| Missing dependencies / local inputs identified | **Met** (§12) |
| Architecture recommendation with re-evaluation gate | **Met** (§5) |
| Ready to begin **local** investigation | **Blocked** on Dan’s Workshop JSON + TTS |

**M0 repo-complete** = authorization + docs committed to `MtgUpdate` + `PROJECT_STATE` lists exact next local paths.  
**M0 planning-complete** = this assessment + plan (current).

---

## 15. One specific next action (~15 minutes)

**Subscribe to Wrexz, confirm the Workshop JSON on disk, and note the full path.**

1. In Steam/TTS, subscribe to [MTG EDH 4 Players](https://steamcommunity.com/sharedfiles/filedetails/?id=3525366816) and open it once so assets/JSON land.  
2. In File Explorer, open  
   `Documents\My Games\Tabletop Simulator\Mods\Workshop\`  
   (if missing, check `OneDrive\Documents\My Games\Tabletop Simulator\Mods\Workshop\`).  
3. Confirm `3525366816.json` exists; copy the **full path** (and file size) into a reply or into the Project.  
4. Optional: screenshot TTS version from the game UI.

No repo edits required. That single path unblocks M1 snapshotting.

---

## Appendix — Primary sources consulted

- https://steamcommunity.com/sharedfiles/filedetails/?id=2296042369  
- https://steamcommunity.com/sharedfiles/filedetails/?id=3525366816  
- https://github.com/TeamDman/Guides/blob/master/MTG/TabletopSimulator.md (+ raw)  
- https://api.tabletopsimulator.com/ · External Editor API · Intro  
- https://kb.tabletopsimulator.com/ · Steam Workshop · Importing Mods  
- Local git inspection of `/agent/repos/MtgUpdate`  
- Related public repos (reference only): klrmngr/mtg-edh-4player, EggsLeggs/riftbound-tcg-tts, Amuzet/Tabletop-Simulator-Scripts  

**Unreachable / failed fetches this session:** Workshop changelog URL for `2296042369` (404); several guessed KB paths for “save game data location” (404) — content covered via Importing Mods + community path reports instead.