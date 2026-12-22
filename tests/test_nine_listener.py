import unittest
from itertools import product

from notes.nine.listener import (counterfeit_histories, moved_rivals, play,
                                 receive, stock_histories)
from swirl.dido import read_nine, read_nine_probe
from swirl.slips import join, move


class NineListener(unittest.TestCase):
    def test_whole_stock_last_word(self):
        histories = list(stock_histories())
        self.assertEqual(len(histories), 6)
        self.assertEqual(sorted(h.reply for h in histories), [21, 21, 21, 29, 30, 30])
        for history in histories:
            kept = max(history.first) if history.first_word is not None else None
            # Give the reader only the final word and the announced deal.
            self.assertEqual(read_nine(history.reply), kept)
        self.assertEqual({max(h.first) for h in histories if h.reply == 21}, {8, 9})
        for invalid in (None, 0, 22, 28, 34):
            with self.assertRaises(ValueError):
                read_nine(invalid)

    def test_same_two_words_and_final_slip(self):
        genuine = play((5, 2), (4, 3), (4, 3))
        counterfeit = play((4, 3), (4, 3), (5, 3))
        self.assertEqual((genuine.first_word, genuine.reply), (14, 30))
        self.assertEqual((counterfeit.first_word, counterfeit.reply), (14, 30))
        self.assertEqual(genuine.final, counterfeit.final)
        self.assertEqual(genuine.final, (13, 17))
        self.assertEqual(genuine.successor, counterfeit.successor)
        self.assertEqual(max(genuine.first), 9)
        self.assertEqual(max(counterfeit.first), 8)
        self.assertEqual(read_nine(counterfeit.reply), 9)  # wrong stock promise
        self.assertEqual(read_nine(counterfeit.reply, 14, 8), 8)
        opponents = [h for h in counterfeit_histories()
                     if (h.first_word, h.reply, h.final) == (14, 30, genuine.final)]
        self.assertEqual({max(h.first) for h in opponents}, set(range(8, 13)))

        # An identical state cannot recover a hidden past through a common
        # continuation. Check all scripts through four acts from this small stock.
        def continuation(slip, script):
            words = []
            for act in script:
                if act is None:
                    after = move(slip)
                    if after is None:
                        return tuple(words), slip, False
                    words.append(sum(slip))
                    slip = after
                else:
                    slip = join(slip, act)
            return tuple(words), slip, True

        for length in range(5):
            for script in product((None, (1, 1), (1, 2), (3, 1)), repeat=length):
                self.assertEqual(continuation(genuine.successor, script),
                                 continuation(counterfeit.successor, script))

    def test_same_stock_without_the_timing_promise(self):
        genuine = play((5, 2), (4, 3), (4, 3))
        # The first two slips make their own moves before any meeting.
        # The last word and final slip agree, but there was no joint move.
        moved_a, moved_b = move((5, 2)), move((4, 3))
        first = join(moved_b, (4, 3))
        final = join(first, moved_a)
        self.assertEqual(first, (8, 10))
        self.assertEqual(final, genuine.final)
        self.assertNotIn(9, (*moved_a, *moved_b, *first, *final, *move(final)))
        self.assertEqual(move(final), genuine.successor)
        self.assertEqual(sum(final), genuine.reply)
        # Even an unbounded number of moves of the first join alone
        # cannot give 30 after two or more extra moves in this stock.
        for a, b, partner in (((5, 2), (4, 3), (4, 3)),
                              ((4, 3), (4, 3), (5, 2))):
            twice = move(move(join(a, b)))
            final = join(twice, partner)
            self.assertGreaterEqual(sum(final), 43)

    def test_public_total_boundary(self):
        with self.assertRaises(ValueError):
            read_nine(6, 4, 2)
        # Every first joined coordinate 2..8, every last partner coordinate
        # 1..5, zero or one earlier move. Balanced first joins cannot move.
        heard = stopped = 0
        for a, b, p, q in product(range(2, 9), range(2, 9), range(1, 6), range(1, 6)):
            for stepped in (False, True):
                if stepped and a == b:
                    continue
                history = play((1, 1), (a-1, b-1), (p, q), stepped=stepped)
                if history.reply is None:
                    stopped += 1
                    continue  # silence is not a delivered word
                heard += 1
                self.assertEqual(read_nine(history.reply, a+b, p+q),
                                 max(a, b) if stepped else None)
        self.assertGreater(heard, 0)
        self.assertGreater(stopped, 0)

    def test_fresh_known_partner(self):
        for helper, words in (((4, 3), (30, 29)), ((1, 1), (25, 24))):
            a = play((5, 2), (4, 3), helper)
            b = play((4, 3), (4, 3), helper)
            self.assertEqual((a.reply, b.reply), words)
            self.assertEqual(read_nine(a.reply, 14, sum(helper)), 9)
            self.assertEqual(read_nine(b.reply, 14, sum(helper)), 8)

    def test_minimal_narrow_orientation_probe(self):
        rivals = list(moved_rivals())
        successful = []
        for total in range(2, 5):
            for left in range(1, total):
                helper = (left, total-left)
                reports = {label: receive(slip, helper)[0] for label, slip in rivals}
                self.assertTrue(all(len(words) == 2 for words in reports.values()))
                for kept in (8, 9):
                    self.assertEqual(reports[kept, "left"][0], reports[kept, "right"][0])
                last_words = {words[-1] for words in reports.values()}
                if len(last_words) == 4:
                    successful.append(helper)
                    for label, words in reports.items():
                        self.assertEqual(read_nine_probe(words[-1], helper), label)
        self.assertEqual(successful, [(1, 3), (3, 1)])
        self.assertIsNone(read_nine_probe(41, (2, 1)))
        # When nine is already known, a smaller real asymmetric helper
        # separates just its two orientations in two paid moves.
        for label, slip in rivals:
            if label[0] == 9:
                words, _ = receive(slip, (2, 1))
                self.assertEqual(read_nine_probe(words[-1], (2, 1), rivals=(9,)), label)
        with self.assertRaises(ValueError):
            read_nine_probe(30, (1, 6))  # a promised mirror can rest

    def test_equal_input_total_wider_rival(self):
        narrow = move(join((2, 5), (3, 4)))  # kept 9 on the right
        wider = move(join((5, 2), (6, 1)))   # kept 11 on the left
        self.assertEqual(sum(join((2, 5), (3, 4))), 14)
        self.assertEqual(sum(join((5, 2), (6, 1))), 14)
        self.assertEqual(receive(narrow, (3, 1))[0], (27, 44))
        self.assertEqual(receive(wider, (3, 1))[0], (29, 44))
        self.assertEqual(read_nine_probe(44), (9, "right"))
        self.assertIsNone(read_nine_probe(44, rivals=(8, 9, 11)))
        # The narrow moved-pair probe must not be applied to an unstepped
        # mirrored rival: (6,8) plus (3,1) rests.
        self.assertEqual(receive((6, 8), (3, 1))[0], ())


if __name__ == "__main__":
    unittest.main()
