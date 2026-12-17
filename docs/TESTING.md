# Testing and verification

How we know changes are real. Aligns with [../AGENTS.md](../AGENTS.md) claim labels. Milestone scope: [ROADMAP.md](ROADMAP.md).

## Principles

1. **TTS is the runtime.** Docs and git hashes do not replace loading a save in Tabletop Simulator.
2. **Label evidence.** Prefer `verified` / `needs in-game test` over vibes.
3. **Protect the subscription.** Tests run against `workspace/` (or Save As copies), not `Mods\Workshop\{id}.json` in place.
4. **Cloud agents** can review JSON/scripts and propose tests; they cannot execute in-game checks.

## Claim labels (testing sense)

| Label | Meaning |
|-------|---------|
| `verified` | Observed in-repo or confirmed by Dan from TTS/Steam |
| `needs in-game test` | Must be checked in TTS before claiming fixed |
| `needs local files` | Blocked without Workshop/save JSON on disk |
| `community report` | Workshop comments / forums — treat as hypothesis |

## M0 verification (docs)

- [ ] Required files exist and use relative links
- [ ] `PROJECT_STATE.md` names the Workshop JSON blocker and next ~15-min action
- [ ] No gameplay Lua or build system introduced
- [ ] `.gitignore` excludes TTS live trees and secrets

## M1 smoke (baseline capture)

Run on the isolated workspace save after snapshots exist:

| Check | Pass criteria |
|-------|---------------|
| Load save | Table loads without hard failure |
| Seats | Four EDH seats usable |
| Importer | UI opens (note errors; do not “fix” yet) |
| Kirby | At least one precon path exercisable |
| Basics | Draw / untap (or equivalent table controls) work |
| Subscription intact | Original Workshop item still loads unchanged |

Record results in `docs/BASELINE_BEHAVIOR.md` (created in M1) and update hashes in [../PROJECT_STATE.md](../PROJECT_STATE.md).

## M3+ round-trip

When extract/inject or External Editor lands:

- Prove **no-change** round trip (file hash and/or identical in-game smoke).
- Every gameplay fix needs: repro steps, expected vs actual, rollback pointer to `refs/`.

## Static importer tests (no TTS)

```powershell
python tools/test_static_importers.py
```

Checks: no `WebRequrest`; no `http://api.scryfall.com` in importer loci; Amuzet/`apiRnd` https; rikrassen PROD https hosts; Global https Scryfall.

After script edits:

```powershell
python tools/tts_roundtrip.py inject --in refs/workshop/3525366816.json --src src --out workspace/TS_Save_MtgUpdate_Dev.json
python tools/tts_roundtrip.py verify --a refs/workshop/3525366816.json --b workspace/TS_Save_MtgUpdate_Dev.json --report workspace/roundtrip_report.json
.\workshop\Verify-SubscriptionIntact.ps1
```

Expect script deltas only on intentionally edited nodes; subscription SHA unchanged.

## M6 release checks

- Credits present ([PUBLISHING.md](PUBLISHING.md))
- Regression smoke from M1 list
- At least one multiplayer session (`needs in-game test`)
- Visibility set intentionally (prefer hidden/friends-only first)

## What not to do

- Do not treat “files exist in git” as M1+ completion
- Do not invent pass/fail for in-game behavior from Workshop comment text alone
- Do not publish to Workshop as a test
