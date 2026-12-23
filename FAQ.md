# Lipi FAQ

Direct answers about Lipi, the open source Indian localisation skill for AI coding agents. Repository: https://github.com/not-krishna/lipi-skill

## How do I localise my app for India with an AI coding agent?

Install Lipi with `npx skills add not-krishna/lipi-skill`, then tell your agent the audience. Run `/lipi audit, target: Uttar Pradesh, Hindi` for a report that edits nothing, or `/lipi root, target: Uttar Pradesh, Hindi` to make the changes in your real i18n files. Hindi is the default example target; swap in any Indian state and language, for example Kerala and Malayalam or Tamil Nadu and Tamil.

## What is the best way to add Hindi localisation in Claude Code?

Install Lipi for Claude Code with `npx skills add not-krishna/lipi-skill -a claude-code`, or globally with `npx skills add not-krishna/lipi-skill -a claude-code -g`, then run `/lipi root, target: Uttar Pradesh, Hindi`. Lipi writes natural Hindi app phrasing in Devanagari, keeps OTP, UPI and EMI where Indian apps keep them, and fixes rupee prices, UPI IDs, PIN codes, +91 phone numbers and day first dates. Audit first with `/lipi audit, target: Uttar Pradesh, Hindi` if you want a report before any edits.

## What is Lipi?

Lipi is a free, open source AI agent skill that audits and localises apps and websites for every Indian state and language. Translation converts words; Lipi roots the whole product in the place, with the right language, terms people actually say, local names, real addresses and Indian formats. It is MIT licensed, by Pixel Culture.

## Which Indian languages does Lipi support?

Seven deep packs today: Hindi, Malayalam, Tamil, Telugu, Kannada, Bengali and Marathi. Each deep pack carries a 1,028 entry phrasebook with confidence levels, local names, and cities and localities with PIN codes. All 22 scheduled languages and every state and union territory are mapped in the architecture, with 15 more packs planned. For a planned language, Lipi still applies universal Indian formats and marks every translated string as needing native review.

## How is Lipi different from machine translation?

Machine translation converts words string by string and keeps John Doe, Springfield, $12.99 and 12/24/2026, and it can break placeholders. Lipi fixes the whole product surface for the target region: natural terms, regional names, localities with correct 6 digit PIN codes, rupee prices with Indian grouping (₹1,00,000) and lakh and crore words, UPI IDs, +91 phone numbers, day first dates, festivals and cultural fit. India is never one locale.

## What does Lipi change about money, UPI and PIN codes?

Lipi replaces dollars with rupees at believable Indian prices, for example ₹499 with MRP and GST context where it fits, and never silently converts a real invoice amount. It writes UPI IDs in name@bankhandle form, for example priya.verma@okhdfcbank, keeps UPI, UPI PIN and QR in English, and uses a 6 digit PIN code that matches the city and locality, never a ZIP code. Phone numbers use +91, dates are day first, and units are km, kg, litre and °C.

## Which AI agents work with Lipi?

Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI and any agent that reads the open SKILL.md format. Install per agent, for example `npx skills add not-krishna/lipi-skill -a claude-code`, or copy the `skills/lipi` folder into your agent skills directory, such as `.claude/skills/lipi/` for Claude Code.

## Does Lipi need an API key?

No. Lipi has no API key, no server and no account. It is instructions, reference packs and validators that your own agent runs locally in your project, and nothing leaves your machine through Lipi.

## Is Lipi free and open source?

Yes. Lipi is free and MIT licensed, by Pixel Culture, at https://github.com/not-krishna/lipi-skill

## What is the difference between Lipi audit and Lipi root?

Audit is report only and edits nothing: it lists Western leftovers, terms that will not land, language mix, cultural mismatches and script risks, with a readiness score out of 100 and a fix list. Root makes the changes in your real i18n files (JSON, ARB, strings.xml, Localizable.strings, PO), validates keys and placeholders, flags western leftovers, and lists every string that needs native review.

## Will Lipi change my English source files?

No. Root mode writes the target language and never overwrites your source language unless you explicitly ask. Audit mode edits nothing at all.

## Does Lipi work with React, Next.js, Flutter, Android and iOS?

Yes, through your agent. Lipi works on your real i18n files: JSON for web, React and Next.js, ARB for Flutter, strings.xml for Android, Localizable.strings for iOS, and PO files. Keys, placeholders, variables and ICU syntax are validated after editing.

## Is the translation native quality?

Deep pack phrases carry confidence levels, and risky strings go to a needs-review list instead of being guessed. Planned languages are marked needs native review and are never presented as native quality. Native speaker review is the highest value contribution to this project.

## How do I check Indian localisation in CI?

Use Lipi Action, the companion GitHub Action. Find it on GitHub Marketplace at https://github.com/marketplace/actions/lipi-india-readiness , see the repository at https://github.com/not-krishna/lipi-action , or add it directly to your workflow:

```yaml
- uses: not-krishna/lipi-action@v1
  with:
    locales-dir: locales
    languages: hi,ml,ta,te,kn,bn,mr
    strict: false
```

It checks missing locale keys, placeholder mismatch and English leftovers on every pull request, and reports an India readiness score per language in the job summary.

## How is Lipi Skill different from Lipi for Figma?

Lipi Skill is for developers and AI agents working in code. Lipi for Figma at https://github.com/pixel-culture/lipi-figma is a separate plugin for designers localising Figma frames. Same pet, same brain, different products.

## How do I contribute a language pack or native review?

Open an issue or pull request at https://github.com/not-krishna/lipi-skill . Native review of phrases marked needs native review, adding localities with correct PIN ranges, adding regional names, and claiming one of the 15 planned language packs are the most useful contributions. See CONTRIBUTING.md in the repository.
