#!/usr/bin/env python3
"""One-shot patch for BUG-012 + BUG-004. Run then commit immediately."""
from __future__ import annotations

import hashlib
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def write_crlf(path: Path, text: str) -> None:
    text = text.replace("\r\n", "\n").replace("\n", "\r\n")
    if not text.endswith("\r\n"):
        text += "\r\n"
    path.write_bytes(text.encode("utf-8"))


def patch_lister() -> None:
    path = ROOT / "src/objects/00014_d0_5006a4_Deck_Lister/LuaScript.lua"
    raw = subprocess.check_output(
        ["git", "show", "HEAD:src/objects/00014_d0_5006a4_Deck_Lister/LuaScript.lua"],
        cwd=ROOT,
    )
    lines = raw.decode("utf-8").splitlines()
    start = next(i for i, l in enumerate(lines) if "local proceed=false" in l) - 1
    end = next(i for i, l in enumerate(lines) if "return proceed end)" in l)
    rep = [
        "    -- remove any existing tabs corresponding to player color",
        "    -- (#tabs==0 used to deadlock: gate never became true)",
        "    local tabs = getNotebookTabs()",
        "    for _,tab in pairs(tabs) do",
        "      if tab.color==pColor then",
        "        removeNotebookTab(tab.index)",
        "      end",
        "    end",
        "",
        "    -- once all existing player notebook tabs are removed, create a new one, containing the deck list",
        "    -- (this way both Amuzet's and Omes importers direct to this notebook tab)",
        "    Wait.time(function()",
        "      addNotebookTab({title=pColor , body=list , color=pColor})",
        "      Player[pc].broadcast('Deck list in Notebook Tab: '..pColor..'\\n'..",
        "                           'Type [b][i]scryfall deck[/i][/b] into chat to re-import deck')",
        "    end,0.2)",
    ]
    new_lines = lines[:start] + rep + lines[end + 1 :]
    write_crlf(path, "\n".join(new_lines))
    text = path.read_bytes().decode("utf-8")
    assert "local proceed=false" not in text
    assert "Wait.condition" not in text
    print("patched lister", path)


def patch_dx() -> None:
    path = (
        ROOT
        / "src/objects/00228_d0_80c03d_00B4FF_MTG_Importer_-_EF8B06_DX_-/LuaScript.lua"
    )
    raw = subprocess.check_output(
        [
            "git",
            "show",
            "HEAD:src/objects/00228_d0_80c03d_00B4FF_MTG_Importer_-_EF8B06_DX_-/LuaScript.lua",
        ],
        cwd=ROOT,
    )
    text = raw.decode("utf-8")
    old = (
        "                else\n"
        "                    lockImporter(false)\n"
        "                    return\n"
        "                end\n"
        "            elseif res.response_code == 429 then --Too Many Requests"
    )
    new = (
        "                else\n"
        '                    local detail = (decoded and (decoded.details or decoded.type)) or "unknown Scryfall error"\n'
        '                    printError("Scryfall collection error: " .. tostring(detail), bundledData.playerColor)\n'
        "                    lockImporter(false)\n"
        "                    local caller = getObjectFromGUID(bundledData.callerGUID)\n"
        "                    if caller then\n"
        '                        caller.call("lockSelf", false)\n'
        "                    end\n"
        "                    return\n"
        "                end\n"
        "            elseif res.response_code == 429 then --Too Many Requests"
    )
    if old.replace("\n", "\r\n") in text:
        text = text.replace(old.replace("\n", "\r\n"), new.replace("\n", "\r\n"))
    elif old in text:
        text = text.replace(old, new)
    else:
        raise SystemExit("DX silent-else pattern not found")
    write_crlf(path, text.replace("\r\n", "\n"))
    assert "Scryfall collection error" in path.read_bytes().decode("utf-8")
    print("patched dx", path)


def update_hashes(guids: dict[str, Path]) -> None:
    subprocess.check_call(["git", "checkout", "HEAD", "--", "src/manifest.json"], cwd=ROOT)
    man_path = ROOT / "src/manifest.json"
    lines = man_path.read_text(encoding="utf-8").splitlines(keepends=True)
    for guid, lua in guids.items():
        data = lua.read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        n = len(data)
        meta = lua.parent / "meta.json"
        mlines = meta.read_text(encoding="utf-8").splitlines(keepends=True)
        for i, l in enumerate(mlines):
            if "LuaScript_sha256" in l:
                mlines[i] = re.sub(
                    r'"LuaScript_sha256": "[a-f0-9]+"',
                    f'"LuaScript_sha256": "{sha}"',
                    l,
                )
            if re.search(r'"LuaScript_bytes": \d+', l):
                mlines[i] = re.sub(r'"LuaScript_bytes": \d+', f'"LuaScript_bytes": {n}', l)
        meta.write_bytes("".join(mlines).encode("utf-8"))
        for i, line in enumerate(lines):
            if f'"GUID": "{guid}"' in line:
                for j in range(i, min(i + 25, len(lines))):
                    if "LuaScript_sha256" in lines[j]:
                        lines[j] = re.sub(
                            r'"LuaScript_sha256": "[a-f0-9]+"',
                            f'"LuaScript_sha256": "{sha}"',
                            lines[j],
                        )
                    if re.search(r'"LuaScript_bytes": \d+', lines[j]):
                        lines[j] = re.sub(
                            r'"LuaScript_bytes": \d+',
                            f'"LuaScript_bytes": {n}',
                            lines[j],
                        )
                        break
                print(guid, sha[:12], n)
                break
    man_path.write_bytes("".join(lines).encode("utf-8"))


def main() -> None:
    patch_lister()
    patch_dx()
    guids = {
        "5006a4": ROOT
        / "src/objects/00014_d0_5006a4_Deck_Lister/LuaScript.lua",
        "80c03d": ROOT
        / "src/objects/00228_d0_80c03d_00B4FF_MTG_Importer_-_EF8B06_DX_-/LuaScript.lua",
        "e83081": ROOT
        / "src/objects/00222_d0_e83081_854FD9_Card_Importer_49D54F_4_5/LuaScript.lua",
    }
    update_hashes(guids)
    print("done")


if __name__ == "__main__":
    main()
