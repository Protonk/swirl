import unittest
from itertools import product

from notes.together import one_check, replay
from swirl import slips


class OneCheck(unittest.TestCase):
    def test_cheaper(self):
        trials = list(one_check.cheaper())
        self.assertCountEqual([p for p, *_ in trials],
                              [(i, n-i) for n in range(3) for i in range(n+1)])
        for _, _, _, joined in trials:
            self.assertIsNone(slips.move(joined))

    def test_one_two(self):
        for sides in product((False, True), repeat=2):
            a, b = one_check.arrivals(40, 37, *sides)
            self.assertIsNotNone(slips.move(replay.share(a, b, 1, 2)))
