#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# OPENSOURCEWARE registry validator · ae.osw 0.1 (draft)
# Copyright (c) 2026 Yael Méndez · Lutheran Institute (OPENSOURCEWARE)
"""Validate the OPENSOURCEWARE registry.

    python3 tools/validate.py                 # check the working tree
    python3 tools/validate.py --base origin/main   # also check stability against a git ref

Checks
  1. every registry/ae-*.json against schema/ae.osw.entry-0.1.json (built-in validator, no dependencies)
  2. file name matches the code (æ+00A1 -> registry/ae-00A1.json)
  3. codes unique; names and aliases unique across the registry
  4. registry/registry.json lists exactly the entry files, with the same code/name/kind/status/licenses/links
  5. each code sits in an allocated block; from æ+0100 on, its kind matches the block
  6. license ids are known SPDX ids; status "stable" needs approved_by_principal: true
  7. with --base: no code removed or reassigned, kind never changes, aliases only grow,
     a stable name never changes, status never moves backwards,
     recorded release evidence is never removed or rewritten
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA = os.path.join(ROOT, "schema", "ae.osw.entry-0.1.json")
REGDIR = os.path.join(ROOT, "registry")
INDEX = os.path.join(REGDIR, "registry.json")

SPDX = {
    "MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "MPL-2.0", "Unlicense", "0BSD", "Zlib",
    "GPL-2.0-only", "GPL-2.0-or-later", "GPL-3.0-only", "GPL-3.0-or-later",
    "LGPL-2.1-only", "LGPL-2.1-or-later", "LGPL-3.0-only", "LGPL-3.0-or-later",
    "AGPL-3.0-only", "AGPL-3.0-or-later", "EUPL-1.2",
    "CC0-1.0", "CC-BY-4.0", "CC-BY-SA-4.0", "CC-BY-NC-4.0", "CC-BY-ND-4.0", "CC-BY-NC-SA-4.0", "CC-BY-NC-ND-4.0",
    "OFL-1.1", "ODbL-1.0", "CDLA-Permissive-2.0",
}
STATUS_RANK = {"provisional": 0, "stable": 1, "deprecated": 2}
TYPES = {"object": dict, "array": list, "string": str, "boolean": bool, "null": type(None)}


def check(node, schema, path, errs):
    """Validate the JSON Schema subset the entry schema uses."""
    t = schema.get("type")
    if t:
        ts = t if isinstance(t, list) else [t]
        if not any(isinstance(node, TYPES[x]) and not (x != "boolean" and isinstance(node, bool)) for x in ts):
            errs.append(f"{path}: expected {t}, got {type(node).__name__}"); return
    if "const" in schema and node != schema["const"]:
        errs.append(f"{path}: must be {schema['const']!r}")
    if "enum" in schema and node not in schema["enum"]:
        errs.append(f"{path}: {node!r} not in {schema['enum']}")
    if isinstance(node, str):
        if len(node) < schema.get("minLength", 0):
            errs.append(f"{path}: too short")
        if "pattern" in schema and not re.search(schema["pattern"], node):
            errs.append(f"{path}: {node!r} does not match {schema['pattern']}")
    if isinstance(node, list):
        if len(node) < schema.get("minItems", 0):
            errs.append(f"{path}: needs at least {schema['minItems']} item(s)")
        if schema.get("uniqueItems") and len({json.dumps(x, sort_keys=True) for x in node}) != len(node):
            errs.append(f"{path}: items must be unique")
        for i, x in enumerate(node):
            check(x, schema.get("items", {}), f"{path}[{i}]", errs)
    if isinstance(node, dict):
        props = schema.get("properties", {})
        for k in schema.get("required", []):
            if k not in node:
                errs.append(f"{path}: missing required '{k}'")
        for k, v in node.items():
            if k in props:
                check(v, props[k], f"{path}.{k}", errs)
            elif schema.get("additionalProperties") is False:
                errs.append(f"{path}: unknown field '{k}'")


def code_int(code):
    return int(code[2:], 16)


def fname(code):
    return "ae-" + code[2:] + ".json"


def load_entries(read):
    """read(relpath) -> text or None. Returns {code: entry}."""
    idx_txt = read("registry/registry.json")
    if idx_txt is None:
        return None, {}
    idx = json.loads(idx_txt)
    out = {}
    for row in idx.get("entries", []):
        txt = read(row.get("file", ""))
        if txt is not None:
            out[row["code"]] = json.loads(txt)
    return idx, out


def git_reader(ref):
    def read(rel):
        r = subprocess.run(["git", "-C", ROOT, "show", f"{ref}:{rel}"], capture_output=True)
        return r.stdout.decode("utf-8") if r.returncode == 0 else None
    return read


def main(argv):
    base = None
    if "--base" in argv:
        base = argv[argv.index("--base") + 1]
    errs = []
    schema = json.load(open(SCHEMA, encoding="utf-8"))
    index = json.load(open(INDEX, encoding="utf-8"))
    files = sorted(f for f in os.listdir(REGDIR) if re.fullmatch(r"ae-[0-9A-F]{4,6}\.json", f))
    stray = sorted(f for f in os.listdir(REGDIR) if f not in files and f != "registry.json")
    for f in stray:
        errs.append(f"registry/{f}: unexpected file (entries are ae-XXXX.json, uppercase hex)")

    entries, seen_names = {}, {}
    for f in files:
        e = json.load(open(os.path.join(REGDIR, f), encoding="utf-8"))
        check(e, schema, f"registry/{f}", errs)
        code = e.get("code", "")
        if re.fullmatch(r"æ\+0[0-9A-F]{4,5}", code):
            errs.append(f"{code}: use the shortest form with at least four digits (no extra leading zero)")
        if fname(code) != f:
            errs.append(f"registry/{f}: file name does not match code {code}")
        if code in entries:
            errs.append(f"{code}: duplicate code")
        entries[code] = e
        for n in [e.get("name", "")] + e.get("aliases", []):
            k = n.casefold()
            if k in seen_names and seen_names[k] != code:
                errs.append(f"{code}: name/alias {n!r} already used by {seen_names[k]}")
            seen_names[k] = code
        for lic in e.get("licenses", []):
            if lic.get("spdx") not in SPDX:
                errs.append(f"{code}: unknown SPDX id {lic.get('spdx')!r}")
        for up in e.get("upstream", []):
            if up.get("spdx") not in SPDX:
                errs.append(f"{code}: upstream {up.get('name')!r} has unknown SPDX id {up.get('spdx')!r}")
        tags = [r.get("tag") for r in e.get("releases", [])]
        if len(set(tags)) != len(tags):
            errs.append(f"{code}: duplicate release tag")
        for rel in e.get("releases", []):
            if rel.get("tag") and rel.get("url") and e.get("repo") and not rel["url"].startswith(e["repo"]):
                errs.append(f"{code}: release {rel['tag']} url is not in the entry's repo")
        if e.get("status") == "stable" and e.get("approved_by_principal") is not True:
            errs.append(f"{code}: status 'stable' requires approved_by_principal: true (Evidence ≠ Authority)")

    # blocks
    blocks = index.get("blocks", [])
    for code, e in entries.items():
        if not re.fullmatch(r"æ\+[0-9A-F]{4,6}", code):
            continue
        n = code_int(code)
        b = next((b for b in blocks if code_int(b["first"]) <= n <= code_int(b["last"])), None)
        if b is None or not b.get("kinds"):
            errs.append(f"{code}: not in an allocated block")
        elif n >= 0x100 and e.get("kind") not in b["kinds"]:
            errs.append(f"{code}: kind {e.get('kind')!r} does not belong in block {b['name']!r}")

    # index == files
    rows = {r.get("code"): r for r in index.get("entries", [])}
    if len(rows) != len(index.get("entries", [])):
        errs.append("registry.json: duplicate codes in entries")
    for code in sorted(set(rows) | set(entries)):
        if code not in entries:
            errs.append(f"registry.json: {code} listed but registry/{fname(code)} is missing"); continue
        if code not in rows:
            errs.append(f"registry.json: {code} has a file but is not listed"); continue
        e, r = entries[code], rows[code]
        want = {"code": code, "name": e["name"], "kind": e["kind"], "status": e["status"],
                "licenses": [l["spdx"] for l in e["licenses"]], "repo": e.get("repo"), "url": e.get("url"),
                "file": f"registry/{fname(code)}", "approved_by_principal": e["approved_by_principal"]}
        for k, v in want.items():
            if r.get(k) != v:
                errs.append(f"registry.json: {code}.{k} is {r.get(k)!r}, entry says {v!r}")

    # stability against a base ref
    if base:
        _, old = load_entries(git_reader(base))
        for code, o in old.items():
            e = entries.get(code)
            if e is None:
                errs.append(f"{code}: removed — codes are never removed (deprecate instead)"); continue
            if e.get("kind") != o.get("kind"):
                errs.append(f"{code}: kind changed {o.get('kind')!r} -> {e.get('kind')!r} (codes are never reassigned)")
            if not set(o.get("aliases", [])) <= set(e.get("aliases", [])):
                errs.append(f"{code}: aliases removed — aliases only grow")
            if o.get("status") == "stable" and e.get("name") != o.get("name"):
                errs.append(f"{code}: stable name changed — add an alias instead")
            new_rel = {r.get("tag"): r for r in e.get("releases", [])}
            for r in o.get("releases", []):
                if new_rel.get(r.get("tag")) != r:
                    errs.append(f"{code}: release {r.get('tag')} removed or rewritten — release evidence only grows")
            if STATUS_RANK.get(e.get("status"), 0) < STATUS_RANK.get(o.get("status"), 0):
                errs.append(f"{code}: status moved backwards {o.get('status')} -> {e.get('status')}")
        print(f"stability: compared {len(old)} entr{'y' if len(old)==1 else 'ies'} against {base}")

    for x in errs:
        print("✗", x)
    if errs:
        print(f"FAIL · {len(errs)} problem(s)")
        return 1
    print(f"OK · {len(entries)} entries · codes {', '.join(sorted(entries, key=code_int))}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
