"""The portable paper includes the same operations and player as the source."""
from pathlib import Path
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]


class NineEdition(unittest.TestCase):
    def test_edition(self):
        pack = runpy.run_path(str(ROOT / "figures" / "nine" / "pack.py"))
        page = pack["OUTPUT"].read_text(encoding="utf8")
        self.assertEqual(page, pack["standalone"]())
        self.assertNotIn("<script src=", page)
        self.assertNotIn('rel="stylesheet"', page)
        self.assertIn((ROOT / "site" / "slips.js").read_text(encoding="utf8"), page)
