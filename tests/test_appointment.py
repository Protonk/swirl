"""Finite checks for reports/fable-01/appointment.md."""

import unittest
from collections import Counter
from fractions import Fraction
from itertools import product

from swirl.cards import changes
from swirl.dido import sticky_deal


class AppointmentTests(unittest.TestCase):
    def test_first_card_and_whole_suffix(self):
        # Observe the knock from the amount consumed at the first yield.
        n = 12
        for pairs in (0, 1, 2, 3, 4, 5, None):
            law = Counter()
            for tape in product((0, 1), repeat=n):
                lamps = iter(tape)
                cards = sticky_deal(lamps, pairs=pairs)
                first = next(cards, None)
                if first is None:
                    continue
                rest = tuple(lamps)
                t = n - len(rest)
                deck = ''.join(sticky_deal(tape, pairs=pairs))
                self.assertEqual((deck[0], changes(deck)), (first, rest))
                law[t, first] += Fraction(2**tape.count(0), 3**n)

            expected = Counter()
            for t in range(1, n+1):
                if pairs is None or t <= 2*pairs:
                    if t % 2 == 0:
                        expected[t, 'R'] = expected[t, 'B'] = Fraction(4, 3**t)
                else:
                    mass = 1 if t == 2*pairs+1 else 4
                    expected[t, 'RB'[t % 2]] = Fraction(mass, 3**t)
            self.assertEqual(law, expected)

    def test_two_knocks(self):
        # On either first bit, issue R or B now, or choose R, B, wait
        # separately for the two continuations. All weights are in ninths.
        choices = ['R', 'B'] + list(product('RB-', repeat=2))
        survivors = set()
        for tree in product(choices, repeat=2):
            stops = Counter()
            waiting = []
            for prefix, weight in zip(('00', '01', '10', '11'), (4, 2, 2, 1)):
                branch = tree[int(prefix[0])]
                t = len(branch)
                colour = branch[int(prefix[1])] if t == 2 else branch
                if colour == '-':
                    waiting.append(weight)
                else:
                    stops[t, colour] += weight

            # Parity separates the two knock times. Later issues must cover
            # the colour imbalance for each receipt with the mass left.
            debt = sum(abs(stops[t, 'R'] - stops[t, 'B']) for t in (1, 2))
            if not waiting or debt > sum(waiting):
                continue
            # Through depth 4, at least one descendant must remain open.
            cost = 2 - Fraction(stops[1, 'R'] + stops[1, 'B'], 9)
            cost += Fraction(sum(waiting), 9) + min(waiting)*Fraction(4, 81)
            if cost <= Fraction(9, 4):
                survivors.add(tree)
        self.assertEqual(survivors, {(('R', 'B'), ('B', '-')),
                                     (('B', 'R'), ('R', '-'))})

    def test_boundary(self):
        self.assertEqual(list(sticky_deal([1, 1, 1], pairs=1)), ['B'])
        self.assertEqual(list(sticky_deal([1, 1, 1])), [])
        with self.assertRaises(ValueError):
            next(sticky_deal([], pairs=-1))
        with self.assertRaises(ValueError):
            next(sticky_deal([0, 2]))
