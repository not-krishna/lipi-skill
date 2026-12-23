# Lipi: Indian Localisation Skill for AI Agents

![Lipi, your app speaks English, India does not](assets/hero.svg)

**Your app speaks English. India does not.**

Lipi roots your app in India. An agent skill that audits a product for an Indian audience and localises it properly: right language, right terms, local names, real addresses, local formats. Translation converts words. Lipi makes your product feel born in the place.

Designers: Lipi also lives in Figma, see [lipi-figma](https://github.com/pixel-culture/lipi-figma). Plugin and skill are separate products, same pet.

## Install

```bash
npx skills add not-krishna/lipi-skill
```

Or copy `skills/lipi` into your agent skills directory. Claude Code and any SKILL.md agent. No API key, no server.

## See it root, Hindi first

```
/lipi root, target: Uttar Pradesh, Hindi
```

Before: John Doe, 123 Main Street, Springfield, $12.00, 12/25/2026
After: Aarav Sharma, 14 MG Road, Lucknow, Uttar Pradesh 226001, Rs 999, 25/12/2026, greeting in Devanagari, phone and UPI localised, OTP and UPI kept as Indian apps keep them.

```
/lipi audit, target: Kerala, Malayalam, tier 2 cities
```

Audit reports readiness score and fix list, edits nothing. Root makes changes in your real i18n files, keys and placeholders never break, risky strings go to needs-review.

## GitHub integration, Lipi Action

Check Indic localisation in CI on every PR: missing keys, placeholder mismatch, English leftovers, India readiness score.

```yaml
- uses: not-krishna/lipi-action@v1
  with:
    locales-dir: locales
    languages: hi,ml,ta,te,kn,bn,mr
    strict: false
```

## Inside

7 deep packs: Hindi, Malayalam, Tamil, Telugu, Kannada, Bengali, Marathi. 614 phrasebook entries with confidence levels. All 22 scheduled languages and every state mapped, 15 packs planned.

## Contribute

Native review is the highest value contribution. Pick `good first issue` or `native-review`, confirm phrases in your language, add localities and names, or claim a language pack. See CONTRIBUTING.md.

If Lipi helped your app speak India, star the repo. It helps native reviewers find the project.

MIT, by [Pixel Culture](https://github.com/pixel-culture).
