"""Try to give the clock a job, including jobs done by the fittings."""
from itertools import permutations, product
from pathlib import Path
import runpy
import unittest

from notes.occasion import challenge, press
from swirl import dido, slips


A, AR, B, BR = press.OPENINGS
LEFT, RIGHT = press.QUIET


def actual(slip):
    return sum(press.advance(slip, 2))


class ArrivalTests(unittest.TestCase):
    def test_portable_edition(self):
        root = Path(__file__).resolve().parents[1]
        pack = runpy.run_path(str(root / 'figures/occasion/pack.py'))
        html = pack['OUTPUT'].read_text(encoding='utf8')
        self.assertEqual(html, pack['standalone']())
        self.assertNotIn('<script src=', html)
        self.assertNotIn('rel="stylesheet"', html)
        for name in ('site/slips.js', 'notes/occasion/press.json', 'figures/occasion/press.js'):
            self.assertIn((root / name).read_text(encoding='utf8'), html)

    def test_whose_guest(self):
        self.assertEqual([challenge.case(s)['cue'] for s in 'AB'], [917, 911])
        orders = permutations(('A', 'A-reversed', 'B'))
        for order in orders:
            r = challenge.three_guest_case(order)
            self.assertEqual([n for n, _ in r['arrivals']], [179] * 3)
            last = order[-1]
            self.assertEqual(r['cue'], {'A': 911, 'A-reversed': 917, 'B': 908}[last])
            self.assertEqual(set(r['continuations']), {last})
            self.assertEqual(r['continuations'][last][0],
                             {'A': 278, 'A-reversed': 272, 'B': 281}[last])

    def test_no_output_for_one_operand(self):
        for wire in ('aJoin', 'bOut', 'road'):
            for port in press.PORTS[wire]:
                stock = {port: A}
                self.assertFalse(press.enabled(stock, wire))
                with self.assertRaises(ValueError):
                    press.fire(stock, wire)
                self.assertEqual(stock, {port: A})
        self.assertIsNone(dido.quiet_agreement([]))
        self.assertIsNone(dido.quiet_agreement([(True, True)]))
        self.assertEqual(press.listen(LEFT), ((), None))
        self.assertIsNone(slips.move(RIGHT))

    def test_old_parity_instrument(self):
        for a, b in product(press.OPENINGS, repeat=2):
            slip, x, y, size, count = press.survey(a, b, press.HELD, press.OLD_PORTS)
            self.assertEqual((x, y, size, count), (actual(a), actual(b), 226, 1750320))
            for _ in range(32):
                step = slips.move(slip)
                bits = [sum(slip) % 2, sum(step) % 2]
                self.assertEqual(dido.late_agreement(bits), x == y)
                slip = step
        self.assertIsNone(dido.late_agreement([0]))
        self.assertFalse(dido.late_agreement([1]))
        # (1,5) could have moved. What held it?
        spares = (slips.move(press.HELD[0]), press.HELD[1])
        changed = press.survey(A, A, spares, press.OLD_PORTS)[0]
        self.assertEqual(changed, (302, 189))
        self.assertFalse(dido.late_agreement([sum(changed) % 2]))
        for spare, a, b, rest in [((1, 1), A, AR, 230), ((1, 3), AR, B, 239)]:
            road = press.survey(a, b, (spare, spare), press.OLD_PORTS)[0]
            self.assertEqual(road, (rest, rest))
            self.assertIsNone(slips.move(road))

    def test_first_marks_with_both_answers(self):
        # No card, an unmarked card, and a marked card require distinct responses.
        self.assertIsNone(dido.quiet_agreement([]))
        self.assertIs(dido.quiet_agreement([(False, False)]), False)
        for missing in [(), (False,), (False, None)]:
            with self.assertRaises(ValueError):
                dido.quiet_agreement([missing])
        examples = [
            (A, A, 0, 0, 262), (A, B, 0, 1, 406),
            (B, BR, 0, 1, 435), (B, A, 0, 0, 267),
            (B, B, 0, 0, 270), (B, A, 1, 0, 366),
            (A, B, 0, 0, 265),
        ]
        possible = {}
        for a, b, i, k, first in examples:
            x = press.arm(a, LEFT, 1 + i)
            y = press.arm(b, RIGHT, 0)
            road = press.advance(slips.join(x, y), k)
            self.assertEqual(sum(road), first)
            readings, result = press.listen(road)
            self.assertEqual(result, actual(a) == actual(b))
            self.assertEqual(len(readings), 1 if first == 265 else 2)
            possible.setdefault(readings[0], set()).add(result)
        for card in ((True, False), (False, True), (True, True)):
            self.assertEqual(possible[card], {True, False})
            self.assertIsNone(dido.quiet_agreement([card]))

    def test_whole_floor_without_detours(self):
        for a, b in product(press.OPENINGS, repeat=2):
            road, x, y, size, count = press.survey(a, b)
            self.assertEqual((x, y), (actual(a), actual(b)))
            self.assertEqual(road, slips.join(press.arm(a, LEFT, 1), press.arm(b, RIGHT, 0)))
            self.assertEqual((size, count), (183, 231660))
            self.assertEqual(press.listen(road)[1], x == y)

    def test_independent_extra_moves(self):
        for a, b in product(press.OPENINGS, repeat=2):
            for i, j in product([0, 1, 2, 7, 31, 512], repeat=2):
                x = press.advance(press.arm(a, LEFT, 1), i)
                y = press.advance(press.arm(b, RIGHT, 0), j)
                road = slips.join(x, y)
                for k in (0, 1, 2, 3, 17, 513):
                    heard, result = press.listen(press.advance(road, k))
                    self.assertEqual(len(heard), 2 if any(heard[0]) else 1)
                    self.assertEqual(result, actual(a) == actual(b))

    def test_move_the_fitting_or_interrupt_the_reader(self):
        shifted = press.arm(A, LEFT, 1, before=5)
        bad = slips.join(shifted, press.arm(A, RIGHT, 1))
        self.assertEqual(bad, (213, 199))
        self.assertFalse(press.listen(bad)[1])
        mixed = slips.join(press.arm(A, LEFT, 1), press.arm(B, RIGHT, 1))
        calls = [sum(press.advance(mixed, i)) for i in range(5)]
        self.assertEqual(calls, [331, 538, 869, 1407, 2276])
        self.assertFalse(press.listen(slips.move(mixed))[1])
        self.assertTrue(dido.quiet_agreement([press.marks(calls[i]) for i in (1, 4)]))
        # Remove the one required move from both arms. Equal gaps can cancel.
        left = slips.join(press.advance(A, 4), LEFT)
        right = slips.join(press.advance(AR, 4), RIGHT)
        self.assertEqual(slips.join(left, right), (102, 102))


if __name__ == '__main__':
    unittest.main()
