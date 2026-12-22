# Lipi audit: sample grocery app for Kerala

Target: Kerala, Malayalam script, tier 1 and tier 2 cities, age 25 to 45.
Input: examples/sample-app/en.json. Mode: audit. No files edited.

## Readiness score: 38/100

The structure is fine and every string is externalised, but the content is a Western mock. A Kerala user meets a foreign name, a foreign address, dollar pricing and a Thanksgiving promo before any Malayalam.

## Fix first
1. `checkout.sample_name`: "John Smith" signals a template. Use a Kerala name, for example അരവിന്ദ് മേനോൻ.
2. `checkout.sample_address`: US street, city, state and ZIP. Use house number, street, locality, city, state, 6 digit PIN, for example വീട്ടുനമ്പർ 14, ഗാന്ധി റോഡ്, പട്ടം, തിരുവനന്തപുരം, കേരളം 695004.
3. `product.price`: "$12.99" must be rupees with Indian grouping, for example ₹499 or ₹1,299.
4. `product.delivery_by`: "12/24/2026" is month first and unreadable in India. Day first: 24/12/2026.
5. `promo.headline`: Thanksgiving, turkey and pumpkin pie mean nothing in Kerala. Root the campaign: Onam or Vishu, local food, local offer language.
6. `checkout.sample_phone`: US format. Use +91 with a 10 digit mobile, grouped 98765 43210.

## Fix later
7. `app.tagline`: "in a jiffy, rain or shine" is an English idiom pair; literal translation will sound odd. Say the benefit plainly in Malayalam.
8. `promo.subtext`: "folks" and "no-brainer" do not carry. Keep the urgency, drop the idioms.
9. All navigation and checkout labels are still English. The Malayalam pack has standard app phrasing for every one of them; root mode applies it directly.
10. Check Malayalam line height and button width: labels like കാർട്ടിലേക്ക് ചേർക്കുക are longer than "Add to cart".

## Optional
11. Manglish could fit push notifications and social copy for younger users; keep Malayalam script in the app UI, forms and payment screens.
12. Festival calendar: plan Onam, Vishu and Christmas campaigns for Kerala instead of one global promo calendar.

## What root mode will do
Translate all labels from the Malayalam pack, replace the sample identity and address with Kerala data, convert price, date and phone formats, and rewrite the promo around a Kerala festival. Result: examples/sample-app/ml.json. Placeholder check after rooting: `check_placeholders.py en.json ml.json` must pass.

Rooted with Lipi by Pixel Culture. Sibling tool for designers: Lipi for Figma.
