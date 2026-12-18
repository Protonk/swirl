"""The three houses can act without a date. We compare their dated films."""

from itertools import permutations, product
from unittest import TestCase

from growth.any_one import (B_DOOR, FIRST, HOUSES, RULES, SIGNS, VISITOR, Post,
                            advance, all_orders, alternatives, census, change,
                            dated_counts, empty_road, film, forced_records, full_road,
                            matches, mirror, receipt, traffic, visit)


class Envelopes(TestCase):
    def test_every_local_input(self):
        for rule, switch, ink, arrivals in product(RULES, "01", product("+-", repeat=2),
                                                   product("+-0", repeat=2)):
            doors, mail = "".join(ink), "".join(arrivals)
            after, left, out = visit(switch, doors, mail, rule)
            self.assertEqual(visit(after, left, out, rule, undo=True), (switch, doors, mail))
            self.assertEqual(mail.count("0"), out.count("0"))
            differences = sum(x != "0" and x != d for x, d in zip(mail, doors))
            self.assertEqual((doors[0] == doors[1]) ^ (left[0] == left[1]), differences % 2)
            if rule == "doors":
                self.assertEqual(switch != after, "0" not in mail and doors[0] == doors[1])

    def test_orders_and_frontiers(self):
        for start in (FIRST, VISITOR, "111+0-00-------", "111+0-00--+---+"):
            for rule in RULES:
                expected = advance(start, rule)
                partial = {}
                for order in permutations(HOUSES):
                    p = Post.from_frame(start, rule)
                    for n, i in enumerate(order):
                        pending = frozenset(order[n:])
                        self.assertEqual({j for j in HOUSES if p.ready(j)}, pending)
                        self.assertEqual(partial.setdefault(pending, p.snapshot()), p.snapshot())
                        p.serve(i)
                        if n < 2:
                            with self.assertRaises(ValueError):
                                p.frame()
                            with self.assertRaises(ValueError):
                                p.serve(i)
                    self.assertEqual(p.frame(), expected)
                    for i in order:
                        p.serve(i, undo=True)
                    self.assertEqual(p.frame(), start)

    def test_a_road_with_only_blanks(self):
        for a, expected in (("--", (85, 86)), ("+-", (86, 85))):
            p = empty_road(0, a)
            opening = p.snapshot()
            cw, ccw = [0]*3, [0]*3
            for n in range(342):
                self.assertEqual([j for j in HOUSES if p.ready(j)], [n % 3])
                i = n % 3
                mail, out = p.serve(i)
                cw[i] += mail[0] != "0"
                ccw[i] += mail[1] != "0"
                if i == 1:
                    self.assertEqual((mail[1], out[0]), ("0", "0"))
                if i == 2:
                    self.assertEqual((mail[0], out[1]), ("0", "0"))
                self.assertEqual(p.snapshot() == opening, n == 341)
            self.assertEqual((cw[0], ccw[0]), expected)
            self.assertEqual(cw, ccw[-1:] + ccw[:-1])
            for n in reversed(range(342)):
                p.serve(n % 3, undo=True)
            self.assertEqual(p.snapshot(), opening)

    def test_opposite_precedence_identical_receipts(self):
        records = forced_records()
        self.assertEqual([len(r) for r in records], [114]*3)
        self.assertEqual([all_orders(empty_road(n), records) for n in range(3)],
                         [(342, 342), (684, 1026), (798, 1368)])
        for n, orders in enumerate((("ABC",), ("ABC", "ACB"), ("ACB",))):
            for order in orders:
                p = empty_road(n)
                start = p.snapshot()
                for t in range(114):
                    for house in order:
                        i = "ABC".index(house)
                        self.assertEqual(receipt(p, i), records[i][t])
                self.assertEqual(p.snapshot(), start)
        # A counter that can read both directions of every road can tell.
        self.assertEqual([sum(map(len, empty_road(n).cw)) for n in range(3)], [1, 2, 3])
        with self.assertRaises(AssertionError):
            all_orders(empty_road(2, a="+-"), records)

    def test_every_envelope_full(self):
        records = forced_records(full_road)
        self.assertEqual([len(row) for row in records], [2]*3)
        self.assertEqual([all_orders(full_road(n), records) for n in (0, 2)],
                         [(6, 6), (14, 24)])
        for row in records:
            for before, mail, outgoing, after in row:
                self.assertNotIn("0", mail+outgoing)
                self.assertEqual(before[1].translate(SIGNS), after[1])
        for pair in ("--", "-+", "+-", "++"):
            p = full_road(1, pair)
            for t in range(2):
                batch = [receipt(p, i) for i in HOUSES]
                self.assertEqual(batch == [r[t] for r in records], pair == "--" and t == 0)
            with self.assertRaises(AssertionError):
                all_orders(full_road(1, pair), records)

    def test_the_other_road_allows_six_orders(self):
        for setup in (empty_road, full_road):
            forced = setup(0)
            start = forced.snapshot()
            while True:
                i, = (i for i in HOUSES if forced.ready(i))
                forced.serve(i)
                self.assertTrue(forced.cw[i-1] or forced.ccw[i])
                if forced.snapshot() == start:
                    break
            after_two = set()
            for first, second in ((0, 2), (2, 0)):
                p = setup(2)
                self.assertEqual([i for i in HOUSES if p.ready(i)], [0, 2])
                p.serve(first)
                self.assertEqual([i for i in HOUSES if p.ready(i)], [second])
                p.serve(second)
                self.assertTrue(all(p.ready(i) for i in HOUSES))
                after_two.add(p.snapshot())
            self.assertEqual(len(after_two), 1)
            start, = after_two
            ends = set()
            for order in permutations(HOUSES):
                p = Post(*start)
                for i in order:
                    p.serve(i)
                    if i == order[0]:
                        self.assertFalse(p.cw[i-1] or p.ccw[i])
                self.assertTrue(all(p.ready(i) for i in HOUSES))
                ends.add(p.snapshot())
            self.assertEqual(len(ends), 1)


class Films(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.frames = film()
        cls.same, cls.reflected = matches(cls.frames)

    def test_when_the_marks_are_consulted(self):
        self.assertEqual(traffic(film(VISITOR, "letters")), (17, 10, 4, 3))
        self.assertEqual(traffic(film(VISITOR, "doors")), (12, 6, 0, 0))
        self.assertEqual(traffic(film(VISITOR, "comparisons")), (6507, 4002, 1998, -39))

    def test_all_dates(self):
        frames = self.frames
        self.assertEqual(traffic(frames), (7446, 4602, 2334, -60))
        self.assertEqual(len(set(frames)), len(frames))
        for i, s in enumerate(frames):
            t = frames[i-1]
            self.assertEqual(advance(s, undo=True), t)
            self.assertEqual(advance(mirror(t)), mirror(s))
            self.assertEqual(advance(t.translate(SIGNS)), s.translate(SIGNS))
            self.assertEqual(s.count("-") % 2, FIRST.count("-") % 2)
        self.assertEqual([sum(all(x in index for x in alternatives(s)) for s in frames)
                          for index in (self.same, self.reflected)], [15, 9])

    def test_no_sign_privileged(self):
        for t, index, dates in (
                (0, self.same, [3491, 6961, 7188, 3370, 4488, 4285, 4074, 1601, 5900]),
                (484, self.reflected, [2351, 2408, 1038, 5900, 6321, 4488, 4535, 5255, 1209])):
            s = self.frames[t]
            self.assertEqual([index[x] for x in alternatives(s)], dates)
            # With one letter at each house the first services only move signs.
            self.assertEqual(set(map(advance, alternatives(s))), set(alternatives(advance(s))))

    def test_same_occasion_at_b(self):
        for t, result, last in ((0, (7446, 4602, 2334, -60), 18),
                                (484, (7446, 4602, 2334, 60), 31),
                                (1186, (498, 296, 136, 0), 14)):
            s = self.frames[t]
            self.assertEqual((s[:3], s[5:9], s[11:13]), ("111", "-00-", "--"))
            self.assertEqual(s[3:5].replace("0", ""), "+")
            self.assertEqual(traffic(film(change(s, B_DOOR))), result)
            counts = list(dated_counts(s))
            self.assertEqual((counts[0], len(counts)-1, counts[-2:]), (512, last, [4, 2]))
        self.assertEqual(self.frames[1186], FIRST[:3] + FIRST[3:5][::-1] + FIRST[5:])

    def test_all_balanced_openings(self):
        counts = census()
        self.assertEqual(sum(n*k for n, k in counts.items()), 81920)
        self.assertEqual((sum(counts.values()), max(counts), counts[max(counts)]), (1028, 7446, 4))
