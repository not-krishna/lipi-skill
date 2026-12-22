# Lipi: Indian Localisation Skill for AI Agents

Lipi roots your app in India. It is an agent skill that audits a product for an Indian audience and localises it properly: right language, right terms, local names, real addresses, local formats. Translation converts words. Lipi makes your product feel born in the place.

Designers: Lipi also lives in Figma, see [lipi-figma](https://github.com/pixel-culture/lipi-figma).

## How it works

Tell your agent the audience. Lipi does the rest.

```
/lipi audit, target: Kerala, Malayalam, tier 2 cities
/lipi root, target: Tamil Nadu, Tamil
```

**Audit** reads your app or website and reports what will not land: Western names and addresses, wrong formats, English terms nobody says, where native script or a romanised mix fits, cultural mismatches, script and layout risks. You get a readiness score and a fix list. Nothing is edited.

**Root** makes the changes: full translation with natural app phrasing, local names, real localities with correct PIN, local dates, currency and units, inside your real i18n files. Keys and placeholders never break. Risky strings go to a needs-review list instead of being guessed.

## Installation

```bash
npx skills add pixel-culture/lipi-skill
```

Or copy the `skills/lipi` folder into your agent's skills directory. Works with Claude Code and any agent that reads `SKILL.md`. No API key, no server. Your agent does the thinking, Lipi brings the knowledge.

## What's inside

| Language | Script | Pack |
|---|---|---|
| Malayalam | Malayalam | Deep: 614 phrases, names, localities |
| Hindi | Devanagari | Deep |
| Tamil | Tamil | Deep |
| Telugu | Telugu | Deep |
| Kannada | Kannada | Deep |
| Bengali | Bengali | Deep |
| Marathi | Devanagari | Deep |
| 15 more scheduled languages | Various | Planned, contributions welcome |

Every state and union territory is a valid target. See `skills/lipi/references/india-overview.md` for the full map.

## Philosophy

India is not one locale. A product for Kochi and a product for Kanpur differ in language, terms, names, food, festivals and formats. Lipi treats the state and audience as the unit, keeps English loanwords where Indian apps keep them (OTP, UPI, delivery), and marks every phrase with a confidence level. Native speakers decide; Lipi says so openly.

## Contribute

Lipi grows language by language, and the people who speak each language are the experts. Easy first contributions, no setup needed:

- **Native review a phrase.** Pick phrases marked needs native review in your language, confirm or correct them. Fifteen minutes, real impact.
- **Add localities.** Real neighbourhoods and correct PIN ranges for your city, so addresses feel born there.
- **Add names.** Common regional names in native script and latin, fictional as persons.
- **Claim a language pack.** Fifteen scheduled languages are planned and unclaimed. Open a language pack issue and build yours.
- **Fix data.** A wrong PIN, an unnatural term, a festival note that misses your region.

Good first issues are labelled `good first issue`, `native-review` and `language-pack`. Start with [CONTRIBUTING.md](CONTRIBUTING.md), it walks through adding a pack step by step. Every contributor is credited, and maintainers respond to issues and pull requests within a few days.

## License

MIT, by [Pixel Culture](https://github.com/pixel-culture).

## FAQ

**What is Lipi?**
Lipi is an open source AI agent skill for Indian localisation. It audits apps and websites for a target Indian state and language, then localises them with natural translation, local names, real addresses and Indian formats.

**Which Indian languages does Lipi support?**
Deep packs for Malayalam, Hindi, Tamil, Telugu, Kannada, Bengali and Marathi, with all 22 scheduled Indian languages and every state and union territory in the architecture. More packs are added by the community.

**How is Lipi different from machine translation?**
Machine translation converts words string by string. Lipi roots the whole product: terms people actually say, regional names, localities with correct PIN codes, lakh and crore number grouping, Indian date order, and cultural fit for the target audience.

**Which AI agents work with Lipi?**
Claude Code and any agent that reads the SKILL.md format, including Codex and Cursor style skill folders.

**Does Lipi need an API key?**
No. There is no server and no key. Your own agent does the thinking, Lipi brings the localisation knowledge, phrasebook and safety rules, and nothing leaves your machine through Lipi.

**Is Lipi free and open source?**
Yes, MIT licensed, by Pixel Culture. The designer sibling, Lipi for Figma, is at github.com/pixel-culture/lipi-figma.
