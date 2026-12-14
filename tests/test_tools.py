import unittest
from med_ai_tools import deduplicate_records, mask_identifiers, describe, welch_t_test

class TestTools(unittest.TestCase):
    def test_dedup_by_doi_and_title(self):
        rows = [
            {"title": "AI in Medicine", "doi": "https://doi.org/10.1000/ABC", "year": "2025"},
            {"title": "Different title", "doi": "10.1000/abc", "year": "2025"},
            {"title": "ai in medicine!", "doi": "", "year": "2025"},
            {"title": "Another paper", "doi": "", "year": "2024"},
        ]
        self.assertEqual(len(deduplicate_records(rows)), 2)

    def test_mask(self):
        text = "联系 13800000000 或 a@example.com，日期 2026-12-14"
        masked = mask_identifiers(text)
        self.assertNotIn("13800000000", masked)
        self.assertIn("[EMAIL]", masked)

    def test_stats(self):
        self.assertEqual(describe([1, 2, 3])["mean"], 2)
        result = welch_t_test([1, 2, 3, 4], [5, 6, 7, 8])
        self.assertLess(result["p_value"], 0.01)

if __name__ == "__main__":
    unittest.main()
