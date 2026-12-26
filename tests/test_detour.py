import unittest

from notes.together import detour, pair, replay
from swirl import slips


class ExtraAddition(unittest.TestCase):
    def test_least_totals(self):
        for choices, expected in (
                (detour.FIXED, [(5, 11)]),
                (detour.FIRST, [(10, 65), (34, 41)]),
                (detour.EITHER, [(83, 118)]),
                (detour.BOTH, [(174, 999)])):
            with self.subTest(choices=choices):
                self.assertEqual(detour.minimum(choices, sum(expected[0])), expected)
        self.assertFalse(detour.safe(41, 34, detour.FIRST))
        self.assertTrue(detour.safe(5, 83, detour.FIRST))

    def test_without_the_shared_limit(self):
        u, v, dead = replay.collision(84, 119)
        self.assertEqual(dead[0], dead[1])
        # These two also pass the final checks. Neither hand needs that fact.
        a, b = pair.release(u)[1], pair.release(v)[1]
        for i, j in detour.BOTH:
            with self.subTest(extra=(i, j)):
                first = slips.move(a) if i else a
                second = slips.move(b) if j else b
                trial = replay.share(first, second, 83, 118)
                self.assertEqual(slips.move(trial) is None, bool(i and j))
                free = replay.share(first, second, 174, 999)
                self.assertIsNotNone(slips.move(free))

    def test_divisibility_against_both_road_orders(self):
        for i in range(17):
            for j in range(17):
                trial = replay.collision(i, j)
                if trial is not None:
                    _, _, joined = trial
                    self.assertEqual(joined[0], joined[1])
                self.assertEqual(trial is None, detour.safe(j, i, detour.FIXED))
