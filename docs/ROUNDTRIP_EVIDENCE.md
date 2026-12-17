# M3 round-trip evidence

**Date:** 2026-12-16 (America/Chicago)  
**Tool:** `tools/tts_roundtrip.py`  
**Input:** `refs/workshop/3525366816.json`  
**Output:** `workspace/roundtrip_out.json` (gitignored)  
**Report:** `workspace/roundtrip_report.json` (gitignored; summary below)

## Result: PASS

| Check | Result |
|-------|--------|
| `scripts_equal` | **True** (0 mismatches) |
| `parsed_trees_equal` | **True** |
| `raw_bytes_equal` | **False** (expected) |
| Script nodes compared | 247 (global + 246 object/nested nodes) |
| Subscription Workshop file modified | **No** — SHA-256 still `B7728FF2405ADF8C9C54400D3868ABD94190B9FEBABFDAFDBD473D1DE3890E89` |

## Benign raw SHA difference

Reinject writes compact JSON (`separators=(',', ':')`). TTS originals use different whitespace/key ordering. Deep equality of the parsed object graph is the acceptance criterion for “no-change,” not identical file bytes.

## Bug fixed during M3 (do not regress)

Windows `Path.write_text` / `read_text` newline translation turned Lua `\r\n` into `\n\n` (same string length, different SHA). Tooling now uses `write_bytes` / `read_bytes` for script payloads.

## Reproduce

```powershell
python tools/tts_roundtrip.py roundtrip `
  --in refs/workshop/3525366816.json `
  --src src `
  --out workspace/roundtrip_out.json `
  --report workspace/roundtrip_report.json
```

Expect `ROUNDTRIP_PASS` and `pass: true` in the report.
