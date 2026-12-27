import unittest
from pathlib import Path

HTML = Path(__file__).resolve().parent.parent / "docs" / "index.html"
OLD_MARK = "ig" + "nius"


class TestCNCCosting(unittest.TestCase):
    def test_rebranded_and_complete(self):
        txt = HTML.read_text(encoding="utf-8")
        self.assertNotIn(OLD_MARK, txt.lower())
        self.assertIn("Muhammad Zeeshan", txt)
        self.assertIn("data:application/", txt)
        self.assertGreater(len(txt), 5_000_000)


if __name__ == "__main__":
    unittest.main()
