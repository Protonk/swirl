"""Freehand's table order and the sixth caller, using only Python."""

from pathlib import Path
import runpy
import unittest

from swirl.freehand import Paper, call
from swirl.glider import opening

EXPERIMENT = Path(__file__).resolve().parents[1] / "notes/sixth-caller/check.py"


class FreehandTests(unittest.TestCase):
    def test_clerk_and_stack(self):
        run = runpy.run_path(str(EXPERIMENT))["run"]
        for turned in (False, True):
            clerk, stack = run(turned, True), run(turned, False)
            self.assertEqual(clerk[:2], stack[:2])
            self.assertEqual(clerk[1], [8, 8, 13, 13] + ([68, 107] if turned else [13, 13]))
            self.assertEqual((clerk[2], stack[2]), (None, None) if turned else (21, 68))

    def test_one_between(self):
        play = runpy.run_path(str(EXPERIMENT))["one_between"]
        common = [8, 8, 11, 13, 13, 11, 11]
        self.assertEqual(play(False), (common + [13, 13, 64, 21, 67], [(9, 13), (11, 21)]))
        self.assertEqual(play(True), (common + [68, 64, 21, 107], [(10, 21), (11, 107)]))

    def test_two_tables_of_each_age(self):
        old = (21, (21, 13))
        tables = ((13, None), old, (13, None))
        paper = Paper(tables, opening().queue)
        for _ in range(3):
            _, paper = call(paper)
        self.assertEqual(paper.tables, ((13, (13, 8)), old, (13, None)))
        _, paper = call(paper)
        self.assertEqual(paper.tables, (old, (13, None), (21, None)))
        self.assertEqual(paper.queue, ((8, 5), (5, 8)))
        _, paper = call(paper)
        self.assertEqual(paper.tables[1], (13, (8, 13)))

    def test_last_caller(self):
        paper = Paper(((13, None),), ((8, 5),))
        word, paper = call(paper)
        self.assertEqual((word, paper), (13, Paper(((13, (8, 13)),), ())))
        self.assertIsNone(call(paper))
