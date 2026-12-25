# Lipi audit: fictional bookshop pickup and checkout for Tamil Nadu

Target: Tamil Nadu, Tamil (தமிழ்), Tamil script, Chennai consumer bookshop
customers using mobile order and store pickup screens.
Input: [en.json](en.json). Rooted example: [ta.json](ta.json).

The English input is intentionally a fictional Western mock. Neither file
describes a real shop, order, customer, payment or price. The sample name is
from the Tamil pack but represents a fictional person; the pickup area is a
real locality and PIN, not a person's address or an actual shop location.

## Findings

| Priority | Key | Finding and change |
|---|---|---|
| Fix first | `pickup.sample_location` | Springfield and the five-digit US ZIP become Anna Nagar, Chennai, Tamil Nadu 600040, using the Tamil pack locality row. |
| Fix first | `checkout.sample_name` | John Smith becomes திவ்யா ராஜன், a fictional example using a name from the Tamil pack. |
| Fix first | `books.price`, `checkout.sample_total` | Dollar mock prices become ₹499 and ₹1,299. The cart total is a separate illustrative basket, not a currency conversion or an actual invoice. Follow Indian grouping for larger amounts, such as ₹1,00,000; no real amounts are changed. |
| Fix first | `pickup.sample_date` | Month-first 12/28/2026 becomes day-first 28/12/2026. |
| Fix first | `pickup.sample_distance` | Replace imperial distance with a fictional 2 km pickup distance; this is not a measured route or unit conversion. |
| Fix first | `checkout.pay_now`, `checkout.pay_with_upi` | Keep immediate payment and the UPI method distinct, using their respective pack labels. The example does not initiate a payment or invent a UPI ID, card number or phone number. |
| Fix first | `app.welcome`, `checkout.quantity`, `checkout.confirmation` | Adapt the words without changing `{name}`, `{count}` or `{order_id}`. |
| Fix later | `books.search_hint`, `pickup.heading`, `pickup.ready` | Use short Tamil copy for the bookshop and collection context, with native review required before shipping. |
| Fix later | All UI labels | Use the Tamil pack for app navigation and commerce, retain familiar loanwords where the pack uses them. Check Tamil font support, line height and wrapping at narrow widths instead of shrinking the font. |

Keep Latin digits for prices, PINs, dates and quantities. The checkout
requires no personal contact fields in this mock, so no sample phone is
supplied. UPI appears only as a payment-method label.

## Phrase confidence

The labels below distinguish existing pack entries from new or combined
phrases. No native review was performed; these are example drafts, not a
native-quality translation claim.

- **Pack standard (reused exactly, not independently reviewed):**
  `app.home`, `app.search`, `app.cart`, `app.my_orders`,
  `books.in_stock`, `books.add_to_cart`, `checkout.heading`,
  `checkout.name`, `checkout.total`, `checkout.pay_now`, `checkout.pay_with_upi`,
  `checkout.place_order`.
- **Pack good (reused exactly):** `checkout.payment_methods`.
- **Needs native review (new or composed copy):** `app.welcome`,
  `books.search_hint`, `pickup.heading`, `pickup.sample_distance`,
  `pickup.sample_date`, `pickup.ready`, `checkout.quantity`,
  `checkout.confirmation`. In particular, confirm that the pickup wording
  sounds natural for a customer collecting books at a store.
- **Mock data, not new UI translations:** `books.price`,
  `checkout.sample_total`, `checkout.sample_name`,
  `pickup.sample_location`. The latter two use the pack's exact name and
  locality/PIN data.

## Verify the example

From the repository root:

```sh
python3 -m unittest discover tests
python3 skills/lipi/scripts/check_placeholders.py examples/tamil-bookshop/en.json examples/tamil-bookshop/ta.json
python3 skills/lipi/scripts/check_india_formats.py examples/tamil-bookshop/ta.json
```

The placeholder check should report matching keys, values and placeholders
and the target format check should report zero Western leftovers. Running
the format check on `en.json` instead should flag the deliberate Western
mock values and return exit 1. These validators check structure and
formatting, not language quality, rendering, geocoding or payments. A
Tamil-speaking reviewer and an actual UI layout check are still needed.

References: [Tamil pack](../../skills/lipi/references/tamil.md) and
[India formats](../../skills/lipi/references/india-formats.md).
