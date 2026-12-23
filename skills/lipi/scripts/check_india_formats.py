#!/usr/bin/env python3
"""Flag Western leftovers in Indian localised string files. Usage: check_india_formats.py TARGET.json"""
import json, re, sys
RULES = [
 ("dollar_currency", re.compile(r"\$\s?\d|\bUSD\b|\bcents?\b", re.I), "use ₹ with Indian grouping"),
 ("western_grouping", re.compile(r"(?<![\d,])(?:\d{3},\d{3}|\d{1,3}(?:,\d{3}){2,})(?![\d,])"), "use lakh/crore grouping 1,00,000"),
 ("million_billion", re.compile(r"\b(million|billion)\b", re.I), "use lakh/crore"),
 ("us_date", re.compile(r"\b(0?[1-9]|1[0-2])/(3[01]|[12]\d|0?[1-9])/(19|20)\d\d\b"), "day first 23/12/2026"),
 ("zip_code", re.compile(r"\bZIP\b|\b[A-Z]{2}\s\d{5}\b"), "use 6 digit PIN matching city"),
 ("us_phone", re.compile(r"\+1[\s-]?\(?\d{3}\)?|\(\d{3}\)\s?\d{3}-\d{4}"), "use +91 98765 43210"),
 ("imperial_units", re.compile(r"\b(miles?|pounds?|lbs?|ounces?|gallons?|fahrenheit)\b|°F", re.I), "use km, kg, litre, °C"),
 ("western_name", re.compile(r"\b(John Smith|Jane Doe|John Doe)\b"), "use target pack local name"),
 ("western_place", re.compile(r"\b(Springfield|Evergreen Terrace|Thanksgiving)\b", re.I), "use local city, locality, festival"),
]
def flat(o, p="", out=None):
    out = {} if out is None else out
    for k, v in o.items():
        key = f"{p}.{k}" if p else k
        flat(v, key, out) if isinstance(v, dict) else out.__setitem__(key, str(v))
    return out
def check(data):
    problems = []
    for key, value in flat(data).items():
        for name, rx, fix in RULES:
            if rx.search(value):
                problems.append({"key": key, "type": name, "value": value, "fix": fix})
    return problems
if __name__ == "__main__":
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    problems = check(data)
    for p in problems: print(f"{p['key']}: {p['type']}: {p['value']!r} -> {p['fix']}")
    print(f"{len(problems)} western leftover(s)")
    sys.exit(1 if problems else 0)
