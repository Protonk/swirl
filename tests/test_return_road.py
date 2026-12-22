"""Only calls delivered to Alice, including the missing ones."""
from itertools import permutations
import unittest

from swirl import dido, nine, slips


def release(home, away, reverse):
    sent = slips.move(away)
    delivered = sent[::-1] if reverse else sent
    joined = slips.join(home, delivered)
    return joined, (sum(away), *nine.listen(joined, 2))


class ReturnRoad(unittest.TestCase):
    def test_receiver_and_exact_counterfeit(self):
        for slip in permutations(range(1, 33), 2):
            for reverse in (False, True):
                joined, heard = release(slip, slip, reverse)
                self.assertEqual((joined, heard), release(slip, slip[::-1], not reverse))
                self.assertIsNone(dido.returned_reversed(heard, matched=False))
                silent = not reverse and max(slip) == 2 * min(slip)
                self.assertEqual(len(heard), 1 if silent else 3)
                self.assertIs(dido.returned_reversed(heard, matched=True),
                              None if silent else reverse)

    def test_before_and_after(self):
        for crossed, words in [(False, (8, 21, 32)), (True, (8, 21, 34))]:
            for start in [(3, 5), (5, 3)]:
                self.assertEqual(release(start, start, crossed)[1], words)
            for i in range(3):
                self.assertIsNone(dido.returned_reversed(words[:i], matched=True))

    def test_late_listener(self):
        u, first = release((4, 5), (4, 5), True)
        v, second = release((1, 7), (1, 7), False)
        self.assertEqual(u, v)
        self.assertEqual(first, (9, 23, 37))
        self.assertEqual(second, (8, 23, 37))
        self.assertIsNone(dido.returned_reversed(second[1:], matched=True))


if __name__ == "__main__":
    unittest.main()
