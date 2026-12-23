"""A free move needs one slip. Taking a seat needs a matching table too."""
from itertools import permutations, product
from pathlib import Path
import runpy
import unittest

from notes.appointment import three, witness as w
from notes.occasion.press import advance, marks
from swirl import dido, glider, slips


class ThreeHands(unittest.TestCase):
    def test_every_order_until_one_slip_or_no_action(self):
        self.assertEqual(three.census(), {(55, ((85, 110),)): 720})
        self.assertEqual(three.census(guard=False), {
            (55, ((85, 110),)): 720, (None, ((85, 110),)): 840,
            (None, ((377, 250),)): 2200,
        })
        turned = (three.OPENING[0][::-1],) + three.OPENING[1:]
        self.assertEqual(three.census(turned), {(None, ((30, 55), (34, 21), (34, 21))): 560})

    def test_holds_and_admission(self):
        for s, calls, expected in [
            ((8, 5), [13, 21, 34], (21, 34)),
            ((5, 8), [13, 21, 34], (34, 21)),
            ((5, 25), [30, 55], (30, 55)),
        ]:
            for word in calls:
                self.assertFalse(three.held(s))
                self.assertEqual(sum(s), word)
                s = slips.move(s)
            self.assertEqual(s, expected)
            self.assertTrue(three.held(s))
        self.assertTrue(three.fits((55, 55), (30, 55)))
        self.assertFalse(three.fits((55, 55), (27, 55)))
        self.assertTrue(three.held((51, 89)))


class Appointment(unittest.TestCase):
    def test_two_uses(self):
        start = w.opening((1, 6))
        walked = w.walk_to((1, 6), 13)[0]
        hand = w.play(start, walked)
        self.assertIsNone(w.act(hand, ('sit', (7, 13))))
        self.assertIsNone(w.act(hand, ('walk', (1, 6))))
        ready = w.play(hand, w.prepare(13)[0])
        for order in permutations(ready.queue):
            f = ready._replace(queue=order)
            self.assertEqual(w.act(f, ('sit', (7, 13))).seated, (7, 13))
            self.assertIn((20, 13), w.act(f, ('walk', (7, 13))).queue)
        self.assertIsNone(w.act(glider.Field(13, None, ((13, 1),)), ('sit', (13, 1))))
        self.assertIsNone(w.act(glider.Field(13, None, ((3, 3),)), ('walk', (3, 3))))
        two = glider.Field(13, None, ((7, 13), (7, 13)))
        self.assertEqual(w.act(two, ('sit', (7, 13))).queue, ((7, 13),))

    def test_before_table_and_after_partner(self):
        v = (1, 6)
        make = w.prepare(13)[0]
        walk, guest = w.walk_to(v, 13)
        partner = w.walk_to((3, 5), 13)[0] + [('sit', (8, 13))]
        first = w.play(w.opening(v), walk + make + [('sit', guest)] + partner)
        last = w.play(w.opening(v), make + partner + walk + [('sit', guest)])
        self.assertEqual(first, last)
        self.assertEqual(first, glider.Field(None, None, ((5, 3), (28, 39))))
        self.assertEqual(w.play(w.opening(v), walk + [('walk', guest)] + make + partner),
                         glider.Field(13, (8, 13), ((20, 13), (5, 3))))
        # The same intact 8,13,21 is possible with or without the visit.
        solo = w.walk_to((5, 3), 21)[0]
        self.assertEqual([sum(s) for _, s in solo], [8, 13, 21])
        self.assertIn((13, 21), w.play(first, solo).queue)
        self.assertIn((13, 21), w.play(w.opening(v), walk + make + solo).queue)

    def test_compulsory_control(self):
        # The previous Glider folds calling and seating into one action.
        f = glider.Field(13, None, ((7, 6),))
        self.assertEqual(glider.call(f), (13, glider.Field(13, (7, 13), ())))
        separate = w.act(f, ('walk', (7, 6)))
        self.assertEqual(w.act(separate, ('sit', (7, 13))), glider.call(f)[1])
        self.assertEqual(w.act(separate, ('walk', (7, 13))).queue, ((20, 13),))

    def test_old_products_have_ordinary_twins(self):
        for side, e, twin in [(0, 89, (21, 34)), (1, 2584, (610, 987))]:
            self.assertIn(twin, w.prepare(e)[1])
            start = w.opening((1, 6))
            held = w.play(start, w.visit(13, (1, 6), side)).queue[-1]
            controls = w.play(start, w.walk_to((1, 6), 20)[0] + w.prepare(e)[0])
            self.assertIn(twin, controls.queue)
            for _ in range(48):
                self.assertEqual(marks(sum(held)), marks(sum(twin)))
                held, twin = slips.move(held), slips.move(twin)

    def test_both_visitors_either_order(self):
        for e, v in [(13, (12, 1)), (55, (1, 27))]:
            for side, first in product((0, 1), (True, False)):
                out = w.play(w.opening(v), w.visit(e, v, side, first))
                self.assertIsNone(out.table)
                self.assertIsNone(out.seated)
                self.assertEqual(len(out.queue), 2)
                for i, s in enumerate(out.queue):
                    for delay in [0, 1, 7, 23, 1000]:
                        late = advance(s, delay)
                        cards = marks(sum(late)), marks(sum(slips.move(late)))
                        self.assertIs(dido.quiet_agreement(cards), i == 1)
                        if e == 55:
                            moved, held, report = w.listen(late)
                            self.assertFalse(report)
                            self.assertIs(w.listen(moved, held)[2], i == 1)

    def test_all_orders(self):
        for v, e, expected, count in [
            ((1, 6), 13, [(28, 39), (33, 34)], 18_944_813_889_017_598_981),
            ((12, 1), 13, [(33, 39), (38, 34)], 18_944_759_145_315_458_181),
            ((1, 27), 55, [(117, 165), (138, 144)], 18_944_749_807_643_243_781),
        ]:
            paths, products, tables = w.survey(v, 40)
            self.assertEqual(paths, count)
            self.assertEqual(products, {(e, s) for s in expected})
            self.assertEqual(tables, {5, 8, 13, 21, 34, 55, 89})

    def test_one_hand(self):
        with self.assertRaises(ValueError):
            dido.appointment(True, None)
        self.assertIsNone(w.listen((3, 3), True))
        # Two distinct arms can each call three before any table is used.
        a, b = (1, 2), (2, 1)
        self.assertFalse(w.listen(a)[2] or w.listen(b)[2])
        self.assertTrue(w.listen(b, w.listen(a)[1])[2])  # forged by sharing
        self.assertEqual(dido.appointment(True, False), (False, False))
        for name, slip, sound in [('kept', (138, 144), True),
                                  ('passed', (83, 55), False),
                                  ('other', (89, 55), False)]:
            field, actual = w.parcel(name)
            self.assertIn(slip, field.queue)
            self.assertEqual(actual, slip)
            moved, held, report = w.listen(slip)
            self.assertTrue(held)
            self.assertFalse(report)
            for _ in range(96):
                moved, held, report = w.listen(moved, held)
                self.assertIs(report, sound)

    def test_printed_game(self):
        root = Path(__file__).resolve().parents[1]
        pack = runpy.run_path(str(root / 'figures/appointment/pack.py'))
        page = pack['OUTPUT'].read_text(encoding='utf8')
        self.assertEqual(page, pack['standalone']())
        self.assertNotIn('<script src=', page)
        self.assertNotIn('rel="stylesheet"', page)
        self.assertIn((root / 'site/slips.js').read_text(encoding='utf8'), page)
