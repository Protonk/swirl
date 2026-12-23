"""Change the access before asking what a reflected mark proves."""
from itertools import product
import unittest

from notes.reflection.replay import Bench, open_road, same_line
from swirl import dido, slips


class Reflection(unittest.TestCase):
    def test_two_histories_leave_identical_work(self):
        for keep, skipped in product((False, True), repeat=2):
            b = same_line(skipped=skipped, keep=keep)
            self.assertEqual(b.workers, {})
            self.assertEqual(b.receiver, (55, 34))
            self.assertEqual((b.grip.phase, b.grip.mark, b.grip.pin),
                             ("spent", None, None))
            self.assertEqual(b.continue_work(), 89)
            self.assertEqual(b.receiver, (55, 89))

    def test_open_road_and_single_use(self):
        one = open_road(keep=False)
        two = open_road(keep=True)
        self.assertEqual(one.workers, dict(first=(13, 8), second=(34, 24), other=(34, 55)))
        self.assertEqual(two.workers, dict(first=(13, 8), second=(34, 24), near=(55, 33)))
        self.assertEqual(one.continue_work(), 88)
        self.assertEqual(two.continue_work(), 89)

    def test_no_detached_word_or_clock(self):
        g = dido.Grip(keep=False)
        self.assertIsNone(g.move((13, 13)))
        self.assertEqual(g.phase, "empty")
        g.move((5, 8))
        self.assertIsNone(g.move((5, 5)))
        self.assertEqual((g.phase, g.mark), ("one", 13))
        g.move((21, 13))
        self.assertEqual((g.phase, g.mark, g.pin), ("set", 55, None))
        for _ in range(10):
            self.assertEqual(g.move((18, 34)), ("worker", (52, 34)))
        self.assertEqual(g.move((21, 34)), ("receiver", (55, 34)))
        self.assertEqual(g.move((21, 34)), ("worker", (55, 34)))

    def test_one_contact_can_be_spoiled_by_a_late_join(self):
        for keep in (False, True):
            b = Bench(keep=keep, first=(5, 8), home=(5, 8), extra=(1, 2))
            b.walk("first")
            b.join("first", "home")
            self.assertEqual(b.walk("first"), 34)
            b.join("first", "extra")
            self.assertEqual(b.walk("first"), 55)
            self.assertEqual(b.continue_work(), None if keep else 91)
            if keep:
                self.assertEqual(b.workers, {"first": (55, 36)})

    def test_repeated_or_descending_settings(self):
        g = dido.Grip(keep=True)
        g.move((5, 8))
        g.move((8, 5))
        self.assertEqual(g.move((5, 8)), ("worker", (13, 8)))
        self.assertEqual(g.phase, "set")
        g = dido.Grip(keep=True)
        g.move((21, 13))
        g.move((5, 8))
        self.assertEqual((g.mark, g.pin), (-8, 13))
        self.assertEqual(g.move((5, 3)), ("worker", (5, 8)))

    def test_six_possible_erasures_are_all(self):
        # Any joined pair saying 34 has mass 34. Entries of each
        # positive contributor are therefore below 34.
        cases = []
        for a in range(1, 7):
            for p, q in product(range(1, 34), repeat=2):
                b = Bench(keep=True, away=(a, 13-a), home=(p, q))
                b.walk("away")
                b.join("away", "home")
                if b.walk("away") == 34 and b.walk("away") == 55:
                    cases.append((a, p, q, b.receiver))
        self.assertEqual(cases, [(a, 8, a, (55, 34)) for a in range(1, 7)])

    def test_every_possible_setting_for_small_visitors(self):
        # For a pre-move pair bounded by 12, both pins have to
        # come from calls at most 12 if this visitor is to be caught.
        accepted = {}
        for x, y in product(range(3, 13), repeat=2):
            for a, b in product(range(1, 13), repeat=2):
                g = dido.Grip(keep=True)
                g.move((1, x-1))
                g.move((1, y-1))
                out = g.move((a, b))
                if out and out[0] == "receiver":
                    accepted.setdefault((a, b), []).append((x, y))
                    self.assertEqual(out[1], slips.move((a, b)))
                    self.assertEqual(sum(out[1]), y + (2*y-x))
        self.assertEqual(accepted, {
            (a, b): [(abs(a-b), max(a, b))]
            for a, b in product(range(1, 13), repeat=2) if abs(a-b) >= 3
        })
