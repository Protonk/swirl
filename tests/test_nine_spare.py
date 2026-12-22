"""The witness and two ways to fool a listener about an actual call."""
import unittest

from swirl.dido import heard_nine
from swirl.nine import listen, spend_spare


class OneSpare(unittest.TestCase):
    def test_both_orders_of_every_seven(self):
        by_first = {}
        accepted = set()
        for x in range(1, 7):
            for join_first in (False, True):
                after = spend_spare((x, 7-x), join_first)
                a, b = tuple(listen(after, 2))
                self.assertEqual((a, b-a), (max(x, 7-x)+9+join_first, 8+join_first))
                self.assertIs(heard_nine(a, b), join_first)
                by_first.setdefault(a, set()).add(join_first)
                accepted.add((a, b))
        self.assertEqual({k for k, v in by_first.items() if len(v) == 2}, {14, 15})
        for a in range(18):
            for b in range(28):
                if (a, b) not in accepted:
                    with self.assertRaises(ValueError):
                        heard_nine(a, b)

    def test_one_word_is_too_few(self):
        yes = spend_spare((4, 3), True)
        no = spend_spare((5, 2), False)
        self.assertEqual(tuple(listen(yes, 2)), (14, 23))
        self.assertEqual(tuple(listen(no, 2)), (14, 22))
        self.assertEqual(spend_spare((4, 3), False), (5, 8))

    def test_lost_promise(self):
        yes = spend_spare((5, 2), True)
        no = spend_spare((5, 3), False)
        self.assertEqual(yes, no)
        self.assertEqual(yes, (6, 9))
        self.assertEqual(tuple(listen(yes, 2)), (15, 24))

    def test_failed_move_issues_no_word(self):
        self.assertEqual(list(listen((1, 1), 2)), [])
        self.assertEqual(list(listen((5, 8), 0)), [])
        for bad in [(1, 1), (0, 7), (3.0, 4), (True, 6)]:
            for order in (True, False):
                with self.assertRaises(ValueError):
                    spend_spare(bad, order)
