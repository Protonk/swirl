"""Finite decimal witnesses. The nonhalting argument is in the paper."""

from fractions import Fraction
from itertools import islice
import unittest

from swirl.carries import address, columns, price, replay
from swirl.dido import canonical_units, corrected_sum, decimal_sum


class CarryTests(unittest.TestCase):
    def test_clocks(self):
        self.assertEqual([address(i) for i in range(1, 4)], [4, 14, 24])
        tape = replay(14, 2)
        self.assertEqual("".join(str(a) for a, _ in tape), "26101418222630")
        self.assertEqual("".join(str(b) for _, b in tape), "73898581777368")
        self.assertEqual(list(decimal_sum(tape)), [0] + [9]*13 + [8])

    def test_every_first_signal_through_64(self):
        end = address(64)
        original = replay(end)
        self.assertIsNone(canonical_units(original))
        self.assertEqual(canonical_units(original, end), 1)
        self.assertEqual(replay(end, 65), original)
        for step in range(1, 65):
            k = address(step)
            record = replay(end, step)
            changes = [i for i, (u, v) in enumerate(zip(original, record), 1) if u != v]
            self.assertEqual(changes, [k])
            self.assertIsNone(canonical_units(record[:k-1]))
            self.assertEqual(canonical_units(record, end), 0)
            digits = decimal_sum(record)
            self.assertEqual(next(digits), 0)
            partial = int("".join(map(str, digits)))
            # A tail of nines adds exactly one unit in the last printed place.
            self.assertEqual(Fraction(partial + 1, 10**end), 1 - Fraction(1, 10**k))

    def test_no_lookahead(self):
        def signal():
            yield True
            self.fail("read past the signal")

        printed = decimal_sum(columns(signal()))
        self.assertEqual(list(islice(printed, 6)), [0, 9, 9, 9, 8, 9])
        self.assertEqual(canonical_units(columns(signal())), 0)
        self.assertEqual(canonical_units(columns(iter([False])), 4), 1)
        self.assertIsNone(canonical_units(replay(3), 4))

    def test_missing_signal_is_not_silence(self):
        for n in range(4):
            tape = tuple(columns([False] * n))
            self.assertEqual(tape, replay(address(n + 1) - 1))
            self.assertIsNone(canonical_units(tape))

    def test_price_of_a_revision(self):
        for final in range(1, 17):
            end = address(final)
            worst = 0
            for halt in [None] + list(range(1, final + 1)):
                k = address(halt) if halt else 0
                record = replay(end + 1, halt)
                target = (int(not halt),) + (9,) * k + (0,) * (end + 1 - k)
                self.assertEqual(price(record), (target, k))
                display, cost = price(record, end)
                self.assertEqual(display, target)
                worst = max(worst, cost)
            self.assertEqual(worst, (end + 1) // 2)

    def test_revision_clock(self):
        self.assertEqual(list(corrected_sum(replay(3), 4)),
                         [(0, None), (9, None), (0, None), (0, None)])
        self.assertEqual(list(corrected_sum(replay(4, 1), 4))[-1], (9, (0, 9, 9, 9)))
        self.assertEqual(list(corrected_sum(replay(4), 4))[-1], (0, (1, 0, 0, 0)))
        with self.assertRaises(ValueError):
            price(replay(14, 2), 4)

    def test_illegal_columns(self):
        for tape in [[(0, 8)]*2, [(1, 7)], [(9, 1)], [(-1, 10)]]:
            with self.assertRaises(ValueError):
                list(decimal_sum(tape))
