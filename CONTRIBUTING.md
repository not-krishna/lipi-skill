# Contributing to Lipi Skill

The best first contribution is a language pack, or a native-speaker pass on phrases marked needs native review. Native speakers decide; that is the whole quality model.

## Add or deepen a language pack

1. Check [india-overview.md](skills/lipi/references/india-overview.md) for pack status. Open an issue naming the language and region you will cover, so two people do not duplicate work.
2. Follow the structure of a deep pack, for example [malayalam.md](skills/lipi/references/malayalam.md): format notes, do/do-not notes, local names in native script and latin, cities and localities with real PINs, address examples, sample sentences, then phrases grouped by category.
3. Phrases: translate the way real apps in your language phrase it, short and respectful, keeping loanwords apps keep (OTP, UPI, offer, delivery). Mark every phrase standard, good, or needs native review. Honest marks beat confident guesses.
4. Names and addresses must be realistic for the region and fictional as persons: common regional names, real localities, PINs from the correct range. Never use a real person's name with a real address or phone.
5. Cultural notes must be regional, not generic: festivals, food, terms, register, romanised mix usage, script pitfalls.

## Improve existing packs

- Native review: pick phrases marked needs native review in your language, confirm or correct them, and say in the pull request that you are a native speaker and which region you speak from.
- Data fixes: a wrong PIN, an unnatural name, a locality that moved. Small and exact is perfect.

## Code contributions

- The validator is stdlib-only Python: `skills/lipi/scripts/check_placeholders.py`. Keep it dependency free and add a test in `tests/` for every behaviour change.
- Packs regenerate from the Lipi Figma phrasebook with `scripts/generate_packs.py`. Do not hand-edit generated phrase tables; fix the source data or the generator.

## Ground rules

- No em dash character in any file. Use commas, colons, periods or plain hyphens.
- India is never one locale. Name the state, language, script and audience in every example.
- Be kind in reviews. Language is identity; corrections are gifts.
