import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills/lipi/scripts"))
from check_india_formats import check
class T(unittest.TestCase):
    def types(self, v): return [p["type"] for p in check({"a": v})]
    def test_dollar(self): self.assertIn("dollar_currency", self.types("$12.99"))
    def test_western_grouping(self): self.assertIn("western_grouping", self.types("₹100,000"))
    def test_indian_grouping_clean(self): self.assertEqual(check({"a": "₹1,00,000 और ₹1,00,00,000"}), [])
    def test_us_date(self): self.assertIn("us_date", self.types("Delivery by 12/24/2026"))
    def test_indian_date_clean(self): self.assertEqual(check({"a": "24 दिसंबर 2026, +91 98765 43210, लखनऊ 226001"}), [])
    def test_us_phone_zip_name(self):
        t = self.types("John Smith, Springfield, IL 62704, (555) 013-4471")
        self.assertTrue({"western_name", "zip_code", "us_phone"} <= set(t))
    def test_imperial(self): self.assertIn("imperial_units", self.types("5 miles, 72°F"))
    def test_upi_clean(self): self.assertEqual(check({"a": "priya.verma@okhdfcbank, UPI से ₹499"}), [])
    def test_lakh_and_crore_grouping_clean(self):
        self.assertEqual(check({"a": "कुल ₹2,50,000 और ₹12,34,56,789"}), [])
    def test_western_grouping_at_crore_scale_flagged(self):
        self.assertIn("western_grouping", self.types("₹123,456,789"))
    def test_valid_indian_date_resembling_us_date_clean(self):
        # 24/12/2026 cannot be MM/DD; day-first must not be flagged.
        self.assertNotIn("us_date", self.types("डिलीवरी 24/12/2026 तक"))
    def test_upi_pin_phone_and_prices_clean(self):
        text = "priya.verma@okhdfcbank, पिन 226001, +91 98765 43210, कीमत ₹1,499"
        self.assertEqual(check({"a": text}), [])
    def test_western_leftover_in_indian_copy_flagged(self):
        t = self.types("डिलीवरी 24 दिसंबर 2026, कुल $12.99")
        self.assertIn("dollar_currency", t)
    def test_nested_locale_values_checked(self):
        data = {"home": {"price": "$9.99", "count": 3}}
        problems = check(data)
        self.assertEqual([(p["type"], p["key"]) for p in problems], [("dollar_currency", "home.price")])
if __name__ == "__main__": unittest.main()
