"""Controls from deletion masks, the original clock rules and the paper's table."""

import csv
import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from fractions import Fraction as Q
from itertools import compress, product
from random import Random
from unittest.mock import patch

from swirl.dido import marked_triples
from swirl.echo_joins import clock_mark_rate, clock_return_probability
from swirl.echo_joins import half_clock, joins, max_contrast_keep, reports
from sampling import main, sweep
from tests.tape import tape_law


class TapeTests(unittest.TestCase):
    def test_every_binary_tape_and_mask_through_seven(self):
        rates = (Q(0), Q(1, 3), Q(1, 2), Q(1))
        for size in range(8):
            masks = list(product((0, 1), repeat=size))
            weights = [[q**sum(m) * (1-q)**(size-sum(m)) for m in masks] for q in rates]
            for tape in product((0, 1), repeat=size):
                tallies = []
                for mask in masks:
                    word = list(compress(tape, mask))
                    marks = sum(a == b == 0 for a, b in zip(word, word[2:]))
                    triples = len(word[2:])
                    self.assertEqual(marked_triples(iter(word)), (marks, triples))
                    tallies.append((marks, triples))
                results = sweep(iter(tape), rates, exact=True)
                for r, law in zip(results, weights):
                    marks = sum(m*p for (m, _), p in zip(tallies, law))
                    triples = sum(t*p for (_, t), p in zip(tallies, law))
                    self.assertEqual(r.expected_marks, marks)
                    self.assertEqual(r.expected_triples, triples)
                    self.assertEqual(r.pooled_rate, marks/triples if triples else None)

    def test_pooling_weights_each_triple_equally(self):
        r, = sweep([0, 1, 1, 0], ["0.5"], exact=True)
        self.assertEqual((r.expected_kept, r.expected_marks, r.expected_triples, r.pooled_rate),
                         (2, Q(1, 8), Q(3, 8), Q(1, 3)))

    def test_one_event_call_per_report_and_rate_order(self):
        seen = []

        def event(letter):
            seen.append(letter)
            return letter == "a"

        tape = "abaaac"
        rates = ["1/3", 1, 0, "1/3"]
        rows = sweep(iter(tape), iter(rates), event=event)
        self.assertEqual(seen, list(tape))
        self.assertEqual(rows[0], rows[-1])
        self.assertEqual((rows[1].expected_marks, rows[1].expected_triples),
                         marked_triples(tape, event=event))
        self.assertIsNone(rows[2].pooled_rate)
        for r in rows:
            self.assertEqual(r.length, len(tape))
        exact, = sweep(tape, ["1/3"], event=event, exact=True)
        self.assertAlmostEqual(rows[0].pooled_rate, exact.pooled_rate, places=14)

    def test_small_probability_and_long_constant_tape(self):
        small, long = sweep((0 for _ in range(10000)), [1e-10, .1])
        self.assertGreater(small.expected_triples, 0)
        self.assertEqual(small.pooled_rate, 1)
        self.assertAlmostEqual(long.expected_triples, 998, places=10)
        self.assertEqual(long.pooled_rate, 1)

    def test_invalid_rates_before_reading(self):
        def untouched():
            self.fail("consumed the tape")
            yield 0
        for keeps in ([], [-.1], ["9/8"], [float("nan")], [1, "1e-200"]):
            with self.assertRaises(ValueError):
                sweep(untouched(), keeps)


class ClockTests(unittest.TestCase):
    def test_replay_original_rules(self):
        for d in (None, 1, 4):
            cuts = joins(200, 1, .5, Random(81), pennies=d, origin=.5)
            self.assertEqual(list(half_clock(200, pennies=d, seed=81)), list(reports(cuts)))

    def test_average_over_actual_clock_histories(self):
        # Generate words from closing bits, rereads and faces, without scrap labels.
        rates = (Q(1, 3), Q(1, 2), Q(1))
        for n in (3, 4, 5):
            for d in (None, 1, 2, 3):
                law = tape_law(n, Q(1, 2), 1, Q(1, 2), d)
                means = [0] * len(rates)
                for word, mass in law.items():
                    for i, row in enumerate(sweep(word, rates, exact=True)):
                        means[i] += mass * row.pooled_rate
                self.assertEqual(means, [clock_mark_rate(q, d, length=n) for q in rates])

    def test_paper_and_endpoints(self):
        for d, rate in zip((None, 1, 2, 3), (Q(1, 16), Q(1, 18), Q(45, 784), Q(71, 1200))):
            self.assertEqual(clock_mark_rate(Q(1, 2), d), rate)
            self.assertEqual(clock_mark_rate(1, d), Q(3, 64) if d == 1 else Q(1, 16))
            self.assertIsNone(clock_mark_rate(0, d))
            self.assertIsNone(clock_mark_rate(1, d, length=2))
        self.assertEqual(clock_mark_rate(Q(1, 3), 20, length=21), Q(1, 16))
        self.assertLess(clock_mark_rate(Q(1, 3), 20, length=22), Q(1, 16))

    def test_peak_against_grid_and_finite_boundary(self):
        for d in (1, 2, 3, 20, 100):
            q = max_contrast_keep(d)
            for i in range(1, 1001):
                self.assertLessEqual(clock_mark_rate(q, d), clock_mark_rate(i/1000, d))
        q = max_contrast_keep(20)
        self.assertAlmostEqual(q, .07922161148546569, places=14)
        self.assertAlmostEqual(clock_mark_rate(q, 20, length=400),
                               clock_mark_rate(q, 20), places=14)
        self.assertLess(clock_mark_rate(.05, 20, length=40), clock_mark_rate(q, 20, length=40))

    def test_rounding_can_erase_the_signal(self):
        self.assertEqual(clock_mark_rate(.5, 57), 1/16)
        exact = 1 - 16*clock_mark_rate(Q(1, 2), 57)
        self.assertGreater(exact, 0)
        self.assertEqual(clock_return_probability(.5, 57), float(exact))

    def test_boundary_term_is_bounded_by_zero_or_one_delivery(self):
        for d in (1, 2, 3, 20):
            for q in (Q(1, 10), Q(1, 3), Q(1, 2), Q(3, 4)):
                z = 1 - q
                signal = 1 - 16*clock_mark_rate(q, d)
                slope = signal * (2/q - (d-1)/z - 2*d*z**(d-1)/(2-z**d))
                for n in (3, 8, 22, 100):
                    finite = 1 - 16*clock_mark_rate(q, d, length=n)
                    tail = 2*z**n + n*q*z**(n-1)
                    triples = n*q - 2 + tail
                    self.assertLessEqual(abs(triples*(finite-signal) - q*z*slope), tail)


class CommandTests(unittest.TestCase):
    def run_csv(self, *args, text=""):
        output = io.StringIO()
        with patch("sys.stdin", io.StringIO(text)), redirect_stdout(output):
            main(list(args))
        return list(csv.DictReader(io.StringIO(output.getvalue())))

    def test_named_column_undated_and_no_triple(self):
        rows = self.run_csv("--input", "-", "--column", "count", "--keep", "1/2", "0",
                            "--exact", text="day,count\n1,0\n2,1\n3,1\n4,0\n")
        self.assertEqual(rows[0]["pooled_rate"], "1/3")
        self.assertEqual(rows[1]["pooled_rate"], "")
        self.assertNotIn("stationary_rate", rows[0])
        # A nonzero number too small for binary64 is still a nonzero observation.
        row, = self.run_csv("--input", "-", "--keep", "1", text="1e-400\n0\n0\n")
        self.assertEqual(float(row["pooled_rate"]), 0)

    def test_seeded_clock_and_rates(self):
        rows = self.run_csv("--clock", "3", "--length", "10", "--seed", "25",
                            "--keep", "1/2", "1", "--exact")
        self.assertEqual(rows[0]["stationary_rate"], "71/1200")
        self.assertEqual(rows[0]["stationary_return"], "4/75")
        self.assertEqual(rows[0]["model_pooled_rate"], "977/16448")
        self.assertEqual(rows[1]["pooled_rate"], "1/8")
        row, = self.run_csv("--clock", "20", "--length", "10", "--keep", "peak")
        self.assertEqual(float(row["keep"]), max_contrast_keep(20))
        row, = self.run_csv("--clock", "free", "--length", "0", "--keep", ".5")
        self.assertEqual(row["model_pooled_rate"], "")
        self.assertEqual(float(row["stationary_rate"]), 1/16)

    def test_reject_ambiguous_or_missing_data(self):
        for text in ("0\n\n0\n", "NaN\n", "1,2\n", "x\n"):
            with self.assertRaises(SystemExit), redirect_stderr(io.StringIO()):
                self.run_csv("--input", "-", text=text)
        for header in ("a,b", "c,c"):
            with self.assertRaises(SystemExit), redirect_stderr(io.StringIO()):
                self.run_csv("--input", "-", "--column", "c", text=header + "\n1,0\n")
        with self.assertRaises(SystemExit), redirect_stderr(io.StringIO()):
            self.run_csv("--clock", "free", "--keep", "peak")


if __name__ == "__main__":
    unittest.main()
