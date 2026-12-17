# Bug tracker (M4)

Static + community hypotheses for Wrexz composite (`3525366816`).  
**In-game status is unverified unless noted.** Labels: `static` · `community report` · `needs in-game test` · `fixed-static` (not yet in-game confirmed).

Priority: **P0** crash/clear defect → **P1** likely import/network → **P2** content/UX → **P3** cleanup.

| ID | Pri | Summary | Locus | Status |
|----|-----|---------|-------|--------|
| BUG-001 | P0 | `WebRequrest.get` typo (nil call) on `art_series` path | Amuzet Card Importer 4.5 GUID `e83081` | **fixed-static** — [fixes/BUG-001-webrequrrest.md](fixes/BUG-001-webrequrrest.md); `needs in-game test` |
| BUG-002 | P1 | Mixed `http://` vs `https://` Scryfall API URLs | Amuzet `e83081` | **fixed-static** — [fixes/BUG-002-scryfall-https.md](fixes/BUG-002-scryfall-https.md); also fixed `u:sub(1,39)`→`apiRnd`; `needs in-game test` |
| BUG-003 | P1 | rikrassen remote `/version` + `importer.lua` fetch / perms | GUIDs `ddf5de`/`222541` | open — `community report` + `static` hosts; `needs in-game test` |
| BUG-004 | P1 | DX importer GitHub raw + Scryfall collection; silent body `object==error` | GUID `80c03d` (+ mats) | **fixed-static** — printError + unlock caller on collection error body; GitHub/`response_code` were already checked; `needs in-game test` |
| BUG-012 | P1 | Deck Lister empty-notebook deadlock (`proceed` never true when `#tabs==0`) | GUID `5006a4` | **fixed-static** — drop Wait.condition; always schedule notebook tab; `needs in-game test` |
| BUG-005 | P1 | TTS 2.0 permission prompts for Scryfall/GitHub/rikrassen | Multiple | open — `community report` |
| BUG-006 | P1 | Deck importer “broken” / missing UI text (unspecified which UI) | Unknown which of BUG-001–004 | open — `community report`; **needs Dan repro** |
| BUG-007 | P2 | Kirby “new security” / precon issues | Bag `8b870b` **Commander Kriby** (no bag Lua) | open — `community report`; likely assets/perms not a one-line script fix |
| BUG-008 | P2 | Nickname typo **Kriby** vs Kirby | Bag `8b870b` Nickname field in JSON (not in `src/` scripts) | open — cosmetic; rename may surprise players; defer |
| BUG-009 | P2 | Cascade for X broken (TTS 2.0 comments on Oops) | Global `cardCascade` / `deckCascade` | open — `community report`; `needs in-game test` |
| BUG-010 | P3 | Global misspellings `objectProccessor`, `deckSeach` | `src/global/LuaScript.lua` | open — **consistent** internal names (not broken calls); cleanup only |
| BUG-011 | P3 | Ghost-cache scripts / host restart | TTS platform | open — Oops author guidance; not a repo fix |

## Ranked next reproduce (Dan)

1. Load workspace save (injected with BUG-001 if testing that fix).
2. Click **Card Importer 4.5** (`e83081`) — import an **art series** card / DFC art series if possible; confirm no Lua error `WebRequrest`.
3. Separately click **rikrassen** importer tile — note TTS permission toasts and whether GUI opens / import completes.
4. Try **DX MTG Importer** once.
5. Reply with: which object, exact error text, TTS UI version.

Until step 3–4 land, treat “deck importer broken” as multi-strand (BUG-006).

## Code map

See [DECK_IMPORT_PATH.md](DECK_IMPORT_PATH.md), [IMPORTER_CALL_GRAPHS.md](IMPORTER_CALL_GRAPHS.md), [ANALYSIS.md](ANALYSIS.md).  
Workshop staging helpers: [../workshop/README.md](../workshop/README.md).
