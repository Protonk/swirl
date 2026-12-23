"""A finished move supplies marks. Waiting supplies none."""
from itertools import product
import unittest

from notes.fourth import offer
from notes.occasion import press
from swirl import dido, slips

A, AR, B, BR = press.OPENINGS


class FirstOffer(unittest.TestCase):
    def test_only_completed_calls(self):
        self.assertIsNone(offer.Traveller((5, 5)).step())
        self.assertIsNone(offer.Traveller(A).accept((5, 5)))
        for missing in [(), (False,), (False, None)]:
            with self.assertRaises(ValueError):
                dido.first_offer(True, missing)
        self.assertEqual(dido.first_offer(True, (False, False)), (False, True))
        for o in press.OPENINGS:
            hand, words = offer.walk(o)
            self.assertEqual(words, [13, 20, 33, 53] if o in (A, AR) else [13, 21, 34, 55])
            self.assertEqual(press.marks(words[0]), press.marks(words[-1]))
            self.assertEqual(hand.slip, press.advance(o, 4))
            self.assertIsNone(hand.step())
            self.assertIsNone(hand.accept(None))
            for left in (True, False):
                spare = press.QUIET[0 if left else 1]
                self.assertEqual(offer.send(o, left)[0], press.arm(o, spare, int(left)))

    def test_dido(self):
        for a, b in product(press.OPENINGS, repeat=2):
            x, first = offer.send(a, True)
            y, second = offer.send(b, False)
            for i, j, k in product([0, 1, 19], repeat=3):
                road = slips.join(press.advance(x, i), press.advance(y, j))
                self.assertIs(press.listen(press.advance(road, k))[1], first[2] == second[2])

    def test_accepting_too_early(self):
        for o, at in [(A, 1), (AR, 1), (B, 2), (BR, 2)]:
            for spare in press.QUIET:
                def fits(s):
                    x, y = slips.join(s, spare)
                    return any(x % p == y % p == 0 for p in (2, 3))
                self.assertEqual(next(i for i in range(1, 5) if fits(press.advance(o, i))), at)
                self.assertFalse(fits(press.advance(o, 3)))

    def test_missed_opportunity(self):
        left = offer.send(A, True)[0]
        right, words = offer.send(A, False, 1)
        self.assertEqual(words, [13, 20, 33, 53, 86, 139])
        self.assertEqual(slips.join(left, right), (208, 193))
        self.assertFalse(press.listen(slips.join(left, right))[1])

    def test_late_attachment(self):
        x = press.advance(A, 5)
        self.assertEqual(x, (53, 86))
        left = offer.send(A, True)[0]
        same = slips.join(left, offer.send(x, False)[0])
        different = slips.join(left, offer.send(BR, False)[0])
        self.assertEqual((same, different), ((433, 696), (103, 162)))
        for p, q in [(x, BR), (same, different)]:
            for _ in range(240):
                self.assertEqual(sum(p) % 6, sum(q) % 6)
                self.assertEqual(press.marks(sum(p)), press.marks(sum(q)))
                p, q = slips.move(p), slips.move(q)
