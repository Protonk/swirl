"""Replay the paper examples with the arithmetic already used in After you."""
from pathlib import Path
import runpy
import unittest

from swirl.after_you import join, move


ROOT = Path(__file__).resolve().parents[1]


class Busy(unittest.TestCase):
    def test_edition(self):
        pack = runpy.run_path(str(ROOT / "figures" / "busy" / "pack.py"))
        self.assertEqual(pack["OUTPUT"].read_text(encoding="utf8"), pack["standalone"]())

    def test_examples(self):
        yours = move((3, 5))
        mine = move((5, 3))
        self.assertEqual((yours, mine), ((8, 5), (5, 8)))
        self.assertEqual(join(yours, mine), (13, 13))
        self.assertIsNone(move(join(yours, mine)))
        self.assertEqual(join(move(yours), mine), (13, 21))
        self.assertEqual(move(join(move(yours), mine)), (34, 21))
        self.assertEqual(join(yours, mine[::-1]), (16, 10))
        self.assertEqual(move(mine), (13, 8))
