# Architecture (M2)

Derived from static analysis of Wrexz `3525366816` JSON ([ANALYSIS.md](ANALYSIS.md)). **Not** a locked permanent design — gate recommendation below.

## Mental model

```text
┌─────────────────────────────────────────────────────────────┐
│ TTS Save / Workshop JSON (monolith)                         │
│  Global Lua + XmlUI  ← table rules, Cascade/Scry, SF spawn │
│  Object scripts      ← importers, Encoder, morph, π tools  │
│  ContainedObjects    ← Commander Kriby precon universe     │
└─────────────────────────────────────────────────────────────┘
         │                    │                    │
         ▼                    ▼                    ▼
   Network APIs         GitHub raw updates     Steam UGC assets
   Scryfall / Moxfield  Encoder / DX / rikra   table/sky/images
   rikrassen importer
```

Wrexz is the **target behavior** players want. Provenance is a **stack of incorporated projects**, not one git history ([DECISIONS.md](DECISIONS.md) D007).

## Layers

| Layer | What lives here | Maintainability |
|-------|-----------------|-----------------|
| **A — Table core** | Global Lua/XmlUI, seats, zones, π tools, hotkeys | Touches many features; edit carefully |
| **B — Rules modules** | Encoder + Tyrant Easy Modules + morph/stickers/keywords | Semi-isolatable objects; upstream URLs |
| **C — Import surface** | rikrassen ×2, Amuzet 4.5, DX Importer + mats, Deck Lister | Highest churn / TTS 2.0 / API risk |
| **D — Content bulk** | Commander Kriby bag `8b870b` (~16k cards nested) | Dominates JSON size; noisy diffs; little Lua on bag |

## Why Option A alone is insufficient

1. **Multiple importers** coexist — fixing “the importer” requires naming which GUID/stack (`verified`).
2. **Kirby bulk** will drown script diffs unless isolated (`verified` counts).
3. **Live remote scripts** (rikrassen version→fetch `importer.lua`; DX ScriptVersions; Encoder raw GitHub) mean behavior can change without editing the save (`verified` URLs).
4. Oops diff is still unavailable — cannot assume Wrexz = Oops+Kirby only (`unknown` until Oops JSON).

## Architecture gate (M2 recommendation)

**Confirm: stay on Option A as the playable baseline, evolve toward Option C with Option D replacements.**

| Option | M2 verdict |
|--------|------------|
| **A** | Keep as **runtime/target baseline** (Wrexz save / workspace). |
| **B** | Defer — no Oops snapshot; re-base cost unknown; Kirby port risk high. |
| **C** | **Preferred evolution** — split extract/edit by layers A–D above (core vs modules vs importers vs Kirby pack). |
| **D** | **Preferred for hotfixes** — replace/repair one importer or module at a time with evidence. |

Recorded as [DECISIONS.md](DECISIONS.md) D004 / D008. Dan can override after reading evidence.

## Suggested future repo layout (M3+, not created yet)

```text
src/
  global/          # extracted Global Lua + XmlUI
  objects/
    encoder/
    importers/     # rikrassen | amuzet | dx — separate
    tools/
  content/
    kirby/         # optional: extracted separately or left in refs only
refs/workshop/     # immutable JSON + MANIFEST
workspace/         # editable save
tools/             # extract/inject or External Editor helpers
```

## Risks for architecture work

- Editing Global without round-trip tooling corrupts the monolith.
- Remote-updated importer scripts can diverge from what’s embedded in JSON.
- Legal/redistribution still `unknown` per strand before any publish.
