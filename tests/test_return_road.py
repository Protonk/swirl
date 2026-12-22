"""Only calls delivered to Alice, including the missing ones."""
from itertools import permutations, product
from pathlib import Path
import runpy
import unittest

from swirl import dido, nine, slips


ROOT = Path(__file__).resolve().parents[1]
ring = runpy.run_path(str(ROOT / 'notes/return-road/hoop.py'))['ring']


def release(home, away, reverse):
    sent = slips.move(away)
    delivered = sent[::-1] if reverse else sent
    joined = slips.join(home, delivered)
    return joined, (sum(away), *nine.listen(joined, 2))


class ReturnRoad(unittest.TestCase):
    def test_portable_edition(self):
        pack = runpy.run_path(str(ROOT / 'figures/return-road/pack.py'))
        html = pack['OUTPUT'].read_text(encoding='utf8')
        self.assertEqual(html, pack['standalone']())
        self.assertNotIn('<script src=', html)
        self.assertNotIn('rel="stylesheet"', html)
        for source in ('site/slips.js', 'figures/five-returns/roads.js',
                       'figures/return-road/listen.js', 'figures/return-road/hoop.js'):
            self.assertIn((ROOT / source).read_text(encoding='utf8'), html)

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


class Hoop(unittest.TestCase):
    def test_wait_and_answer(self):
        for stack, full, parity, calls in [
            ((1, 2, 2), 11, 12, (12, 13)),
            ((1, 1, 2), 21, 22, (22, 24)),
            ((1, 1, 1), None, None, (None, None)),
        ]:
            ten, eleven = (ring([stack] * n, 30) for n in (10, 11))
            self.assertEqual(next((i for i, (x, y) in enumerate(zip(ten, eleven), 1)
                                   if x != y), None), full)
            self.assertEqual(next((i for i, (x, y) in enumerate(zip(ten, eleven), 1)
                                   if x % 2 != y % 2), None), parity)
            for n, words, when in zip((10, 11), (ten, eleven), calls):
                for delayed in (False, True):
                    hear = dido.hoop_listener(delayed=delayed)
                    verdict = n if delayed == (stack[1] == 1) else 21 - n
                    for i, w in enumerate(words, 1):
                        self.assertEqual(hear(w % 2), verdict if when and i >= when else None)

    def test_false_seam(self):
        ten = ring([(1, 2, 2)] * 10, 30)
        eleven = ring([(1, 2, 2)] * 10 + [(2, 2)], 30)
        self.assertEqual(ten, eleven)
        hear = dido.hoop_listener()
        self.assertEqual([hear(w % 2) for w in eleven][-1], 10)

    def test_two_waiting_states_cannot_decide_both(self):
        # Rename the starting state 0. Each state/bit has four possible
        # responses, two waiting states or one of two final decisions.
        def play(rule, words):
            state = 0
            for word in words:
                state = rule[2 * state + word % 2]
                if state in (10, 11):
                    return state

        for stock in ((1, 2, 2), (1, 1, 2)):
            a, b = (ring([stock] * n, 30) for n in (10, 11))
            for rule in product((0, 1, 10, 11), repeat=4):
                self.assertNotEqual((play(rule, a), play(rule, b)), (10, 11))


if __name__ == "__main__":
    unittest.main()
