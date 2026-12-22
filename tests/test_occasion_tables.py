import unittest
from itertools import product

from notes.occasion.tables import OPENINGS, HELPERS, investigate


class UnpaidTables(unittest.TestCase):
    def test_all_deals_and_enabled_orders(self):
        totals = {}
        for left, right in product(OPENINGS, repeat=2):
            with self.subTest(left=left, right=right):
                result = investigate(left, right)
                self.assertEqual(result['runs'], result['answered'])
                self.assertEqual(result['deliveries'], 4)
                for name, count in result.items():
                    totals[name] = totals.get(name, 0) + count
        self.assertEqual(totals, dict(cuts=5248, edges=17984, deliveries=64,
                                     heard=64, terminal=16, runs=10063872,
                                     answered=10063872))

    def test_withholding_required_or_unused_help(self):
        required = investigate(OPENINGS[0], OPENINGS[2], ((0, HELPERS[0]),))
        unused = investigate(OPENINGS[0], OPENINGS[2], ((0, HELPERS[1]),))
        self.assertEqual(required['runs'], 20160)
        self.assertEqual(required['deliveries'], 0)
        self.assertEqual(required['answered'], 0)
        self.assertEqual(unused['runs'], 48384)
        self.assertEqual(unused['answered'], unused['runs'])
        self.assertEqual(unused['deliveries'], 2)


if __name__ == '__main__':
    unittest.main()
