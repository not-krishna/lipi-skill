# India formats, all regions (load for every audit and root)

Applies to all 22 scheduled languages and every state and UT, deep pack or planned. Language changes, these formats do not: money, phone, PIN, date and units are Indian everywhere. Names, addresses, festivals, food and register are regional, take them from the target pack, never generic.

## Currency: dollar to rupee
- Symbol: ₹ before amount, no space in compact UI: ₹499, ₹1,299. Word form: रुपये / local equivalent. Code form only in finance tables: INR 499.
- Never leave $, USD, cents, or western grouping in Indian output: $100,000 becomes ₹1,00,000 style grouping, not ₹100,000.
- Indian grouping: last 3 digits, then pairs. 1,000 / 10,000 / 1,00,000 lakh / 10,00,000 / 1,00,00,000 crore. Words: lakh and crore, never million/billion in consumer copy.
- Paise: ₹499.50 only when paise matter, else round ₹499. MRP, GST included, EMI per month are normal Indian price context.
- Mock or demo prices: replace with a believable Indian price for that product, do not mechanically convert $12.99 at an exchange rate into ₹1,083.99. Real prices, invoices, legal amounts: never convert silently, flag for owner confirmation with rate and date.
- Discounts: ₹200 off, flat ₹500 off, up to 50% off. Cashback, no cost EMI, COD are local payment context.

## Numbers
- Indian grouping for counts too: 1,00,000 users, 10 lakh downloads.
- Native numerals only when audience and surface call for it, government, rural, elder, religious copy. Consumer apps keep Latin digits with native script text. Never mix numeral systems in one screen.
- Phone keypads, OTP, PIN, UPI, amounts in inputs: Latin digits always.

## Phone, UPI, PIN
- Mobile: +91 98765 43210, 10 digits starting 6 to 9. In forms show +91 prefix field. Landline: STD code plus number, for example 011 for Delhi, 080 Bengaluru, 044 Chennai, 022 Mumbai, 033 Kolkata.
- Sample numbers must be clearly sample, never a real looking personal number pattern reused across demos. Use pack names with 98765 43210 style placeholder.
- UPI ID: name@bankhandle form, for example priya.verma@okhdfcbank, aarav.sharma@paytm. Keep UPI, UPI PIN, QR in English. Never invent a UPI ID for a real person or brand.
- PIN code: 6 digits, first digit is postal zone, must match city and locality from pack. Never ZIP, never 5 digit.

## Names and addresses, per region
- Take names only from target pack: Hindi belt names for Hindi, Tamil names for Tamil, and so on. A Malayalam name in a Hindi demo is a bug, same as John Smith.
- Address order: house or flat, street or sector, locality, city, state, PIN. Landmark line is normal: near metro station, opposite school.
- Saved address labels: Home, Work, plus local terms where pack gives them. Deliver to, receiver, delivery partner names all local.
- Email and username samples: latin form of pack name, for example priya.verma@example.in. Never john.smith@gmail.com in Indian demo.

## Dates, time, units
- Date: 23 Dec 2026 or 23/12/2026, day first always. Never 12/23/2026. Month names in target language for native surfaces.
- Time: 7:30 pm, IST where timezone matters. Delivery windows: today by 9 pm, tomorrow morning.
- Units: km, kg, gram, litre, metre, °C. Never miles, pounds, ounces, °F, gallons in Indian output.
- Distance and weight examples local: 2 km away, 500 g, 1 litre milk.

## Planned languages, all regional compatibility
- 7 deep packs: Hindi, Malayalam, Tamil, Telugu, Kannada, Bengali, Marathi, full 1,028 phrases, names, cities.
- 15 planned: Assamese, Bodo, Dogri, Gujarati, Kashmiri, Konkani, Maithili, Manipuri, Nepali, Odia, Punjabi, Sanskrit, Santali, Sindhi, Urdu. Root from india-overview map plus this formats file, mark every string needs native review, never claim native quality.
- RTL: Urdu, Kashmiri and Sindhi in Perso-Arabic script need RTL layout check, numbers and phone still LTR embedded.
- Script check per language before shipping: font support, conjuncts, line height, text expansion 20 to 40 percent.

## Validator
After root, run scripts/check_india_formats.py TARGET.json and scripts/check_placeholders.py SOURCE TARGET. Report both. Western leftover found means not done.
