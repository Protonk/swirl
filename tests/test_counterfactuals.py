"""Finite replays. No halting decision or asymptotic claim is made by these tests."""

import unittest
from collections import Counter
from fractions import Fraction
from itertools import product

from swirl.cards import changes, fair_windows, paired_windows
from swirl.condensate import matched_pair, surface
from swirl.counterfactuals import checked_departures, closing_bit, coefficient, swap_positions
from swirl.dido import redeal


def deal_law(deal, n):
    law = Counter()
    for offset, cards, weight in deal(n):
        law[offset, cards] += weight
    return law


class NextDealTests(unittest.TestCase):
    def test_every_generation_including_pair_boundaries(self):
        for deal in (fair_windows, paired_windows):
            for n in range(2, 13):
                law = deal_law(deal, n)
                for remaining in range(n - 2, -1, -2):
                    child = Counter()
                    for (offset, cards), weight in law.items():
                        tape = changes(cards)
                        issued = "".join(redeal(iter(tape)))
                        self.assertEqual(changes(issued), tape[2:])
                        child[offset, issued] += weight
                    self.assertEqual(child, deal_law(deal, remaining))
                    law = child

    def test_one_report_cannot_start_the_paired_game(self):
        for rule in product("RB", repeat=2):
            red = sum(w for _, cards, w in paired_windows(1)
                      if rule[changes(cards)[0]] == "R")
            self.assertNotEqual(red, Fraction(1, 2))

    def test_no_lookahead(self):
        self.assertEqual(list(redeal([])), [])
        self.assertEqual(list(redeal([1])), [])
        cards = redeal(iter([0, 1, 1, 1, 0, 1, 2]))
        self.assertEqual("".join(next(cards) for _ in range(5)), "BRBBR")
        with self.assertRaises(ValueError):
            next(cards)


class CounterfactualTests(unittest.TestCase):
    def test_two_stars_at_the_same_compactness(self):
        for step in (0.001, 0.0005):
            r, m = surface(0.398, step)
            self.assertAlmostEqual(r, 1.923, places=3)
            self.assertAlmostEqual(m, 0.3076, places=4)
            for below, above in ((0.30, 0.31), (18, 17)):
                r, m = surface(below, step)
                self.assertLess(m/r, 0.15)
                r, m = surface(above, step)
                self.assertGreater(m/r, 0.15)
            a, b = matched_pair(step)
            self.assertAlmostEqual(a[0], 0.300808, places=6)
            self.assertAlmostEqual(b[0], 17.0365, places=4)
            for _, r, m in (a, b):
                self.assertAlmostEqual(m/r, 0.15, places=9)
            self.assertAlmostEqual((a[1]/b[1])**2, 2.748912, places=6)

    def test_one_checked_departure_per_pair(self):
        # Compute x_n directly by normalizing 3**n into [1,2).
        powers = [3**n for n in range(128)]
        orbit = [Fraction(p, 1 << (p.bit_length() - 1)) for p in powers]
        for delay in range(65):
            stopped = [j >= delay for j in range(64)]
            straight = list(checked_departures(0, stopped))
            switched = list(checked_departures(1, stopped))
            self.assertEqual(straight, list(enumerate(orbit))[::2])
            self.assertEqual(switched[:delay], straight[:delay])
            self.assertEqual(len(switched), 64)
            for j, (n, x) in enumerate(switched):
                self.assertEqual(n // 2, j)
                self.assertEqual(x, orbit[n])
                if j >= delay:
                    self.assertEqual(n % 2, orbit[2*j] < Fraction(4, 3))
                    self.assertGreaterEqual(x, Fraction(4, 3))

    def test_two_evaluators_and_three_inputs(self):
        def slots(k, j):
            if j == 1:
                return 1
            return sum(slots(k // d, j-1) for d in range(1, k+1) if k % d == 0)

        for k in (341, 343, 763):
            # Independently count ordered products, then repeatedly subtract neighbours.
            row = [Fraction(slots(k, j), j) for j in range(1, 7)]
            expected = [1, -1, Fraction(1, 3) if k == 343 else 0, 0, 0, 0]
            for h, value in enumerate(expected, 1):
                self.assertEqual(coefficient(k, h), value)
                self.assertEqual(row[0], value)
                row = [a-b for a, b in zip(row, row[1:])]

    def test_sibling_exchange_by_writing_both_tapes(self):
        atoms = [format(4*i + 2, "b") for i in range(2**9)]
        tape = "".join(atoms)
        for depth in range(1, 9):
            i = 2**depth
            copy = atoms[:]
            copy[i], copy[i+1] = copy[i+1], copy[i]
            other = "".join(copy)
            changed = tuple(j for j, (a, b) in enumerate(zip(tape, other), 1) if a != b)
            self.assertEqual(changed, swap_positions(depth))
            delta = Fraction(int(other, 2) - int(tape, 2), 2**len(tape))
            self.assertGreater(delta, 0)
            if depth == 1:
                self.assertEqual(1 - delta, Fraction(2033, 2048))

    def test_silence_and_a_delivered_zero(self):
        self.assertIsNone(closing_bit(14, 4, ()))
        self.assertIsNone(closing_bit(14, 4, (17,)))
        self.assertEqual(closing_bit(14, 4, (17, 32)), 0)

    def test_two_controllers(self):
        for total in (28, 29):
            disagreements = []
            for first in range(1, total):
                bit = closing_bit(14, 4, (4 + first, 4 + total))
                if bit != (first == 14):
                    disagreements.append(first)
            self.assertEqual(disagreements, [] if total == 28 else [15])


if __name__ == "__main__":
    unittest.main()
