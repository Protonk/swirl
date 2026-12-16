from fractions import Fraction as Q
from itertools import combinations, islice
from math import cos, fsum, prod, radians, sin
from unittest import TestCase

from growth.intercalary import almanac, corrected, cuts, juno_grid, odd_fit, prices
from growth.returns import DIDO, MOVED, appointments, visitors
from swirl.dido import intercalary_letters


class JunoTests(TestCase):
    def test_two_columns_and_both_signs(self):
        # Transcribe the DMS column separately from the total in arcseconds.
        dms = [(3, 50, 3830), (7, 38, 2147), (11, 20, 879), (14, 52, 4806),
               (18, 12, 4921), (21, 16, 1702), (23, 58, 4292), (26, 14, 5585),
               (27, 58, 5236), (29, 3, 2813), (29, 20, 3368), (28, 41, 210),
               (26, 55, 2277), (23, 55, 270), (19, 35, 79), (13, 57, 4052),
               (7, 16, 5833)]
        grid = juno_grid(36)
        for i, (d, m, s) in enumerate(dms, 1):
            magnitude = (360000*d + 6000*m + s)/100
            self.assertEqual(grid[10*i], -magnitude)
            self.assertEqual(grid[360-10*i], magnitude)
        self.assertEqual(grid[0], grid[180])
        self.assertEqual(grid[0], 0)
        # Gauss's printed final series, p. 326, gives sixteen terms.
        printed = [-104044.264, 16275.150, -3527.378, 873.511, -232.622,
                   64.848, -18.655, 5.491, -1.643, .494, -.149, .052,
                   -.017, .006, -.004, .003]
        coefs = odd_fit(grid)
        for k, c in enumerate(printed):
            self.assertAlmostEqual(coefs[k], c, delta=.01)
        self.assertLess(abs(coefs[16]), .01)

    def test_hide_both_copies_of_the_answer(self):
        for n, minutes, seconds in ((12, 40, 24.207), (18, 39, 24.644)):
            grid = juno_grid(n)
            self.assertTrue({110, 250}.isdisjoint(grid))
            coefs = odd_fit(grid)
            for x, correction in grid.items():
                self.assertAlmostEqual(corrected(coefs, x) - 3600*x, correction, places=7)
            # Independently fit sin(x) times a polynomial in cos(x), using
            # just the interior of the first half and Lagrange interpolation.
            nodes = [(cos(radians(x)), y/sin(radians(x)))
                     for x, y in grid.items() if 0 < x < 180]
            target = cos(radians(110))
            p = fsum(y * prod((target-b)/(a-b) for b, _ in nodes if b != a)
                     for a, y in nodes)
            angle = corrected(coefs, 110)
            self.assertAlmostEqual(angle, 110*3600 + sin(radians(110))*p, places=7)
            self.assertAlmostEqual(angle, 80*3600 + minutes*60 + seconds, places=3)
        self.assertEqual(110*3600 + juno_grid(36)[110], 80*3600 + 39*60 + 26.32)


class PromiseTests(TestCase):
    def test_literal_truncation(self):
        self.assertEqual(list(cuts(596)), [])
        self.assertEqual(list(cuts(597)), [(598, 947)])
        t = Q(3**598, 1 << 947)
        # Both neighbours have a factor of three in the denominator. No ties.
        delta = Q(1, 3 << 947)
        a, b = t-delta, t+delta
        self.assertTrue(DIDO < a < t < b < MOVED)
        self.assertEqual(int(a * 2**946), int(b * 2**946))
        self.assertEqual(int(a * 2**947), 3**598 - 1)
        self.assertEqual(int(b * 2**947), 3**598)
        rows = [bytes(y for _, y in islice(appointments(z), 600))
                for z in (DIDO, a, b, MOVED)]
        self.assertEqual(len({r[:597] for r in rows}), 1)
        self.assertEqual([r[594:] for r in rows],
                         [bytes([1, 0, 1, 1, 0, 1])]*2 + [bytes([1, 0, 1, 0, 1, 1])]*2)

    def test_launch_costs(self):
        self.assertEqual(list(prices([596, 597, 1000, 10000, 100000])),
                         [(596, 1, 0, 0), (597, 2, 1, 947), (1000, 2, 1, 947),
                          (10000, 11, 4, 10433), (100000, 87, 7, 157741)])

    def test_first_different_letter_on_every_pair_of_rows(self):
        edges, rows = almanac(10000)
        self.assertEqual(len(rows), 11)
        for i, row in enumerate(rows):
            plan = intercalary_letters(rows, i)
            self.assertEqual(len(plan), 10000)
            self.assertEqual([j for j, post in enumerate(plan) if post],
                             [j-1 for j in range(1, len(row)) if not row[j]])
        for a, b in combinations(rows, 2):
            j = next(i for i in range(len(a)) if a[i] != b[i])
            self.assertGreater(j, 0)
            self.assertEqual(a[j-1], 1)
        self.assertEqual(rows[0], bytes(islice(visitors(DIDO), 10001)))
        self.assertEqual(rows[-1], bytes(islice(visitors(MOVED), 10001)))
        with self.assertRaises(ValueError):
            intercalary_letters(rows, -1)
