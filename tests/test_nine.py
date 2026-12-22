import unittest

from swirl.nine import FIRST_PAIRS, STOCK, construct, deal, paid_trios


class NineTests(unittest.TestCase):
    def test_all_first_pairs(self):
        self.assertEqual(FIRST_PAIRS, ((0, 1), (0, 2), (1, 2)))
        for first in FIRST_PAIRS:
            d = deal(first, False)
            self.assertEqual(d.final, (13, 8))
            self.assertEqual(d.word, 21)
            self.assertEqual(d.successor, (13, 21))
            self.assertIsNone(d.interim_word)
            self.assertEqual(d.intermediate, d.after_first)
        for first in FIRST_PAIRS[:2]:
            d = deal(first, True)
            self.assertEqual((d.intermediate, d.after_first, d.interim_word),
                             ((9, 5), (9, 14), 14))
            self.assertEqual((d.final, d.word, d.successor), ((13, 17), 30, (30, 17)))
        d = deal((1, 2), True)
        self.assertEqual((d.intermediate, d.after_first, d.interim_word),
                         ((8, 6), (8, 14), 14))
        self.assertEqual((d.final, d.word, d.successor), ((13, 16), 29, (29, 16)))
        self.assertEqual(STOCK, ((5, 2), (4, 3), (4, 3)))

    def test_exact_product_has_no_same_stock_witness(self):
        possible = {deal(first, step).word
                    for first in FIRST_PAIRS for step in (False, True)
                    if construct(first, step)[2] == (13, 8)}
        self.assertEqual(possible, {21})

    def test_paid_trios(self):
        self.assertEqual(paid_trios((0, 1), (0, 1)), ((13, 8), 30, (30, 17)))
        self.assertEqual(paid_trios((1, 2), (1, 2)), ((13, 8), 29, (29, 16)))
        self.assertEqual(paid_trios((0, 1), (0, 1)), paid_trios((1, 2), (0, 1)))


if __name__ == "__main__":
    unittest.main()
