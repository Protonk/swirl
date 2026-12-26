from functools import lru_cache
from itertools import product
from math import comb
import unittest

from notes.together import pair, replay
from swirl import slips, underway as way


class TwoRoads(unittest.TestCase):
    def test_both_orders_of_the_stalled_pair(self):
        a, b, _ = pair.three()
        for first, second in ((a, b), (b, a)):
            with self.subTest(first=first):
                u, v = first[1], second[1]
                self.assertEqual(replay.share(u, v, 0, 0), (223, 223))
                self.assertEqual(replay.share(u, v, 1, 1), (370, 370))
                repaired = replay.share(u, v, 0, 1)
                self.assertIsNotNone(slips.move(repaired))
                self.assertLessEqual(pair.refill(first[0], repaired)[0], 4)

    def test_missing_input_gives_no_paper(self):
        roads = way.paths(5, 11)
        stock = way.run({"a": (83, 43)}, roads)
        self.assertEqual(stock, {"a5": (544, 879)})
        self.assertEqual(way.run(stock, roads), stock)
        stock["b"] = (77, 40)
        out = way.run(stock, roads)
        self.assertEqual(out, {"leaving": (9597, 15527)})
        self.assertEqual(way.run(out, roads), out)

    def test_every_order(self):
        roads = way.paths(5, 11)
        u, v, dead = replay.collision(0, 1)
        self.assertEqual(dead, (160, 160))
        self.assertIsNone(pair.release(u))
        self.assertIsNotNone(pair.release(v))

        @lru_cache(None)
        def orders(items):
            stock = dict(items)
            total = 0
            for stage in roads.values():
                after = stage.fire(stock)
                if after is not None:
                    total += orders(tuple(sorted(after.items())))
            if total:
                return total
            self.assertEqual(stock, {"leaving": (9597, 15527)})
            return 1

        self.assertEqual(orders((("a", u["leaving"]), ("b", v["leaving"]))), comb(16, 5))

    def test_fresh_arrivals(self):
        hands = []
        for height, x, side in product(range(35, 51), (3, 5), (False, True)):
            end = replay.source(height, x, side)
            raw = way.CROSS_AGAIN.fire(end)
            hands.append((raw["resident"], raw["leaving"], pair.release(end) is not None))
        for (resident, a, first), (_, b, second) in product(hands, repeat=2):
            for i, j, enabled in ((0, 1, first and second), (1, 2, first), (5, 11, True)):
                if enabled:
                    joined = replay.share(a, b, i, j)
                    self.assertIsNotNone(slips.move(joined))
                    attempts, filled = pair.refill(resident, joined)
                    self.assertLessEqual(attempts, 4)
                    self.assertNotEqual(max(filled["resident"]), max(filled["seat"]))
                    self.assertIsNotNone(slips.move(slips.join(*filled.values())))

    def test_all_shorter_walks(self):
        self.assertEqual(replay.shorter(), 72)

    def test_one_success_with_no_assigned_road(self):
        for total in range(16):
            for i in range(total//2+1):
                u, v, dead = replay.collision(i, total-i)
                self.assertTrue(pair.release(u) or pair.release(v))
                self.assertIsNone(slips.move(dead))

    def test_unpaid_extra_move(self):
        a, b, dead = replay.collision(6, 11)
        self.assertEqual((a["leaving"], b["leaving"]), ((993, 498), (89, 46)))
        self.assertEqual(dead, (27344, 27344))
        self.assertIsNotNone(slips.move(replay.share(a["leaving"], b["leaving"], 5, 11)))
