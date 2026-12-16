from fractions import Fraction as Q
from itertools import combinations, islice
from math import atan2, cos, degrees, fsum, prod, radians, remainder, sin, sqrt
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
        # The largest discrepancy is below .0021" (term 14). A .01" tolerance
        # lets the last three printed terms change sign together.
        for k, c in enumerate(printed):
            self.assertAlmostEqual(coefs[k], c, delta=.0025)
        self.assertLess(abs(coefs[16]), .0005)

    def test_count_from_aphelion(self):
        # Recover the mean anomaly from the table's corrected angle. Both
        # angles start at aphelion, so Kepler's equation has a plus sign.
        e = .254236  # Werke III, p. 325
        for x, y in juno_grid(36).items():
            f = radians(x + y/3600)
            u = atan2(sqrt(1 - e*e)*sin(f), cos(f) - e)
            error = remainder(degrees(u + e*sin(u)) - x, 360)
            self.assertLess(abs(3600*error), .04)

    def test_two_signs_on_page_326(self):
        # The first cosine coefficient on each of Gauss's six interlaced
        # sets. Reflection reverses X and leaves cos(x) alone. Fable spotted
        # that the last two signs in the printed gamma-prime column violate it.
        grid = juno_grid(36)
        column = [fsum(grid[x]*cos(radians(x)) for x in range(a, 360, 60))/3
                  for a in range(0, 60, 10)]
        printed = [0, -217.757, -217.467, 0, -217.467, -217.757]
        for i, value in enumerate(column):
            expected = printed[i] if i < 4 else -printed[i]
            self.assertAlmostEqual(value, expected, places=3)

        # The next display has no constant and two sines in gamma-prime.
        self.assertAlmostEqual(fsum(printed), -870.448)
        self.assertAlmostEqual(fsum(column), 0)
        full = odd_fit(grid)

        def projection(values, k):
            return fsum(v*sin(radians(k*10*i)) for i, v in enumerate(values))/3

        for k, expected in ((6, -251.277), (12, -.167)):
            self.assertAlmostEqual(projection(printed, k), 0)
            self.assertAlmostEqual(projection(column, k), expected, places=3)
            # Multiplication by cos(x) puts this into harmonics k-1 and k+1.
            self.assertAlmostEqual(projection(column, k), full[k-2] + full[k])

    def test_hide_both_copies_of_the_answer(self):
        for n, minutes, seconds in ((12, 40, 24.207), (18, 39, 24.644)):
            grid = juno_grid(n)
            self.assertTrue({110, 250}.isdisjoint(grid))
            coefs = odd_fit(grid)
            self.assertEqual(len(coefs), n//2-1)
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

    def test_move_only_the_mark(self):
        a, b = juno_grid(12), juno_grid(18)
        twelve, eighteen = odd_fit(a), odd_fit(b)
        table = juno_grid(36)
        # Each row of the printed table gives a pair of reflected values.
        unseen = [x for x in range(10, 180, 10)
                  if {x, 360-x}.isdisjoint(a) and {x, 360-x}.isdisjoint(b)]
        self.assertEqual(unseen, [10, 50, 70, 110, 130, 170])
        for x in unseen:
            target = x*3600 + table[x]
            self.assertLess(abs(corrected(eighteen, x) - target),
                            abs(corrected(twelve, x) - target))
        angles = (corrected(twelve, 110), corrected(eighteen, 110),
                  110*3600 + table[110])
        # Moving every reading by up to .005" changes each coefficient by
        # at most .01". The larger fit uses eight sines.
        for mark, passed in ((80*3600 + 40*60, [True, False, False]),
                             (80*3600 + 39*60 + 25, [True, False, True])):
            self.assertEqual([a > mark for a in angles], passed)
            self.assertGreater(min(abs(a-mark) for a in angles), .08)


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
