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


class Letters(unittest.TestCase):
    def test_portable_copy(self):
        pack = runpy.run_path(str(HERE / "pack.py"))
        self.assertEqual(pack["OUTPUT"].read_text(encoding="utf8"), pack["standalone"]())

    def test_no_compass_in_a_letter(self):
        from swirl.dido import pointing_index, pointing_word
        row = (2, 0, 4, 2, 3, 0, 2, 4)
        self.assertEqual(pointing_word(row, 0, neighbours=True), (2, 0, 4))
        self.assertEqual(pointing_index(row, neighbours=True)[(2, 0, 4)], [0, 6])
        self.assertEqual(pointing_index(row)[(2,)], [0, 3, 6])
        with self.assertRaises(ValueError):
            pointing_word(row, 1)

    def test_all_first_letters(self):
        from figures.pointing.letters import check
        result = check()
        self.assertEqual(result[False], {
            "lost": 4304, "which": 121590, "lent": 4302,
            "fixed": 3934, "resolved": 214, "unresolved": 154,
            "copy Dido": 6896, "always one": 936, "always both": 7076, "always dark": 592,
        })
        self.assertEqual(result[True], {
            "lost": 38106, "which": 71168, "lent": 20922,
            "fixed": 18066, "resolved": 1152, "unresolved": 1704,
            "copy Dido": 28040, "always one": 7872, "always both": 28264, "always dark": 5708,
        })

    def test_paper_deals(self):
        from figures.pointing.letters import detectors
        from swirl.dido import pointing_index, pointing_word
        road = LAP["road"]()
        for start, mark, word, there, here in (
            (0, 77, (2, 3, 3), [1, 0, 1], [1, 1, 0]),
            (5, 79, (2, 2, 3), [0, 1, 1], [0, 1, 1]),
        ):
            alice, _ = detectors(road, start)[0]
            self.assertEqual(pointing_word(alice, mark, neighbours=True), word)
            dido, split = detectors(road, start+2)[1]
            chosen, = pointing_index(dido, neighbours=True)[word]
            self.assertEqual(split[chosen], there)
            self.assertEqual(detectors(road, start+3)[0][1][mark], here)
