#!/usr/bin/env python3
"""Static importer checks that do not need TTS.

Exit 0 on pass. Scans src/ for known defects and required HTTPS Scryfall URLs.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"

AMUZET = (
    SRC
    / "objects"
    / "00222_d0_e83081_854FD9_Card_Importer_49D54F_4_5"
    / "LuaScript.lua"
)

IMPORTER_GLOBS = [
    "objects/*e83081*/LuaScript.lua",
    "objects/*ddf5de*/LuaScript.lua",
    "objects/*222541*/LuaScript.lua",
    "objects/*80c03d*/LuaScript.lua",
    "objects/*5aebeb*/LuaScript.lua",
    "objects/*3ede22*/LuaScript.lua",
    "objects/*5006a4*/LuaScript.lua",
    "global/LuaScript.lua",
]

# Hosts that importers should reach over HTTPS when using Scryfall API.
SCRYFALL_API = "api.scryfall.com"


def fail(msg: str) -> None:
    print(f"FAIL: {msg}")
    raise SystemExit(1)


def main() -> None:
    errors: list[str] = []

    if not AMUZET.is_file():
        fail(f"missing Amuzet script: {AMUZET}")

    amuzet_text = AMUZET.read_bytes().decode("utf-8")

    # BUG-001
    if "WebRequrest" in amuzet_text:
        errors.append(f"{AMUZET}: WebRequrest typo still present (BUG-001)")

    # BUG-002
    if "http://api.scryfall.com" in amuzet_text:
        errors.append(f"{AMUZET}: http://api.scryfall.com still present (BUG-002)")

    if "https://api.scryfall.com" not in amuzet_text:
        errors.append(f"{AMUZET}: expected https://api.scryfall.com URLs")

    # Magic substring must not assume http length after https migration
    if "u:sub(1,39)" in amuzet_text:
        errors.append(
            f"{AMUZET}: u:sub(1,39) left after https migration — use apiRnd"
        )

    api_rnd = re.search(
        r"local apiRnd\s*=\s*'(https://api\.scryfall\.com/cards/random\?q=)'",
        amuzet_text,
    )
    if not api_rnd:
        errors.append(f"{AMUZET}: apiRnd not https Scryfall random base")

    # Broader typo scan across importer loci + global
    for pattern in IMPORTER_GLOBS:
        for path in SRC.glob(pattern):
            text = path.read_bytes().decode("utf-8")
            if "WebRequrest" in text:
                errors.append(f"{path.relative_to(ROOT)}: WebRequrest typo")
            # Scryfall API must not use bare http in these scripts
            if "http://api.scryfall.com" in text:
                errors.append(
                    f"{path.relative_to(ROOT)}: http://api.scryfall.com (prefer https)"
                )

    # rikrassen PROD must stay on https hosts (localhost http only in DEV branch)
    for guid in ("ddf5de", "222541"):
        matches = list(SRC.glob(f"objects/*{guid}*/LuaScript.lua"))
        if not matches:
            errors.append(f"missing rikrassen script for GUID {guid}")
            continue
        text = matches[0].read_bytes().decode("utf-8")
        if "https://importer.rikrassen.xyz" not in text:
            errors.append(f"{matches[0].name}: missing PROD BaseURL https host")
        if "https://importer-static.rikrassen.xyz" not in text:
            errors.append(f"{matches[0].name}: missing static asset https host")

    # Global Scryfall helpers use https
    global_lua = SRC / "global" / "LuaScript.lua"
    gtext = global_lua.read_bytes().decode("utf-8")
    if "https://api.scryfall.com" not in gtext:
        errors.append("global LuaScript missing https Scryfall URLs")
    if "http://api.scryfall.com" in gtext:
        errors.append("global LuaScript has http://api.scryfall.com")

    # BUG-012 — Deck Lister must not wait on proceed that stays false when tabs empty
    lister_matches = list(SRC.glob("objects/*5006a4*/LuaScript.lua"))
    if not lister_matches:
        errors.append("missing Deck Lister 5006a4 script")
    else:
        ltext = lister_matches[0].read_bytes().decode("utf-8")
        if "local proceed=false" in ltext or (
            "Wait.condition" in ltext and "return proceed" in ltext
        ):
            errors.append(
                f"{lister_matches[0].relative_to(ROOT)}: empty-tabs proceed/Wait.condition pattern (BUG-012)"
            )

    # BUG-004 — DX collection error body should surface via printError
    dx_matches = list(SRC.glob("objects/*80c03d*/LuaScript.lua"))
    if not dx_matches:
        errors.append("missing DX importer 80c03d script")
    else:
        dtext = dx_matches[0].read_bytes().decode("utf-8")
        if "Scryfall collection error" not in dtext:
            errors.append(
                f"{dx_matches[0].relative_to(ROOT)}: missing collection error printError (BUG-004)"
            )

    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        raise SystemExit(1)

    print("PASS: static importer checks")
    print(f"  Amuzet https Scryfall hits: {amuzet_text.count('https://' + SCRYFALL_API)}")
    print("  WebRequrest: absent")
    print("  http://api.scryfall.com: absent in importer loci")
    raise SystemExit(0)


if __name__ == "__main__":
    main()
