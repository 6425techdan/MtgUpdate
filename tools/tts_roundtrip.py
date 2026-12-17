#!/usr/bin/env python3
"""Extract / reinject TTS save LuaScript + XmlUI fields without dropping other JSON.

Identity key is the JSON path through ObjectStates/ContainedObjects (GUIDs are not
unique inside Kirby bags). Unknown fields and hierarchy are preserved via in-place
mutation of the loaded object graph.

Usage (from repo root):
  python tools/tts_roundtrip.py extract --in refs/workshop/3525366816.json --out src
  python tools/tts_roundtrip.py inject  --in refs/workshop/3525366816.json --src src --out workspace/roundtrip_out.json
  python tools/tts_roundtrip.py verify  --a refs/workshop/3525366816.json --b workspace/roundtrip_out.json
  python tools/tts_roundtrip.py roundtrip --in refs/workshop/3525366816.json --src src --out workspace/roundtrip_out.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Tuple


SCRIPT_KEYS = ("LuaScript", "XmlUI")


def sha256_text(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def write_text_exact(path: Path, text: str) -> None:
    """Write UTF-8 text without Windows newline translation (preserve \\r\\n in Lua)."""
    path.write_bytes(text.encode("utf-8"))


def read_text_exact(path: Path) -> str:
    """Read UTF-8 text without universal-newline rewriting."""
    return path.read_bytes().decode("utf-8")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def dump_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # Compact dump: indenting this ~45MB Kirby-heavy save explodes disk use.
    # Key order / whitespace will differ from TTS originals — verify compares
    # script field hashes + deep equality of parsed trees, not raw bytes.
    with path.open("w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        f.write("\n")


def safe_segment(s: str, maxlen: int = 40) -> str:
    s = re.sub(r"[^\w\-]+", "_", s.strip(), flags=re.UNICODE)
    s = re.sub(r"_+", "_", s).strip("_")
    return (s or "unnamed")[:maxlen]


def iter_script_nodes(
    root: Dict[str, Any],
) -> Iterator[Tuple[List[Any], Dict[str, Any], str]]:
    """Yield (path_tokens, node_dict, label) for Global + every object with scripts.

    path_tokens address the node:
      ["LuaScript"] / ["XmlUI"] for global handled separately;
      object paths: ["ObjectStates", i, "ContainedObjects", j, ...]
    """

    # Global scripts live on root
    yield [], root, "global"

    def walk(node: Dict[str, Any], tokens: List[Any]) -> Iterator[Tuple[List[Any], Dict[str, Any], str]]:
        yield tokens, node, "object"
        contained = node.get("ContainedObjects")
        if isinstance(contained, list):
            for i, child in enumerate(contained):
                if isinstance(child, dict):
                    yield from walk(child, tokens + ["ContainedObjects", i])

    states = root.get("ObjectStates")
    if isinstance(states, list):
        for i, obj in enumerate(states):
            if isinstance(obj, dict):
                yield from walk(obj, ["ObjectStates", i])


def path_to_str(tokens: List[Any]) -> str:
    if not tokens:
        return "global"
    parts: List[str] = []
    for t in tokens:
        parts.append(str(t))
    return "/".join(parts)


def folder_name(index: int, tokens: List[Any], node: Dict[str, Any]) -> str:
    guid = node.get("GUID") or node.get("Guid") or "noguid"
    nick = safe_segment(str(node.get("Nickname") or node.get("Name") or "obj"))
    depth = sum(1 for t in tokens if t == "ContainedObjects")
    return f"{index:05d}_d{depth}_{guid}_{nick}"


def extract(save_path: Path, src_dir: Path) -> Dict[str, Any]:
    data = load_json(save_path)
    if not isinstance(data, dict):
        raise SystemExit("Root JSON must be an object")

    src_dir.mkdir(parents=True, exist_ok=True)
    global_dir = src_dir / "global"
    objects_dir = src_dir / "objects"
    global_dir.mkdir(exist_ok=True)
    objects_dir.mkdir(exist_ok=True)

    # Clear previous object extracts (keep dir)
    for child in objects_dir.iterdir():
        if child.is_dir():
            for f in child.iterdir():
                f.unlink()
            child.rmdir()
        elif child.is_file():
            child.unlink()

    entries: List[Dict[str, Any]] = []
    scripted_objects = 0
    index = 0

    for tokens, node, kind in iter_script_nodes(data):
        lua = node.get("LuaScript")
        xml = node.get("XmlUI")
        has_lua = isinstance(lua, str) and lua != ""
        has_xml = isinstance(xml, str) and xml != ""

        if kind == "global":
            # Always write global files (even if empty) for stable layout
            write_text_exact(global_dir / "LuaScript.lua", lua if isinstance(lua, str) else "")
            write_text_exact(global_dir / "XmlUI.xml", xml if isinstance(xml, str) else "")
            entries.append(
                {
                    "id": "global",
                    "kind": "global",
                    "path": "global",
                    "rel_dir": "global",
                    "GUID": None,
                    "Name": None,
                    "Nickname": None,
                    "has_LuaScript": isinstance(lua, str),
                    "has_XmlUI": isinstance(xml, str),
                    "LuaScript_sha256": sha256_text(lua) if isinstance(lua, str) else None,
                    "XmlUI_sha256": sha256_text(xml) if isinstance(xml, str) else None,
                    "LuaScript_bytes": len(lua) if isinstance(lua, str) else 0,
                    "XmlUI_bytes": len(xml) if isinstance(xml, str) else 0,
                }
            )
            continue

        if not (has_lua or has_xml):
            continue

        scripted_objects += 1
        index += 1
        rel = folder_name(index, tokens, node)
        dest = objects_dir / rel
        dest.mkdir(parents=True, exist_ok=True)

        meta = {
            "id": rel,
            "kind": "object",
            "path": path_to_str(tokens),
            "path_tokens": tokens,
            "GUID": node.get("GUID") or node.get("Guid"),
            "Name": node.get("Name"),
            "Nickname": node.get("Nickname"),
            "has_LuaScript": has_lua,
            "has_XmlUI": has_xml,
            "LuaScript_sha256": sha256_text(lua) if has_lua else None,
            "XmlUI_sha256": sha256_text(xml) if has_xml else None,
            "LuaScript_bytes": len(lua) if has_lua else 0,
            "XmlUI_bytes": len(xml) if has_xml else 0,
        }
        write_text_exact(dest / "meta.json", json.dumps(meta, indent=2, ensure_ascii=False) + "\n")
        if has_lua:
            write_text_exact(dest / "LuaScript.lua", lua)
        if has_xml:
            write_text_exact(dest / "XmlUI.xml", xml)
        entries.append({**meta, "rel_dir": f"objects/{rel}"})

    manifest = {
        "tool": "tts_roundtrip.py",
        "source_save": str(save_path).replace("\\", "/"),
        "source_sha256": sha256_file(save_path),
        "object_states": len(data.get("ObjectStates") or []),
        "scripted_object_nodes": scripted_objects,
        "entries": entries,
        "notes": [
            "Script files are written as raw UTF-8 bytes (newline='' semantics) to preserve CRLF inside Lua.",
            "GUIDs are not unique across ContainedObjects; path_tokens are the stable inject keys.",
        ],
    }
    write_text_exact(src_dir / "manifest.json", json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    return manifest


def resolve_path(root: Dict[str, Any], tokens: List[Any]) -> Dict[str, Any]:
    cur: Any = root
    for t in tokens:
        if isinstance(t, int) or (isinstance(t, str) and t.isdigit()):
            idx = int(t)
            if not isinstance(cur, list):
                raise KeyError(f"Expected list at {t} in {tokens}")
            cur = cur[idx]
        else:
            if not isinstance(cur, dict) or t not in cur:
                raise KeyError(f"Missing key {t} in path {tokens}")
            cur = cur[t]
    if not isinstance(cur, dict):
        raise KeyError(f"Path does not address an object: {tokens}")
    return cur


def inject(save_path: Path, src_dir: Path, out_path: Path) -> Dict[str, Any]:
    data = load_json(save_path)
    if not isinstance(data, dict):
        raise SystemExit("Root JSON must be an object")

    manifest_path = src_dir / "manifest.json"
    if not manifest_path.is_file():
        raise SystemExit(f"Missing {manifest_path}")
    manifest = load_json(manifest_path)

    updated = 0
    for entry in manifest.get("entries") or []:
        kind = entry.get("kind")
        if kind == "global":
            gdir = src_dir / "global"
            lua_file = gdir / "LuaScript.lua"
            xml_file = gdir / "XmlUI.xml"
            if entry.get("has_LuaScript") and lua_file.is_file():
                data["LuaScript"] = read_text_exact(lua_file)
                updated += 1
            if entry.get("has_XmlUI") and xml_file.is_file():
                data["XmlUI"] = read_text_exact(xml_file)
                updated += 1
            continue

        rel = entry.get("rel_dir")
        tokens = entry.get("path_tokens")
        if not rel or tokens is None:
            raise SystemExit(f"Bad manifest entry: {entry.get('id')}")
        node = resolve_path(data, tokens)
        odir = src_dir / rel
        lua_file = odir / "LuaScript.lua"
        xml_file = odir / "XmlUI.xml"
        if entry.get("has_LuaScript"):
            if not lua_file.is_file():
                raise SystemExit(f"Missing {lua_file}")
            node["LuaScript"] = read_text_exact(lua_file)
            updated += 1
        if entry.get("has_XmlUI"):
            if not xml_file.is_file():
                raise SystemExit(f"Missing {xml_file}")
            node["XmlUI"] = read_text_exact(xml_file)
            updated += 1

        # Sanity: GUID unchanged
        expected = entry.get("GUID")
        actual = node.get("GUID") or node.get("Guid")
        if expected and actual and expected != actual:
            raise SystemExit(f"GUID mismatch at {tokens}: expected {expected} got {actual}")

    dump_json(out_path, data)
    return {"updated_fields": updated, "out": str(out_path), "out_sha256": sha256_file(out_path)}


def collect_script_map(root: Dict[str, Any]) -> Dict[str, Dict[str, Optional[str]]]:
    """Map path_str -> {LuaScript sha, XmlUI sha, GUID}."""
    out: Dict[str, Dict[str, Optional[str]]] = {}
    for tokens, node, kind in iter_script_nodes(root):
        lua = node.get("LuaScript") if isinstance(node.get("LuaScript"), str) else None
        xml = node.get("XmlUI") if isinstance(node.get("XmlUI"), str) else None
        if kind != "global" and not (lua or xml):
            continue
        key = path_to_str(tokens)
        out[key] = {
            "GUID": (node.get("GUID") or node.get("Guid")) if kind != "global" else None,
            "LuaScript_sha256": sha256_text(lua) if lua is not None else None,
            "XmlUI_sha256": sha256_text(xml) if xml is not None else None,
            "LuaScript_bytes": len(lua) if lua is not None else None,
            "XmlUI_bytes": len(xml) if xml is not None else None,
        }
    return out


def deep_equal(a: Any, b: Any) -> bool:
    return a == b


def verify(path_a: Path, path_b: Path) -> Dict[str, Any]:
    a = load_json(path_a)
    b = load_json(path_b)
    map_a = collect_script_map(a)
    map_b = collect_script_map(b)

    missing_in_b = sorted(set(map_a) - set(map_b))
    missing_in_a = sorted(set(map_b) - set(map_a))
    script_mismatches: List[Dict[str, Any]] = []
    for key in sorted(set(map_a) & set(map_b)):
        if map_a[key] != map_b[key]:
            script_mismatches.append({"path": key, "a": map_a[key], "b": map_b[key]})

    raw_a = sha256_file(path_a)
    raw_b = sha256_file(path_b)
    trees_equal = deep_equal(a, b)

    report = {
        "file_a": str(path_a).replace("\\", "/"),
        "file_b": str(path_b).replace("\\", "/"),
        "raw_sha256_a": raw_a,
        "raw_sha256_b": raw_b,
        "raw_bytes_equal": raw_a == raw_b,
        "parsed_trees_equal": trees_equal,
        "script_nodes_a": len(map_a),
        "script_nodes_b": len(map_b),
        "script_mismatches": script_mismatches,
        "missing_in_b": missing_in_b,
        "missing_in_a": missing_in_a,
        "scripts_equal": not script_mismatches and not missing_in_a and not missing_in_b,
        "pass": trees_equal and not script_mismatches and not missing_in_a and not missing_in_b,
    }
    return report


def cmd_roundtrip(save_path: Path, src_dir: Path, out_path: Path, report_path: Path) -> int:
    print("EXTRACT", save_path, "->", src_dir)
    man = extract(save_path, src_dir)
    print("  scripted_object_nodes", man["scripted_object_nodes"], "entries", len(man["entries"]))

    print("INJECT", src_dir, "->", out_path)
    inj = inject(save_path, src_dir, out_path)
    print("  updated_fields", inj["updated_fields"])

    print("VERIFY", save_path, "vs", out_path)
    report = verify(save_path, out_path)
    report["manifest_source_sha256"] = man["source_sha256"]
    report["inject"] = inj
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("  scripts_equal", report["scripts_equal"])
    print("  parsed_trees_equal", report["parsed_trees_equal"])
    print("  raw_bytes_equal", report["raw_bytes_equal"])
    print("  report", report_path)

    if not report["pass"]:
        print("ROUNDTRIP_FAIL", file=sys.stderr)
        if report["script_mismatches"][:5]:
            print(json.dumps(report["script_mismatches"][:5], indent=2), file=sys.stderr)
        return 1
    if not report["raw_bytes_equal"]:
        print("NOTE: raw file SHA differs (expected: JSON indent/key-order/whitespace). Parsed tree + scripts match.")
    print("ROUNDTRIP_PASS")
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    pe = sub.add_parser("extract")
    pe.add_argument("--in", dest="inp", type=Path, required=True)
    pe.add_argument("--out", dest="out", type=Path, required=True)

    pi = sub.add_parser("inject")
    pi.add_argument("--in", dest="inp", type=Path, required=True)
    pi.add_argument("--src", type=Path, required=True)
    pi.add_argument("--out", dest="out", type=Path, required=True)

    pv = sub.add_parser("verify")
    pv.add_argument("--a", type=Path, required=True)
    pv.add_argument("--b", type=Path, required=True)
    pv.add_argument("--report", type=Path, default=None)

    pr = sub.add_parser("roundtrip")
    pr.add_argument("--in", dest="inp", type=Path, required=True)
    pr.add_argument("--src", type=Path, required=True)
    pr.add_argument("--out", dest="out", type=Path, required=True)
    pr.add_argument("--report", type=Path, default=Path("workspace/roundtrip_report.json"))

    args = p.parse_args(argv)

    if args.cmd == "extract":
        man = extract(args.inp, args.out)
        print(json.dumps({"scripted_object_nodes": man["scripted_object_nodes"], "entries": len(man["entries"])}, indent=2))
        return 0
    if args.cmd == "inject":
        print(json.dumps(inject(args.inp, args.src, args.out), indent=2))
        return 0
    if args.cmd == "verify":
        report = verify(args.a, args.b)
        if args.report:
            args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({k: report[k] for k in ("pass", "scripts_equal", "parsed_trees_equal", "raw_bytes_equal", "script_nodes_a", "script_nodes_b")}, indent=2))
        return 0 if report["pass"] else 1
    if args.cmd == "roundtrip":
        return cmd_roundtrip(args.inp, args.src, args.out, args.report)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
