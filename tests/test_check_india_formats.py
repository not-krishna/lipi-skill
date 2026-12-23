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
if __name__ == "__main__": unittest.main()
