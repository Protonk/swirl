"""Checks for The Dark Window, including the inference without a periodic clock."""

import unittest
from collections import Counter
from itertools import combinations, product
from math import gcd

from swirl.dido import pond_steps
from swirl.pond import GIFT, ORDER, WINTER, clocks, lines, observations, supper, watch


class PondTests(unittest.TestCase):
    def test_count_only_between_sightings(self):
        # All choices of stays and advances in ten steps, on two to seven houses.
        for n in range(2, 8):
            for moves in product((0, 1), repeat=10):
                for start in range(n):
                    dark = start
                    hits = [dark == 0]
                    for tick, move in enumerate(moves, 1):
                        dark += move
                        hits.append((tick - dark) % n == 0)
                    visits = [t for t, hit in enumerate(hits) if hit]
                    expected = sum(moves[visits[0]:visits[-1]]) if visits else 0
                    self.assertEqual(pond_steps(iter(hits), n), expected)
        with self.assertRaises(ValueError):
            pond_steps([1, 0, 1])

    def test_first_three_weeks_then_the_gift(self):
        bits = observations(WINTER)
        self.assertEqual(pond_steps(bits), 21)
        self.assertEqual([sum(a not in r and b not in r for r in WINTER + GIFT[:-1])
                          for a, b in ("12", "23", "13")], [23, 23, 19])
        possible = [c for p in range(7, 49) for c in clocks(bits, p)]
        self.assertEqual(len(set(possible)), 6)
        self.assertEqual({len(c) for c in possible}, {47})
        for c in possible:
            self.assertEqual(lines(watch(c))[:21], WINTER)
        for n, left in enumerate([2, 2, 1, 1, 1, 1, 1], 1):
            possible = [c for c in possible if lines(watch(c))[21:21+n] == GIFT[:n]]
            self.assertEqual(len(possible), left)
        clock, = possible
        self.assertEqual([clock.count(h) for h in "1234567"], [8, 1, 8, 7, 7, 8, 8])
        self.assertEqual([t for t in range(189) if clock[t % 47] == "2"], [11, 58, 105, 152])
        strip = lines(watch(clock))
        self.assertEqual(strip[:38], list(supper(38)))
        self.assertEqual(strip[38:42], ["56", "67", "71", "12"])
        for cut in range(7):
            rows = lines(watch(clock), cut)
            self.assertEqual(rows.count("-"), 6)
            order = ORDER[cut:] + ORDER[:cut]
            expected = Counter(zip(order, order[1:]))
            if order[0] not in "23":
                expected["1", "3"] += 1
            self.assertEqual(Counter(p for r in rows for p in combinations(r, 2)), expected)

    def test_arbitrary_stays(self):
        # All dwell times 1..3, for coprime periods on two to seven houses.
        for n in range(2, 8):
            for stays in product((1, 2, 3), repeat=n):
                p = sum(stays)
                if gcd(n, p) != 1:
                    continue
                clock = [h for h, stay in enumerate(stays) for _ in range(stay)]
                bits = [clock[t % p] == t % n for t in range(n*p)]
                self.assertEqual(sum(not any(bits[t:t+n]) for t in range(0, n*p, n)), n-1)
                for s in range(p):
                    self.assertEqual([t % n for t in range(s, n*p, p) if bits[t]], [clock[s]])
