"""Unit tests (standard library unittest).

Run from the repo root:  python -I -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from energies_kit_mcp import checks  # noqa: E402

SAMPLE = (ROOT / "tests" / "fixtures" / "sample_draft.md").read_text(encoding="utf-8")


class TestSampleDraft(unittest.TestCase):
    def test_abstract_flags_headings(self):
        r = checks.check_abstract(SAMPLE)
        self.assertEqual(r["status"], "FAIL")
        self.assertTrue(any("headings" in f for f in r["findings"]))

    def test_abstract_ok(self):
        r = checks.check_abstract("One short paragraph about a method and its result.",
                                  is_abstract_only=True)
        self.assertEqual(r["status"], "PASS")

    def test_abstract_too_long_and_two_paragraphs(self):
        long = " ".join(["word"] * 260) + "\n\nSecond paragraph."
        r = checks.check_abstract(long, is_abstract_only=True)
        self.assertEqual(r["status"], "FAIL")
        self.assertEqual(r["paragraphs"], 2)

    def test_keywords_commas(self):
        r = checks.check_keywords(SAMPLE)
        self.assertEqual(r["count"], 3)
        self.assertEqual(r["status"], "PARTIAL")

    def test_keywords_too_few(self):
        r = checks.check_keywords("smart grid; cybersecurity", is_keywords_only=True)
        self.assertEqual(r["status"], "FAIL")

    def test_back_matter_missing_and_order(self):
        r = checks.check_back_matter(SAMPLE, "article")
        self.assertEqual(r["status"], "FAIL")
        joined = " ".join(r["findings"])
        self.assertIn("Order differs", joined)
        self.assertIn("available on request", joined.lower())

    def test_references(self):
        r = checks.check_references(SAMPLE)
        self.assertEqual(r["status"], "FAIL")
        joined = " ".join(r["findings"])
        self.assertIn("Cited but not in the list: 5", joined)
        self.assertIn("Listed but never cited: 6", joined)
        self.assertIn("order of first appearance", joined)

    def test_references_clean(self):
        text = "A [1], B [2,3] and C [1-3].\n\n## References\n\n1. a\n2. b\n3. c\n"
        r = checks.check_references(text)
        self.assertEqual(r["status"], "PASS", r["findings"])

    def test_dashes_and_bold(self):
        r = checks.find_em_dashes_and_bold(SAMPLE)
        kinds = {h["kind"] for h in r["hits"]}
        self.assertIn("em dash", kinds)
        self.assertIn("Markdown bold", kinds)

    def test_en_dash_ranges_allowed(self):
        r = checks.find_em_dashes_and_bold("Voltages of 10–20 kV were used [1–3].")
        self.assertEqual(r["status"], "PASS")

    def test_gaps(self):
        r = checks.find_gaps(SAMPLE)
        self.assertEqual(r["counts"], {"CHECK": 1, "CITE": 1, "DATA": 2})

    def test_checklist(self):
        r = checks.energies_checklist("systematic review")
        self.assertIn("PRISMA", r["markdown"])


if __name__ == "__main__":
    unittest.main()
