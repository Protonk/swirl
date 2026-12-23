"""A finished move supplies marks. Waiting supplies none."""
from itertools import product
from pathlib import Path
import runpy
import unittest

from notes.fourth import offer, roam, bound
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


class RenewedOffers(unittest.TestCase):
    def test_portable_copy(self):
        root = Path(__file__).resolve().parents[1]
        pack = runpy.run_path(str(root / 'figures/fourth/pack.py'))
        page = pack['OUTPUT'].read_text(encoding='utf8')
        self.assertEqual(page, pack['standalone']())
        for name in ('site/slips.js', 'notes/fourth/receipts.json', 'figures/occasion/ear.js'):
            self.assertIn((root / name).read_text(encoding='utf8'), page)
        self.assertNotIn('<script src=', page)
        self.assertNotIn('rel="stylesheet"', page)
        self.assertNotIn((root / 'notes/occasion/press.json').read_text(encoding='utf8'), page)

    def test_all_approaches(self):
        self.assertEqual(roam.survey(), 6912)
        for opening in press.OPENINGS:
            stream = roam.opportunities(opening)
            cycle = 12 if opening in (A, AR) else 24
            for i in range(10):
                n, hand = next(stream)
                self.assertEqual(n, 4 + cycle*i)
                self.assertEqual(hand.slip, press.advance(opening, n))
                self.assertIsNone(hand.accept(None))
                self.assertIsNone(hand.step()[0].accept(press.QUIET[0]))
                for spare in press.QUIET:
                    x, y = hand.accept(spare)
                    self.assertEqual(x % 2 == y % 2 == 0, opening in (A, AR))
                    self.assertEqual(x % 3 == y % 3 == 0, opening in (B, BR))

    def test_turning_the_token(self):
        hand = roam.Traveller(B)
        cards = []
        for i in range(1, 29):
            hand, card = hand.step()
            cards.append(card)
            if i in (4, 16, 28):
                self.assertEqual(cards[-3:], [(False, True), (True, False), (False, False)])
                self.assertEqual(hand.offered, i != 16)
                self.assertEqual(hand.memory == 'turned', i == 16)
        self.assertEqual(cards[:12], cards[12:24])
        bad = slips.join(press.advance(B, 16), press.QUIET[1])
        self.assertEqual(bad, (17722, 10957))
        # One orientation accidentally gives the right answer.
        for left, expected in [(B, True), (BR, False)]:
            road = slips.join(roam.send(left, True, 0)[1], bad)
            self.assertEqual(sum(road), 28838)
            self.assertIs(press.listen(road)[1], expected)

    def test_memory_bound(self):
        self.assertEqual(bound.bound(1), (1, 0, 0))
        self.assertEqual(bound.bound(2), (256, 0, 0))
        self.assertEqual(bound.four_states(), (True, True))

    def test_invalid_card(self):
        with self.assertRaises(ValueError):
            dido.renewed_offer('fresh', (), roam.RULES)
