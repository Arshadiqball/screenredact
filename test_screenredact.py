import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import screenredact

class ScreenRedactTests(unittest.TestCase):
    def test_matching_text_is_masked_and_raw_is_not_stored(self):
        result = screenredact.capture(
            [{"name": "token", "text": "key sk-test-value"}],
            ["sk-test-value"],
        )
        self.assertFalse(result["stored_raw"])
        self.assertEqual(result["regions"][0]["text"], "key [redacted]")
        self.assertNotIn("sk-test-value", result["regions"][0]["text"])

    def test_unrelated_text_is_kept(self):
        result = screenredact.capture([{"name": "title", "text": "Inbox"}], ["sk-test-value"])
        self.assertEqual(result["regions"][0]["text"], "Inbox")

    def test_blank_rule_rejected(self):
        with self.assertRaises(ValueError):
            screenredact.capture([{"name": "title", "text": "Inbox"}], [" "])

    def test_empty_regions_rejected(self):
        with self.assertRaises(ValueError):
            screenredact.capture([], ["secret"])

if __name__ == "__main__":
    unittest.main()
