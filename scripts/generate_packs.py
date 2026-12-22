#!/usr/bin/env python3
"""Regenerate Lipi Skill reference packs from the Lipi Figma plugin brain.

Source: ~/workspace/figma-plugins/lipi/src/lib/{phrasebook,datasets}.ts
Override with LIPI_PLUGIN_SRC=/path/to/src/lib.
Requires Node 22.6+ (type stripping) to read the TypeScript datasets.
Outputs: skills/lipi/references/<language>.md and references/data/lipi-data.json
"""
import json, os, re, subprocess, sys, tempfile
from collections import Counter, OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(os.environ.get("LIPI_PLUGIN_SRC", Path.home() / "workspace/figma-plugins/lipi/src/lib"))
REF = ROOT / "skills/lipi/references"
LANGS = [("ml","malayalam","Malayalam","മലയാളം","Malayalam","Kerala, Lakshadweep, Mahe (Puducherry)"),
("hi","hindi","Hindi","हिन्दी","Devanagari","Delhi, Uttar Pradesh, Rajasthan, Madhya Pradesh, Bihar, Chhattisgarh, Jharkhand, Haryana, Himachal Pradesh, Uttarakhand"),
("ta","tamil","Tamil","தமிழ்","Tamil","Tamil Nadu, Puducherry"),
("te","telugu","Telugu","తెలుగు","Telugu","Andhra Pradesh, Telangana"),
("kn","kannada","Kannada","ಕನ್ನಡ","Kannada","Karnataka"),
("bn","bengali","Bengali","বাংলা","Bengali","West Bengal, Tripura, Barak Valley (Assam)"),
("mr","marathi","Marathi","मराठी","Devanagari","Maharashtra, Goa")]
CONF = {1:"standard",0.8:"good",0.6:"needs native review"}
NOTES = {
"ml":(["Keep English loanwords apps keep: OTP, UPI, offer, delivery, cart, recharge.","Manglish (romanised Malayalam) fits chat, comments and youth casual copy; use Malayalam script for UI, forms, money and trust copy.","Respectful form is the safe default for strangers and elders; casual form only for youth brands that already speak that way."],
["Do not translate brand names, OTP, UPI or PIN.","Do not use bookish literary Malayalam for buttons; short app phrasing wins.","Watch chillu letters and line height; Malayalam needs generous leading."]),
"hi":(["Hinglish fits casual, youth and commerce copy in much of the Hindi belt; Devanagari for forms, money, government and trust copy.","Use respectful aap forms by default; tum only for youth brands.","Keep OTP, UPI, offer, delivery, recharge in English as apps do."],
["Do not force pure Sanskritised Hindi; it reads distant.","Do not mix Devanagari and roman Hindi randomly in one screen; pick a register per surface.","Check gender agreement on verbs and adjectives."]),
"ta":(["Tanglish is common in chat and social copy; Tamil script for UI, forms, money and trust copy.","Tamil users notice vocabulary purity; prefer established Tamil terms over Hindi loanwords.","Long words are normal; give buttons room and test truncation early."],
["Do not import Hindi-belt terms or festivals as defaults.","Do not shrink font to fit Tamil; redesign the container.","Avoid over-formal literary Tamil for everyday actions."]),
"te":(["Tenglish appears in casual and social copy; Telugu script for UI, forms, money and trust copy.","Respectful meeru forms are the safe default.","Hyderabad and Andhra usage differ in places; name the target region when it matters."],
["Do not assume Hyderabad slang works across Andhra Pradesh.","Do not literal-translate English idioms; use the phrasebook phrasing.","Check conjunct rendering and line height in the chosen font."]),
"kn":(["Kanglish appears in Bengaluru casual copy; Kannada script for UI, forms, money and trust copy.","Bengaluru is multilingual; do not assume every Karnataka user is in Bengaluru.","Respectful neevu forms by default."],
["Do not use Hindi or Tamil loanwords where a Kannada app term exists.","Do not treat Bengaluru English-heavy copy as the Karnataka default.","Test ottakshara conjuncts in the font before shipping."]),
"bn":(["Banglish appears in chat and social copy; Bengali script for UI, forms, money and trust copy.","Kolkata and Tripura usage is close; still name the target state.","Respectful apni forms by default; tumi only for youth or intimate brands."],
["Do not use Hindi-belt defaults for food, festivals or terms.","Do not mix Assamese assumptions into Bengali copy.","Check conjuncts and matra rendering in the font."]),
"mr":(["Marathi and Hindi share Devanagari; vocabulary is not interchangeable, always use the Marathi pack.","Minglish or roman Marathi appears in casual copy; Devanagari for UI, forms, money and trust copy.","Pune and Mumbai usage differ in slang; name the city tier and region."],
["Do not reuse Hindi strings because the script matches.","Do not force Sanskritised Marathi for everyday actions.","Check the ळ letter renders in the chosen font."]),
}

def load_source():
    with tempfile.TemporaryDirectory() as td:
        pb = (SRC/"phrasebook.ts").read_text(encoding="utf-8")
        pb = re.sub(r'import[^;]+;\n', '', pb)
        pb = re.sub(r'export type PhraseCategory =.*?;\n', '', pb, flags=re.S)
        pb = re.sub(r'type Row =.*?;\n', '', pb)
        pb = re.sub(r'const ROWS: Row\[\] =', 'export const ROWS =', pb)
        pb = pb.split('const LANG_ORDER')[0]
        Path(td,"phrasebook.mjs").write_text(pb, encoding="utf-8")
        script = f"""
import {{ LANGUAGES, CITY_LOCALITIES }} from {json.dumps(str(SRC/'datasets.ts'))};
import {{ ROWS }} from {json.dumps(str(Path(td,'phrasebook.mjs')))};
console.log(JSON.stringify({{languages:LANGUAGES, localities:CITY_LOCALITIES, rows:ROWS}}));
"""
        out = subprocess.run(["node","--input-type=module","-e",script], capture_output=True, text=True)
        if out.returncode: sys.exit(out.stderr)
        return json.loads(out.stdout)

def esc(s): return str(s).replace("|","\\|").replace("\n"," ")

def main():
    data = load_source(); rows = data["rows"]
    by_code = {l["code"]:l for l in data["languages"]}
    order = [c for c,*_ in LANGS]
    phrases = [{"en":r[0],"category":r[1],"confidence":r[2],
                "confidence_label":CONF.get(r[2],"needs native review"),
                "translations":dict(zip(order,r[3:10]))} for r in rows]
    bundle = {"source":"lipi-figma phrasebook and datasets","phrase_count":len(phrases),
              "categories":dict(Counter(p["category"] for p in phrases)),
              "phrases":phrases,"languages":data["languages"],"localities":data["localities"]}
    (REF/"data").mkdir(parents=True, exist_ok=True)
    (REF/"data/lipi-data.json").write_text(json.dumps(bundle,ensure_ascii=False,indent=1),encoding="utf-8")
    for idx,(code,slug,name,native,script,regions) in enumerate(LANGS):
        lang = by_code[code]; dos,donts = NOTES[code]
        conf = Counter(p["confidence_label"] for p in phrases)
        lines = [f"# {name} pack ({native})","",
        f"Deep pack. Script: {script}. Main regions: {regions}.",
        f"Phrases: {len(phrases)} ({conf['standard']} standard, {conf['good']} good, {conf['needs native review']} needs native review). Names: {len(lang['names'])}. Cities: {len(lang['cities'])}. Localities: {sum(len(x) for x in data['localities'][code])}.","",
        "## Format notes",
        "- Currency: rupee symbol with Indian grouping, for example ₹1,00,000 (lakh) and ₹1,00,00,000 (crore). Never $ or western grouping for Indian users.",
        "- Dates: day first, for example 22/12/2026 or 22 Dec 2026. Never MM/DD/YYYY.",
        "- Phone: +91 followed by a 10 digit mobile, grouped 98765 43210. Landlines carry the STD code.",
        "- Address order: house or flat, street, locality, city, state, PIN (6 digits).",
        "- Time: 12 hour with am/pm is common in consumer apps; keep IST context where relevant.","",
        "## Do"] + [f"- {d}" for d in dos] + ["","## Do not"] + [f"- {d}" for d in donts] + [
        "","## Local names (native script)"] + [f"- {n}" for n in lang["names"]] + [
        "","## Local names (latin, for usernames and emails)"] + [f"- {n}" for n in lang["latinNames"]] + [
        "","## Cities and localities with PIN","",
        "| City | State | City PIN | Localities (area, PIN) |","|---|---|---|---|"]
        for ci,city in enumerate(lang["cities"]):
            locs = "; ".join(f"{a} {p}" for a,p in data["localities"][code][ci])
            lines.append(f"| {esc(city['city'])} | {esc(city['state'])} | {city['pin']} | {esc(locs)} |")
        lines += ["","## Address examples"] + [
            f"- {a['line']}, {a['area']}, {a['city']}, {a['state']} {a['pin']}" for a in lang["addresses"]]
        lines += ["","## Sample sentences"] + [f"- {s}" for s in lang["sentences"]+lang["longStrings"]]
        lines += ["","## Phrases",
        "Confidence: standard means established app phrasing, good means usable with native review welcome, needs native review means do not ship without a native speaker pass."]
        cats = OrderedDict()
        for p in phrases: cats.setdefault(p["category"],[]).append(p)
        for cat,items in cats.items():
            lines += ["",f"### {cat} ({len(items)})","","| English | "+name+" | Confidence |","|---|---|---|"]
            for p in items:
                lines.append(f"| {esc(p['en'])} | {esc(p['translations'][code])} | {p['confidence_label']} |")
        (REF/f"{slug}.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
        print(slug, len(phrases), "phrases,", len(lang["names"]), "names,", len(lang["cities"]), "cities")
    print("total phrases", len(phrases), "categories", len(bundle["categories"]))

if __name__ == "__main__": main()
