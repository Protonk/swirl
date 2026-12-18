"""Finite checks for the one-bit recorder and the translated blocks."""

from collections import Counter
import csv
from itertools import combinations, product
from pathlib import Path
from unittest import TestCase

from swirl.dido import arrival_marks, hear_doors, hear_trade, packet_side, silence_endings, silences
from growth.packets import packet_blocks
from growth.room import Room, opened
from growth.tapes import (answers, census, door_counts, record, relative, report,
                          strip, strip_counts, witnesses)

DATA = Path(__file__).resolve().parents[1] / "growth/tape-data"


class TapeTests(TestCase):
    def test_ages_and_ends(self):
        self.assertEqual(silences([0, 0]), ({}, None))
        self.assertEqual(silences([0, 1, 1]), ({}, 0))
        self.assertEqual(silences([0, 1, 0, 1, 0, 0]), ({1: 1}, 2))
        self.assertEqual(list(silence_endings([(), (3,), (), (6, 9), (8,), ()])),
                         [(3, 1, (6, 9))])
        with self.assertRaises(ValueError):
            silences([1, 0, 2])
        with self.assertRaises(ValueError):
            silences([]).dark(-1)

    def test_darkness_inverts_all_nonempty_runs_including_the_tail(self):
        for n in range(9):
            for tape in product((0, 1), repeat=n):
                data = silences(tape)
                hist = data.closed.copy()
                if data.age:
                    hist[data.age] += 1
                dark = [data.dark(a) for a in range(n+2)]
                for a, measured in enumerate(dark):
                    last = None
                    observed = 0
                    for t, bit in enumerate(tape):
                        if bit:
                            last = t
                        if last is not None and t-last > a:
                            observed += 1
                    self.assertEqual(measured, observed)
                for k in range(1, n+1):
                    self.assertEqual(dark[k-1]-2*dark[k]+dark[k+1], hist[k])

    def test_first_breaks(self):
        post = opened(4, 4, 80)
        a, b = (record(Room(post, rule), 96) for rule in ("local", "held"))
        self.assertEqual({p: min(r) for p, r in a.items()}, {p: min(r) for p, r in b.items()})
        self.assertEqual(min(min(a[p].keys() ^ b[p].keys()) for p in a if a[p].keys() != b[p].keys()), 6)
        self.assertEqual(min(t for p in a for t in a[p] if a[p][t] != b[p].get(t)), 5)
        p = (-1, -3, -2)
        self.assertEqual(report(a[p], 5)[1], [(3, 1, (80,)), (5, 1, (82,))])
        self.assertEqual(report(b[p], 5)[1], [(3, 1, (80,)), (5, 1, (9,))])
        p = (2, 0, -3)
        self.assertEqual(report(a[p], 6)[0], ({3: 1}, 0))
        self.assertEqual(report(b[p], 6)[0], ({}, 4))

    def test_census(self):
        with (DATA/"census.csv").open() as f:
            rows = list(csv.DictReader(f))
        for r in rows:
            if int(r['t']) <= 16:
                room = Room(opened(4, 4, int(r['warm'])), r['rule'])
                d = census(record(room, int(r['t'])), int(r['t']))
                self.assertEqual(d, {k: int(r[k]) for k in d})
        with (DATA/"completed.csv").open() as f:
            hist = list(csv.DictReader(f))
        for r in rows:
            if int(r['t']) not in (4096, 65536):
                continue
            bins = {int(h['length']): int(h['completed']) for h in hist if
                    (h['warm'],h['rule'],h['elapsed']) == (r['warm'],r['rule'],r['t'])}
            self.assertEqual(sum(bins.values()), int(r['closed']))
            self.assertEqual(sum(k*v for k,v in bins.items()), int(r['zeros']))
            self.assertEqual(max(bins), int(r['max']))


class PacketTapeTests(TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.blocks = packet_blocks()
        cls.rows = witnesses(cls.blocks)

    def test_fresh_strips(self):
        self.assertEqual(strip_counts(self.blocks[-1], -234),
                         dict(sites=76, ones=360, closed=284, max=123,
                              even=42, changed=0, endings=0, several=0))
        self.assertEqual(strip_counts(self.blocks[1], 650),
                         dict(sites=60, ones=2074, closed=2014, max=57,
                              even=0, changed=30, endings=212, several=124))

    def test_without_a_clock_or_a_last_call(self):
        books = {s: strip(self.blocks[s], x, doors=True) for s, x in ((-1, -234), (1, 650))}
        language = {s: {''.join(arrival_marks(row.values())) for row in rows.values()}
                    for s, rows in books.items()}
        self.assertEqual(door_counts(self.blocks[-1], -234), (0, 0, {-1: 26, None: 50}))
        self.assertEqual(door_counts(self.blocks[1], 650), (8, 32, {1: 60}))
        for s, rows in books.items():
            other = language[-s]
            shifted = strip(self.blocks[s], min(p[0] for p in rows) + self.blocks[s].shift,
                            doors=True)
            for (x, y, z), row in rows.items():
                self.assertEqual(relative(row), relative(shifted[x+self.blocks[s].shift, y, z]))
                word = ''.join(arrival_marks(row.values()))
                for i in range(len(word)+1):
                    part = word[:i]
                    expected = None if any(w.startswith(part) for w in other) else s
                    self.assertEqual(hear_doors(part), expected)
                if hear_doors(word) is None:
                    self.assertEqual(word, '010')
                    self.assertEqual(len(set(row.values())), 1)
        self.assertEqual(list(books[1][653, 0, 4].values())[:4], [(13,)] * 4)
        # An arbitrary relabelling of the entrances leaves these readings alone.
        self.assertIsNone(hear_doors(arrival_marks([(13,)]*3)))
        self.assertEqual(hear_doors(arrival_marks([(13,)]*4)), 1)

    def test_one_bit_already_on_the_door(self):
        visits = strip(self.blocks[-1], -234, doors=True)[-232, -1, 0].values()
        self.assertEqual(hear_doors(arrival_marks(visits)), -1)
        self.assertEqual(hear_doors(arrival_marks(visits, ink=(5,))), 1)

    def test_speaks_at_the_call(self):
        def until(verdict):
            yield from verdict
            raise AssertionError('asked for a later visit')
        self.assertEqual(hear_doors(until('001010')), -1)
        self.assertEqual(hear_trade(until([(2,), (4, 5)])), 1)
        self.assertEqual(hear_trade(until([(3,)]*16), register=True), 1)
        self.assertIsNone(hear_trade([(3,)]*15, register=True))

    def test_seals(self):
        block = self.blocks[1]
        a, b, c = [strip(block, x)[x, 0, 2] for x in (650, 658, 666)]
        self.assertEqual((len(a), min(a), max(a)), (114, 4236, 4748))
        self.assertEqual(relative(a).keys(), relative(b).keys())
        self.assertEqual(relative(a), relative(c))
        self.assertEqual((relative(a)[22], relative(b)[22]), ((273,), (24,)))
        self.assertEqual(max(k for k in relative(a) if k < 22), 18)

    def test_direction_and_price(self):
        left, right = self.rows[-1], self.rows[1]
        # No positive knock is universally lit in either strip, even after
        # the last recorded flash. At zero both sides always report one.
        for rows in (left, right):
            self.assertEqual(frozenset.intersection(*rows), {0})
        self.assertEqual(max(min(a ^ b) for a in left for b in right), 22)
        for pair in combinations(range(1, 26), 2):
            self.assertTrue(answers(left, pair).keys() & answers(right, pair).keys())
        for side, rows in self.rows.items():
            for row in rows:
                self.assertEqual(packet_side(8 in row, 26 in row), side)
                self.assertEqual(-packet_side(86 in row, 156 in row), side)
                parity = sum(t in row for t in (7, 8, 22)) % 2
                self.assertEqual(2*parity-1, side)
        self.assertEqual(answers(right, (8, 26)), Counter({"01": 30, "10": 30}))
        self.assertEqual(answers(left, (86, 156)), Counter({"01": 38, "10": 38}))
        with self.assertRaises(ValueError):
            packet_side(1, 1)
