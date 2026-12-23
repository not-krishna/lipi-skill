# Lipi: Indian Localisation Skill for Claude Code and AI Agents

![Lipi, Indian localisation for AI agents. Your app speaks English, India does not](assets/hero.svg)

[![GitHub stars](https://img.shields.io/github/stars/not-krishna/lipi-skill?style=flat&logo=github&label=Star%20Lipi)](https://github.com/not-krishna/lipi-skill/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-7c3aed.svg)](skills/lipi/SKILL.md)
[![GitHub Developer Program](https://img.shields.io/badge/GitHub-Developer%20Program%20Member-181717.svg?logo=github)](https://docs.github.com/en/integrations/concepts/github-developer-program)
[![Listed in Awesome Agent Skills](https://sagargupta.online/awesome-skills/badge.svg)](https://github.com/Sagargupta16/awesome-skills)

**Your app speaks English. India does not.**

Lipi is a free, open source **Indian localisation skill for AI coding agents**. It teaches Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI and any SKILL.md compatible agent to audit and localise apps for India properly: Hindi, Malayalam, Tamil, Telugu, Kannada, Bengali and Marathi deep packs, all 22 scheduled languages mapped, local names, real addresses, rupee prices, UPI, PIN codes and Indian formats.

Translation converts words. Lipi roots your product in the place.

> If Lipi helps your app speak India, [star this repo](https://github.com/not-krishna/lipi-skill). Stars help native reviewers and Indian developers find the project.

Designers: Lipi also lives in Figma, see [Lipi for Figma](https://github.com/pixel-culture/lipi-figma). Plugin and skill are separate products, same pet. The plugin is for designers in Figma. This skill is for developers and AI agents in code.

## Quick start

Install Lipi in your project:

```bash
npx skills add not-krishna/lipi-skill
```

Then ask your agent, Hindi first:

```text
/lipi root, target: Uttar Pradesh, Hindi
```

Or audit first, with no file edits:

```text
/lipi audit, target: Kerala, Malayalam, tier 2 cities
```

No API key. No server. No account. Lipi is instructions, reference packs and validators your agent runs locally in your project.

## See it root: Hindi example

Before, generic Western mock data:

```text
John Doe
123 Main Street, Springfield
$12.99
12/24/2026
(555) 123-4567
```

After Lipi roots it for Uttar Pradesh, Hindi:

```text
प्रिया वर्मा
फ्लैट 5, हज़रतगंज, लखनऊ, उत्तर प्रदेश 226001
₹499
24 दिसंबर 2026
+91 98765 43210
priya.verma@okhdfcbank
```

What changed, and why it matters:

- **Language:** natural Hindi app phrasing in Devanagari, not literal word swaps. OTP, UPI and EMI stay as Indian apps actually keep them.
- **Names and addresses:** only from the target region pack. A Malayalam name in a Hindi demo is a bug, same as John Smith.
- **Money:** dollar becomes rupee with Indian grouping, ₹1,00,000 and lakh/crore words, believable Indian mock prices like ₹499, MRP and GST context where it fits. Real invoice amounts are flagged, never silently converted.
- **Formats:** day first dates, +91 phone, UPI ID, 6 digit PIN matching the city, km, kg, litre and °C.
- **Safety:** keys, placeholders, variables and ICU syntax never break. Unknown or risky strings go to a needs-review list instead of a guessed translation.

## How Lipi works

Lipi has two modes. Pick audit when you want a report. Pick root when you want the changes made.

### 1. Audit mode: report only, edits nothing

```text
/lipi audit, target: Tamil Nadu, Tamil
```

Your agent reads your codebase, string files, website or pasted copy and reports:

1. Western leftovers: names, addresses, ZIP codes, dollar prices, US dates, imperial units.
2. Terms that will not land, with the word people actually say locally.
3. Language mix: where native script, Hinglish, Tanglish, Manglish or English fits your audience.
4. Cultural mismatches, regional and specific: Onam is Kerala, Pongal is Tamil Nadu, Durga Puja is Bengal. Never generic India.
5. Script and layout risks: text expansion, font support, line height, truncation, right-to-left layout for Urdu, Kashmiri and Sindhi.

You get a readiness score out of 100 and a fix list: fix first, fix later, optional.

### 2. Root mode: makes the changes

```text
/lipi root, target: Maharashtra, Marathi
```

Your agent edits your real i18n files, JSON, ARB, strings.xml, Localizable.strings or PO, and then proves the work:

- `check_placeholders.py` verifies keys and placeholders survived translation.
- `check_india_formats.py` flags western leftovers: `$`, USD, western number grouping, US dates, ZIP, US phone, imperial units, John Smith, Springfield.
- The summary lists what changed per file, validator results, and every string that needs native review.

Root never overwrites your source language unless you explicitly ask.

## Use Lipi in Claude Code

Claude Code reads skills from `.claude/skills/` in your project, or `~/.claude/skills/` for every project.

Install for Claude Code only:

```bash
npx skills add not-krishna/lipi-skill -a claude-code
```

Install globally, for all your projects:

```bash
npx skills add not-krishna/lipi-skill -a claude-code -g
```

Then open Claude Code in your project and run:

```text
/lipi audit, target: Uttar Pradesh, Hindi
```

Claude loads the Lipi instructions and the Hindi reference pack, audits your app, and reports. When you are ready for edits:

```text
/lipi root, target: Uttar Pradesh, Hindi
```

Tip: add a `lipi.config.json` to your project with your state, language and audience, and Lipi will use it every run instead of asking.

## Use Lipi in Claude

Claude Code is the coding agent, and it is the best home for Lipi because it can read and edit your project files. In Claude chat or Claude Projects, where custom skills or project instructions are supported on your plan, add the contents of `skills/lipi/SKILL.md` plus the target language pack from `skills/lipi/references/`, then ask:

```text
Use Lipi. Audit this copy for Uttar Pradesh, Hindi. Report only, do not rewrite yet.
```

Chat can audit pasted copy and screenshots. For editing real locale files with validators, use Claude Code or another coding agent.

## Use Lipi in other AI agents

Lipi follows the open SKILL.md agent skill format, so the same folder works across agents:

| Agent | Install | Invoke |
| --- | --- | --- |
| Claude Code | `npx skills add not-krishna/lipi-skill -a claude-code` | `/lipi audit, target: Kerala, Malayalam` |
| Codex | `npx skills add not-krishna/lipi-skill -a codex` | `$lipi audit, target: Kerala, Malayalam` |
| Cursor | `npx skills add not-krishna/lipi-skill -a cursor` | `/lipi audit, target: Kerala, Malayalam` |
| GitHub Copilot | `npx skills add not-krishna/lipi-skill -a github-copilot` | `/lipi audit, target: Kerala, Malayalam` |
| Gemini CLI | `npx skills add not-krishna/lipi-skill -a gemini-cli` | Ask for a Lipi audit with your target |
| Any SKILL.md agent | Copy `skills/lipi` into your agent skills directory | Ask for Lipi by name |

Manual install also works everywhere: copy the `skills/lipi` folder, keep its name, and put it where your agent looks for skills, for example `.claude/skills/lipi/` for Claude Code or `.agents/skills/lipi/` for Codex and Cursor.

## Languages: 7 deep packs, all 22 scheduled languages mapped

Deep packs, with a 1,028 entry phrasebook, confidence levels, local names, cities and localities with PIN codes:

- Hindi, हिन्दी
- Malayalam, മലയാളം
- Tamil, தமிழ்
- Telugu, తెలుగు
- Kannada, ಕನ್ನಡ
- Bengali, বাংলা
- Marathi, मराठी

All 22 scheduled languages and every state and union territory are mapped in the India overview, with 15 more packs planned. For a planned language, Lipi still applies universal Indian formats, rupee, UPI, PIN, dates and units, and marks every translated string needs native review. It never presents planned pack output as native quality.

## Works with GitHub: Lipi Action

<!-- On commit: place the official, unmodified GitHub mark from https://github.com/logos at assets/github-mark.svg, black or white only, smaller than the Lipi name, linked to the Lipi Action repo. It identifies GitHub integration only. Do not recolour, modify, combine into a co-branded logo, or imply GitHub endorsement. -->

Lipi also integrates with GitHub through [Lipi Action](https://github.com/not-krishna/lipi-action), a GitHub Action that checks Indic localisation in CI on every pull request: missing locale keys, placeholder mismatch, English leftovers, and an India readiness score per language in the job summary.

```yaml
name: Lipi India readiness
on: [pull_request]
jobs:
  lipi:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: not-krishna/lipi-action@v1
        with:
          locales-dir: locales
          languages: hi,ml,ta,te,kn,bn,mr
          strict: false
```

The maintainer is a registered [GitHub Developer Program](https://docs.github.com/en/integrations/concepts/github-developer-program) member. Lipi is an independent open source project by Pixel Culture and is not endorsed by GitHub.

## Why not just use machine translation?

Machine translation converts words. It keeps John Doe, Springfield, $12.99 and 12/24/2026, and it breaks placeholders. Lipi fixes the whole product surface: language, names, addresses, money, phone, UPI, dates, festivals, food, imagery and layout risk, region by region. India is never one locale.

## FAQ

### Is Lipi free?

Yes. MIT licensed, no API key, no server, runs inside your own agent.

### Which languages does Lipi support?

Seven deep packs today: Hindi, Malayalam, Tamil, Telugu, Kannada, Bengali and Marathi. All 22 scheduled languages are mapped, 15 packs planned with native review.

### Does Lipi work with React, Next.js, Flutter, Android and iOS?

Yes, through your agent. Lipi works on your real i18n files: JSON for web and React, ARB for Flutter, strings.xml for Android, Localizable.strings for iOS, and PO files. Keys and placeholders are validated after editing.

### Will Lipi change my English source files?

No. Root mode writes the target language and never overwrites the source language unless you explicitly ask. Audit mode edits nothing at all.

### Is the translation native quality?

Deep pack phrases carry confidence levels, and risky strings go to needs-review instead of being guessed. Planned languages are marked needs native review. Native speaker review is the highest value contribution to this project.

### How is Lipi Skill different from Lipi for Figma?

Lipi Skill is for developers and AI agents working in code. Lipi for Figma is a separate plugin for designers localising Figma frames. Same pet, same brain, different products.

## Contribute: native reviewers wanted

Native review is the highest value contribution. Pick a `good first issue` or `native-review` issue, confirm phrases in your language, add localities and names, or claim one of the 15 planned language packs. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Star Lipi

If Lipi helped your app speak India, [star the repo](https://github.com/not-krishna/lipi-skill). It takes two seconds, helps native reviewers find the project, and tells us which language pack to build next. Tell us your language in an issue after starring.

MIT, by [Pixel Culture](https://github.com/pixel-culture), an Indian design studio building open source tools rooted in Indian languages and culture. Support: to.nandhukrishna@gmail.com
