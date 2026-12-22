#!/usr/bin/env python3
"""Compare source and target JSON string files for Lipi root mode.

Reports missing keys, extra keys, empty values and placeholder
mismatches. Placeholders understood: {name}, {{name}}, %s, %d,
%1$s style positional, and ICU MessageFormat arguments such as
{count, plural, one {# item} other {# items}} (argument name checked).
Nested JSON objects are flattened with dot keys. Stdlib only.

Usage: check_placeholders.py SOURCE.json TARGET.json [--json]
Exit codes: 0 clean, 1 problems found, 2 usage or file error.
"""
import json, re, sys
from collections import Counter

ICU_ARG = re.compile(r"\{\s*([A-Za-z_][A-Za-z0-9_]*)\s*(?:,|\})")
DOUBLE_BRACE = re.compile(r"\{\{\s*([A-Za-z_][A-Za-z0-9_]*)\s*\}\}")
PRINTF = re.compile(r"%(?:(\d+)\$)?([sdif])")
ESCAPED_PERCENT = "%%"

def flatten(obj, prefix=""):
    out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            key = f"{prefix}.{k}" if prefix else str(k)
            out.update(flatten(v, key))
    else:
        out[prefix] = obj
    return out

def placeholders(text):
    if not isinstance(text, str):
        return Counter()
    found = Counter()
    rest = text
    for m in DOUBLE_BRACE.finditer(text):
        found["{{" + m.group(1) + "}}"] += 1
    rest = DOUBLE_BRACE.sub("", rest)
    for m in ICU_ARG.finditer(rest):
        found["{" + m.group(1) + "}"] += 1
    cleaned = rest.replace(ESCAPED_PERCENT, "")
    for m in PRINTF.finditer(cleaned):
        # %s and %1$s are the same slot family; keep position when present
        found["%" + (m.group(1) + "$" if m.group(1) else "") + m.group(2)] += 1
    return found

def check(source, target):
    src, tgt = flatten(source), flatten(target)
    problems = []
    for key in sorted(src):
        if key not in tgt:
            problems.append({"key": key, "type": "missing_key"})
            continue
        if isinstance(src[key], str) and isinstance(tgt[key], str) and tgt[key].strip() == "" and src[key].strip() != "":
            problems.append({"key": key, "type": "empty_value"})
            continue
        sp, tp = placeholders(src[key]), placeholders(tgt[key])
        # positional vs plain printf equivalence: %1$s satisfies %s
        norm = lambda c: Counter({re.sub(r"^%\d+\$", "%", k): v for k, v in c.items()})
        if norm(sp) != norm(tp):
            problems.append({"key": key, "type": "placeholder_mismatch",
                             "source": sorted(sp.elements()), "target": sorted(tp.elements())})
    for key in sorted(tgt):
        if key not in src:
            problems.append({"key": key, "type": "extra_key"})
    return problems

def main(argv):
    args = [a for a in argv[1:] if a != "--json"]
    if len(args) != 2:
        print(__doc__.strip()); return 2
    try:
        source = json.loads(open(args[0], encoding="utf-8").read())
        target = json.loads(open(args[1], encoding="utf-8").read())
    except (OSError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr); return 2
    problems = check(source, target)
    if "--json" in argv:
        print(json.dumps({"ok": not problems, "problems": problems}, ensure_ascii=False, indent=2))
    elif not problems:
        print("OK: keys, values and placeholders match.")
    else:
        for p in problems:
            extra = f" source={p['source']} target={p['target']}" if p["type"] == "placeholder_mismatch" else ""
            print(f"{p['type']}: {p['key']}{extra}")
        print(f"{len(problems)} problem(s) found.")
    return 0 if not problems else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
