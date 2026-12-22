import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills/lipi/scripts"))
from check_placeholders import check, placeholders

class TestCheck(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(check({"a":"Hi {name}"},{"a":"ഹായ് {name}"}), [])
    def test_missing_and_extra(self):
        types = [p["type"] for p in check({"a":"x","b":"y"},{"a":"x","c":"z"})]
        self.assertEqual(types, ["missing_key","extra_key"])
    def test_empty(self):
        self.assertEqual(check({"a":"x"},{"a":"  "})[0]["type"], "empty_value")
    def test_placeholder_mismatch(self):
        p = check({"a":"Hi {name}, {count} items"},{"a":"ഹായ് {name}"})
        self.assertEqual(p[0]["type"], "placeholder_mismatch")
    def test_printf_positional_equivalent(self):
        self.assertEqual(check({"a":"%s items"},{"a":"%1$s ഇനങ്ങൾ"}), [])
    def test_icu_argument(self):
        src = {"a":"{count, plural, one {# item} other {# items}}"}
        tgt = {"a":"{count, plural, one {# ഇനം} other {# ഇനങ്ങൾ}}"}
        self.assertEqual(check(src,tgt), [])
    def test_nested_keys(self):
        p = check({"home":{"title":"Home"}},{"home":{}})
        self.assertEqual(p[0]["key"], "home.title")
    def test_double_brace_and_percent_escape(self):
        self.assertEqual(check({"a":"{{name}} 100%%"},{"a":"{{name}} 100%%"}), [])
        self.assertEqual(placeholders("100%% done"), placeholders("done"))

if __name__ == "__main__":
    unittest.main()
