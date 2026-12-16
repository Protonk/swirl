"""The bench sees all starts. The two inhabitants only get completed bits."""

from collections import Counter
from fractions import Fraction
from itertools import product
from unittest import TestCase

from swirl.dido import exposure_penny, paired_windows
from growth.exposures import (LENGTH, STARTS, Receipt, census, controls, fresh,
                              listen, tape, windows)
from growth.gibbs import covers, lap, verdict
from growth.packets import packet_blocks


class ExposureTests(TestCase):
    def test_covered_dial(self):
        w = Fraction(5, 4)
        for width in (Fraction(1, 2), 1, Fraction(3, 2)):
            self.assertGreater(covers(width), 0)
        self.assertGreater(covers(w, both=True), 0)
        phase = Fraction(3, 8)
        self.assertFalse(any(map(verdict, lap(w, phase))))
        self.assertEqual(sum(map(verdict, lap(w, phase+w))), 4)
        self.assertEqual([i for i, y in enumerate(lap(2*w, phase)) if verdict(y)], [5])

    def test_compare_after_the_sixth_knock(self):
        for bits in product((0, 1), repeat=9):
            expected = [int(sum(bits[i:i+6]) >= 3) for i in range(4)]
            self.assertEqual(list(windows(bits)), expected)
            for phase, delay in product(range(4), repeat=2):
                receipts = list(listen(bits, phase, delay))
                self.assertEqual(receipts, sorted([
                    Receipt(s+6, reader, expected[s])
                    for s, reader in [((phase-6) % 4, "Alice"), ((phase+delay) % 4, "Dido")]
                ]))
        # Both see 101010 in the first six places when Dido waits two.
        for n in range(6):
            self.assertEqual(list(listen([1, 0, 1, 0, 1, 0][:n], 2, 2)), [])
        self.assertEqual(list(listen([1, 0, 1, 0, 1, 0], 2, 2)),
                         [Receipt(6, "Alice", 1), Receipt(6, "Dido", 1)])
        with self.assertRaises(ValueError):
            list(windows([0, 2]))
        for bad in [(4, 0), (0, -1), (1.5, 0)]:
            with self.assertRaises(ValueError):
                list(listen([], *bad))

    def test_the_penny_cannot_close_the_clock(self):
        self.assertIsNone(exposure_penny([0, 0], complete=False))
        self.assertFalse(exposure_penny([0, 0], complete=True))
        self.assertTrue(exposure_penny([0, 1], complete=False))
        with self.assertRaises(ValueError):
            exposure_penny([2], complete=True)
        with self.assertRaises(ValueError):
            list(paired_windows([5]))


class PostTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = fresh(packet_blocks()[1])
        cls.near, cls.held = controls(cls.rows)

    def test_recover_every_date(self):
        self.assertEqual(len(self.rows), 136)
        self.assertEqual(max(map(max, self.rows.values())), 514)
        events = Counter()
        for p, row in self.rows.items():
            # Independent oracle, including every start that can reach a 1.
            good = [s for s in range(-5, max(row)+1)
                    if sum(t in row for t in range(s, s+6)) >= 3]
            if good:
                self.assertTrue(0 < min(good) <= max(good) < STARTS-1)
                self.assertTrue(p[0] >= 650)
                events[len(good)] += 1
            if p[0] >= 650:
                self.assertTrue(all(t % 2 == 0 for t in row))
            for phase in range(4):
                receipts = list(listen(tape(row), phase))
                self.assertEqual(Counter(r.observer for r in receipts), {"Alice": 129, "Dido": 129})
                self.assertTrue(all(6 <= r.date <= LENGTH for r in receipts))
                dates = [r.date for r in receipts if r.bit]
                self.assertEqual(list(paired_windows(dates)), good, (p, phase))
                self.assertEqual(exposure_penny((r.bit for r in receipts), complete=True), bool(good))
        self.assertEqual(events, {2: 2, 4: 3, 6: 1, 104: 2})

    def test_one_reader_can_hear_the_whole_wrong_tape(self):
        a, b, quiet = [self.rows[p] for p in ((650, 0, 3), (654, 0, 3), (650, -1, -2))]
        for phase in range(4):
            def read(row, who):
                return [r for r in listen(tape(row), phase) if r.observer == who]
            for who in ("Alice", "Dido"):
                self.assertEqual([read(x, who) for x in (a, b)].count(read(quiet, who)), 1)
        self.assertEqual([r for r in listen(tape(a), 0) if r.bit],
                         [Receipt(58, "Dido", 1), Receipt(498, "Dido", 1)])
        self.assertEqual([r for r in listen(tape(b), 0) if r.bit], [Receipt(36, "Alice", 1)])

    def test_delivering_together_and_holding_the_exits(self):
        for rows, total, positives, both, failures in (
            (self.rows, 460, [0, 8], 20, [0, 8, 16, 8]),
            (self.held, 380, [15, 0], 48, [20, 34, 41, 34]),
        ):
            self.assertEqual([sum(any(windows(tape(r))) for p, r in rows.items()
                                  if (p[0] > 0) == right) for right in (False, True)], positives)
            for d, missed in enumerate([0, 3, 6, 3]):
                bins, flashes, misses, errors = census(rows, d)
                self.assertEqual([bins[0, 1], bins[1, 0], bins[1, 1]],
                                 [6-missed, 6-missed, both+missed])
                self.assertEqual(sum(bins.values()), 544)
                self.assertEqual((flashes, misses, errors), (total, missed, failures[d]))

    def test_each_complete_tape_survives_as_a_permutation_of_phases(self):
        for row in self.rows.values():
            def play(f, delay):
                books = {"Alice": [], "Dido": []}
                for r in listen(tape(row), f, delay):
                    books[r.observer].append((r.date, r.bit))
                return books
            base = [play(f, 0) for f in range(4)]
            for f, d in product(range(4), range(1, 4)):
                self.assertEqual(play(f, d), {"Alice": base[f]["Alice"],
                                              "Dido": base[(f+d) % 4]["Dido"]})

    def test_outside_the_strips(self):
        self.assertEqual([i for i, bit in enumerate(windows(tape(self.near))) if bit], [92])
        self.assertEqual(sorted(self.near & set(range(92, 98))), [92, 95, 97])
        for phase in range(4):
            reports = listen(tape(self.near), phase)
            self.assertEqual([r.date for r in reports if r.bit], [] if phase % 2 else [98])
