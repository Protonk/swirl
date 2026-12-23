import unittest

from notes.complement import play


class Complement(unittest.TestCase):
    def test_releases(self):
        expected = [
            (4608, (2803, 4608), (5, 3), "ordinary", 7411),
            (4616, (2808, 4616), None, "visitor", 7431),
            (4526, (4526, 2718), None, "visitor", 7251),
            (4518, (4518, 2713), (3, 5), "ordinary", 7231),
        ]
        for i, start in enumerate(play.starts()):
            self.assertEqual(start.marks, (0, 0))
            for first in range(2):
                with self.subTest(i=i, first=first):
                    word, slip, leftover, method, fourth = expected[2*i + first]
                    result = play.visit(start.stopped, first)
                    self.assertEqual(result.words, (word,))
                    self.assertEqual(result.successor, slip)
                    self.assertEqual(result.leftover, leftover)
                    self.assertCountEqual(result.spent + (() if leftover is None
                                          else (leftover,)), play.OFFERS)
                    self.assertEqual(play.opportunities(slip, first),
                                     (i == first, i != first))
                    self.assertEqual(play.fourth(slip, first)[:2], (method, fourth))
                    self.assertEqual(start.marks + (word % 2, fourth % 2),
                                     (0, 0, 0, 1))

    def test_packets(self):
        for i, start in enumerate(play.starts()):
            for first in range(2):
                visits = play.repeated(start.stopped, first, 8)
                self.assertEqual([len(v.words) for v in visits],
                                 [2]*8 if i == first else [1, 3]*4)
                self.assertEqual([len(v.spent) for v in visits],
                                 [1]*8 if i == first else [2, 1]*4)
                self.assertTrue(all(play.held(v.successor) for v in visits))

    def test_standing_visitor(self):
        expected = [
            ((7411, 12026, 19440, 31466), (19440, 31466)),
            ((7431, 12050), (7431, 12050)),
            ((7251, 11780), (11780, 7251)),
            ((7231, 11756, 18990, 30746), (30746, 18990)),
        ]
        for i, start in enumerate(play.starts()):
            for first in range(2):
                result = play.visit(start.stopped, first)
                visitor = ((3, 4), (4, 3))[first]
                words, final = play.standing(result.successor, visitor)
                self.assertEqual((words, final), expected[2*i + first])
                self.assertEqual(tuple(w % 2 for w in words[:2]), (1, 0))
                self.assertTrue(play.held(final))
                # The other orientation of the smallest visitor cannot release
                # the intended hold, and the next mass does not match the bits.
                reversed_words, _ = play.standing(result.successor, visitor[::-1])
                self.assertEqual(len(reversed_words), int(i == first))
                next_words, _ = play.standing(result.successor, play.OFFERS[first])
                self.assertEqual(len(next_words), 3)
                self.assertEqual(next_words[0] % 2, int(i == first))

    def test_more_reach_changes_the_claim(self):
        direct, other = play.starts()
        f = play.visit(direct.stopped, 0)
        self.assertIsNotNone(play.ordinary(f.successor))
        # The visitor can make an odd word elsewhere while Alice can move.
        self.assertEqual(play.ordinary(play.meet(f.leftover, (3, 4))), (8, 15))
        # The same visitor can join one hold earlier, spoiling the promised zero.
        first = play.meet(other.stopped, (3, 5))
        mid = play.meet(first, (3, 4))
        self.assertTrue(play.held(mid))
        self.assertEqual(play.ordinary(play.meet(mid, (5, 3))), (4533, 2722))

    def test_delayed_visitor(self):
        for i, start in enumerate(play.starts()):
            for first in range(2):
                result = play.visit(start.stopped, first)
                expected = (12026, 11756)[i] if i == first else None
                delayed = play.delayed(result.successor, first)
                self.assertEqual(None if delayed is None else delayed[0], expected)
                if delayed is not None:
                    self.assertIsNotNone(delayed[1])


if __name__ == "__main__":
    unittest.main()
