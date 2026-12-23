"""Changing which work is in reach after the same two zeros."""

from importlib import import_module
from unittest import TestCase

game = import_module("notes.return-post.spare")


class ThirdMark(TestCase):
    def test_two_equal_marks_require_opposite_payments(self):
        a = game.trial(game.RIGHT, game.LEFT)
        b = game.trial(game.LEFT, game.LEFT)
        self.assertEqual(game.trial(game.LEFT, game.RIGHT), a)
        self.assertIsNone(game.trial(game.RIGHT, game.RIGHT))
        self.assertEqual(a.marks, (0, 0))
        self.assertEqual(b.marks, a.marks)
        self.assertEqual((a.calls, b.calls), ((1800, 2800), (1800, 2710)))
        self.assertEqual((a.side, b.side), ("right", "left"))
        self.assertEqual(a.answers, (4608, None))
        self.assertEqual(b.answers, (None, 4518))

    def test_both_in_reach_and_the_prejoined_control(self):
        a = game.trial(game.RIGHT, game.LEFT)
        b = game.trial(game.LEFT, game.LEFT)
        self.assertEqual(game.both_in_reach(a.stopped, 0), (4608, (5, 3)))
        self.assertEqual(game.both_in_reach(b.stopped, 0), (4526, None))
        table = game.meet(*game.OFFERS)
        self.assertEqual(table, (8, 8))
        for t in (a, b):
            with self.assertRaises(ValueError):
                game.meet(t.stopped, table)
