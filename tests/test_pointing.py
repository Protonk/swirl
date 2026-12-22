"""Pay for an observer's diary before using it as a clock."""
from pathlib import Path
import runpy
import unittest

from swirl.dido import sky_rim


HERE = Path(__file__).resolve().parents[1] / "figures" / "pointing"
LAP = runpy.run_path(str(HERE / "lap.py"))


class Rims(unittest.TestCase):
    def test_reader(self):
        self.assertEqual(sky_rim([1, 1, 0, 2, 0, 0]), sky_rim([0, 7, 0, 4, 8, 0]))
        self.assertNotEqual(sky_rim([1, 1, 0, 2, 0, 0]), sky_rim([0, 7, 0, 4, 0, 8]))
        for counts in ([], [1, -1], [1.2]):
            with self.assertRaises(ValueError):
                sky_rim(counts)

    def test_a_whole_lap(self):
        rows, fixed, loose = LAP["survey"]()
        windows = LAP["windows"]
        self.assertEqual(sum(map(sum, rows)), 421836)
        self.assertEqual(len(set(rows)), 2048)
        self.assertEqual([len(windows(fixed, n)) for n in (1, 2)], [2040, 2048])
        self.assertEqual(len(set(loose)), 511)
        pairs = windows(loose, 2)
        self.assertEqual(len(pairs), 1022)
        self.assertEqual([g for g in pairs if len(g) > 2],
                         [[228, 795, 1252, 1819], [249, 774, 1273, 1798]])
        self.assertEqual(windows(loose, 3), [[i, i+1024] for i in range(1024)])
