# Lipi audit: fictional property-search app for Maharashtra

**Target:** Maharashtra, Marathi (Devanagari), Mumbai metropolitan urban mobile users, especially buyers aged 25 to 55 comparing homes and requesting a viewing.

**Input:** [en.json](en.json). **Rooted output:** [mr.json](mr.json). Both contain the same 33 string keys. This is a synthetic example, not a live listing, a person's real address, a confirmed appointment or a price quotation. No payment or property purchase is performed.

## Source readiness: 28/100

Illustrative editorial audit score, not a validator metric or user-study result. The strings are externalised and the workflow distinguishes a viewing request from a confirmed appointment, but the locale is a Western template. The scoring dimensions are structure and placeholders (20/20), local language (0/20), regional names and locality (0/25), Indian formats (0/25), and contextual workflow (8/10). The rooted output still requires Marathi native review and device/layout testing, so it is not scored as production-ready.

## Fix first

| Key | Finding in the English source | Rooted decision and reason |
|---|---|---|
| `search.location` | ZIP code and US neighborhood terminology | Use PIN code and परिसर (locality). A six-digit Indian PIN is appropriate for local search. |
| `listing.sample_address` | A mock US unit, street, city, state and five-digit ZIP | Use a clearly fictional flat/building, पवई, मुंबई, महाराष्ट्र 400076. The locality and PIN are real; the flat and building are made up. The postal zone comes from the Marathi pack and is corroborated by [India Post's Maharashtra post-office list](https://www.indiapost.gov.in/sites/PostalCircles/Maharashtra/Lists/PostOffices/MH_Pincode_12Nov2020.pdf#page=175) (Powai IIT, 400076). The fictional flat is not claimed to be deliverable or occupied. |
| `listing.title` | One-bedroom condo is a US housing term | 1 BHK फ्लॅट is a familiar local listing format. BHK is kept in Latin letters. |
| `listing.sample_price` | $350,000 and Western comma grouping | ₹1,75,00,000, Indian crore/lakh grouping with rupee sign. This is an invented demo price, not a dollar exchange-rate conversion, market estimate or genuine quote. For a real quoted price, require the content owner's confirmation. |
| `listing.carpet_area`, `listing.distance` | US square feet and miles | Use approximate metric presentation, 42 square metres and 800 metres. The source's 450 square feet is about 41.8 square metres and 0.5 miles about 805 metres. These deliberately rounded demo figures are not a survey or contractual area. Distance is fictional. For real data, retain source precision and clearly distinguish carpet area from other area types. |
| `viewing.sample_name` | Western mock identity | स्नेहा पाटील comes from the Marathi pack and is marked a fictional example. The name belongs to a fictional viewer; it does not identify an occupant of the fictional listing. |
| `viewing.sample_phone` | US country code and grouping | +91 98XXX XXXXX, marked example only. The masked ten-position display is deliberately not a valid contact number and cannot be used to submit a real enquiry. A live form should require valid digits, not the displayed sample. |
| `viewing.sample_slot` | United States month-first date and unspecified time zone | शनिवार, 26/12/2026, सकाळी 10:30 (IST). Day-first, Latin digits and local time context. The source date is Saturday and the appointment is only an example. |
| `viewing.request`, `viewing.request_sent`, `viewing.pending` | Literal translations could obscure whether a viewing is booked | Request a viewing, show that the request was sent, then keep the separate not-yet-confirmed status. Do not imply an accepted time slot. Preserve `{date}` and `{time}` as variables. |
| `listing.sample_notice`, `viewing.no_payment` | Important demo limitations must remain visible in the local language | Explain that the listing is fictional and not for sale, and that the app handles search and viewing requests only. No booking token, UPI ID, QR or payment link is included. UPI is not needed in this read-only property search and enquiry flow. |

## Fix later

- `app.tagline`: Replace the English idiom "in a snap" with the plain benefit of finding a home according to one's budget. Avoid promises of instant purchase, a guaranteed deal, or an unauthorised seasonal offer.
- `app.home`, `app.search`, `app.saved`, `app.profile`, `search.filters`, `search.price_sort`, `search.apply_filters`, `search.no_results`, `listing.address_label`, `listing.price_label`, `listing.save`, `listing.details`, `viewing.name_label`, `viewing.phone_label`, `viewing.select_date`, `viewing.select_time`: Prefer the Marathi pack's existing short app labels. Marathi and Hindi share Devanagari but are not interchangeable.
- `search.result_count`: Use a number-neutral label, सापडलेली घरे: {count}, so the placeholder works for zero, one and many without hardcoding a plural suffix. A native reviewer should confirm phrasing.
- Use respectful everyday forms such as तुमची, rather than overly literal English or Sanskrit-heavy labels. Keep Latin digits in prices, forms, phone, PIN, dates and time; BHK and IST remain familiar acronyms.
- Keep UI text in Devanagari. Roman Marathi or Minglish may suit optional informal marketing after audience research, but not primary navigation, pricing, address, appointment or trust information. Avoid a generic imported festival campaign for a property-search workflow.

## Optional and pre-release checks

- Render the actual app at a compact mobile width and with larger accessible text. Allow Marathi labels to wrap without hiding the price, sample warning or viewing status. Test Devanagari conjuncts, ळ as in वेळ, matras and appropriate line height. Reserve roughly 20 to 40 percent extra text room, then measure on the real UI. Check keyboard focus and screen-reader announcements for the request and pending confirmation. No UI was built or rendered for this string-file example.
- Format dynamic values before interpolation: `{count}` as an Indian-grouped count, e.g. 1,234 or 1,00,000, `{date}` as day-first, `{time}` as a locally formatted time with day period; the sample request is rendered with `26/12/2026` and `सकाळी 10:30`. Test values of 0, 1 and many and a long `{name}`. Display IST in the relevant appointment context; do not hardcode the user's actual date/time into the template. Phone sample is only a masked illustration, not a valid submitted value.
- A native Marathi reviewer familiar with Mumbai consumer property apps should check the new and adapted phrases below. For a real property app, review listing status, pricing and area-label semantics against the product's actual data model and responsible domain reviewer separately; this example does not verify legal or listing facts.

## Confidence and needs-review list

The existing [Marathi pack](../../skills/lipi/references/marathi.md) supplies the following exact labels. Confidence is inherited from the source pack, not from independent native review by this contribution.

| Confidence | Exact pack labels in mr.json |
|---|---|
| standard | `app.home`, `app.search`, `app.profile`, `search.filters`, `search.no_results`, `listing.address_label`, `listing.price_label`, `listing.save`, `listing.details`, `viewing.name_label`, `viewing.phone_label`, `viewing.select_date`, `viewing.select_time` |
| good | `app.saved`, `search.price_sort`, `search.apply_filters` |

`listing.sample_price` is a numeric demo value with Indian grouping, checked as a format, not a language-confidence judgment.

The remaining 16 new or adapted strings are **needs native review**. This explicitly includes pack-derived welcome text with a new placeholder context and the address/name/phone display text. Nothing here is claimed to have received a native-speaker pass.

| Key | Review focus |
|---|---|
| `app.welcome` | Name placement and punctuation |
| `app.tagline` | Natural budget-search wording |
| `search.location` | PIN/locality search wording |
| `search.result_count` | Count label at zero, one and many |
| `listing.title` | Local listing convention for 1 BHK |
| `listing.sample_address` | Natural address order and wording for sample building |
| `listing.carpet_area` | Local term for carpet area and metric abbreviation |
| `listing.distance` | Natural distance wording and metric abbreviation |
| `listing.sample_notice` | Clear demo-only listing warning |
| `viewing.sample_name` | Clear fictional identity label |
| `viewing.sample_phone` | Clear mask and sample-only label |
| `viewing.sample_slot` | Day and morning time phrasing |
| `viewing.request` | Natural viewing request action |
| `viewing.request_sent` | Placeholder placement and sent-not-confirmed meaning |
| `viewing.pending` | Distinguish awaiting confirmation from a booked appointment |
| `viewing.no_payment` | Clear demo-only, no-payment boundary |

## Root checks

Reference: [India formats](../../skills/lipi/references/india-formats.md). Source remains English; only the separate target fixture is localised. Run from the repository root:

```sh
python3 skills/lipi/scripts/check_india_formats.py examples/marathi-property-search/en.json
# Expected exit 1: nine Western leftovers intentionally seeded into the English fixture.
python3 skills/lipi/scripts/check_placeholders.py examples/marathi-property-search/en.json examples/marathi-property-search/mr.json
# Expected exit 0: keys, values and placeholders match.
python3 skills/lipi/scripts/check_india_formats.py examples/marathi-property-search/mr.json
# Expected exit 0: zero Western leftovers.
python3 -m unittest discover tests
# Existing validator regression suite.
```

These automated checks detect supported formatting rules and placeholder consistency; they do not establish linguistic accuracy, valid real-world data, correct UI layout or regulatory compliance. The confidence list and manual checks remain necessary.

Rooted with Lipi by Pixel Culture. Prepared with automated development assistance; Marathi phrasing requires independent native review. No native-speaker identity or review is claimed.
