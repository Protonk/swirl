from collections import defaultdict
from importlib import import_module
from itertools import product
import unittest

from swirl import dido
from notes.appointment.three import actions, held

live = import_module("notes.two-hands.live")


class TwoHandsLive(unittest.TestCase):
    def test_only_a_contact_advances_memory(self):
        for memory, mark in (((0, 0, None), None), ((1, 0, None), True),
                             ((2, 0, True), False), ((4, 2, False), False)):
            with self.assertRaises(ValueError):
                dido.four_marks(memory, mark)

    def test_fresh_ordered_contacts(self):
        prefixes = defaultdict(set)
        reports = {}
        for origins in product((0, 1), repeat=2):
            result = live.survey(origins)
            self.assertFalse(result['faulty'])
            self.assertEqual(result['runs'], 70)
            for trace in result['completed']:
                memory = (0, 0, None)
                for n, bit in enumerate(trace, 1):
                    memory, candidates = dido.four_marks(memory, bool(bit))
                    prefix = trace[:n]
                    prefixes[prefix].add(origins)
                    reports[prefix] = candidates
        for prefix, possible in prefixes.items():
            self.assertEqual(set(reports[prefix]), possible, prefix)
        self.assertEqual(live.survey((0, 0))['early'], {(0, 0, 0)})

    def test_contact_consumes_receipt_and_releases_hand(self):
        hand = live.prepare(0, live.TAGS[0])
        pending = live.produce(hand)
        self.assertIsNone(pending.slip)
        self.assertEqual(pending.pending[0].successor, (124, 206))
        self.assertIsNone(live.produce(pending))
        mark, released = live.contact(pending)
        self.assertFalse(mark)
        self.assertEqual(released.slip, pending.pending[0].successor)
        self.assertIsNone(live.contact(released))
        hand = live.produce(released)
        self.assertEqual(hand.pending[0].successor, (330, 206))
        self.assertIsNone(live.further_work(hand))
        _, finished = live.contact(hand)
        continued = live.further_work(finished)
        self.assertEqual(continued.slip, (330, 536))
        self.assertTrue(held(continued.slip))
        self.assertIsNone(live.further_work(continued))

    def test_withdraw_order_or_freshness(self):
        result = live.survey((1, 0), interlocked=False)
        self.assertIn((0, 0, 0), result['faulty'])
        self.assertIn((0, 0, 0, 1), result['completed'])
        state = (0, 0, None)
        for _ in range(3):
            state, candidates = dido.four_marks(state, False, ordered=False)
        self.assertEqual(candidates, ((False, False), (True, False)))
        self.assertEqual(live.replay_counter(), ((False, True),))

    def test_repeated_tag_installation(self):
        # Prediction before checking: 000 still establishes EE because
        # either tag gives J an initial one. The final held join depends
        # on the two supplies, which are absent from the marks.
        possible = set()
        joins = set()
        for tags in product(live.TAGS, repeat=2):
            for origins in product((0, 1), repeat=2):
                start = tuple(live.prepare(origin, tag)
                              for origin, tag in zip(origins, tags))
                stack = [(start, ())]
                seen = set()
                while stack:
                    hands, receipt = stack.pop()
                    if (hands, receipt) in seen:
                        continue
                    seen.add((hands, receipt))
                    if receipt == (0, 0, 0):
                        possible.add(origins)
                    if receipt == (0, 0, 0, 0):
                        self.assertEqual(origins, (0, 0))
                        ready = []
                        for hand in hands:
                            self.assertEqual(hand.remaining, 0)
                            self.assertFalse(hand.pending)
                            hand = live.further_work(hand)
                            self.assertIsNotNone(hand)
                            self.assertTrue(held(hand.slip))
                            self.assertIsNone(live.further_work(hand))
                            ready.append(hand.slip)
                        joined = live.slips.join(*ready)
                        joins.add((joined, held(joined)))
                    stack.extend((after, receipt if mark is None else
                                  receipt + (int(mark),))
                                 for after, mark in live.actions(hands))
        self.assertEqual(possible, {(0, 0)})
        self.assertEqual(joins, {((660, 1072), True),
                                 ((796, 480), True),
                                 ((728, 776), False)})

    def test_third_zero_does_not_date_the_fourth_move(self):
        # Replay L1,R1,L2 with R2 either unmade or already awaiting
        # contact. The reader gets the same third zero in both cuts.
        cuts = []
        for make_right_second in (False, True):
            left, right = (live.prepare(0, tag) for tag in live.TAGS)
            a, left = live.contact(live.produce(left))
            b, right = live.contact(live.produce(right))
            if make_right_second:
                right = live.produce(right)
            c, left = live.contact(live.produce(left))
            self.assertEqual((a, b, c), (False, False, False))
            cuts.append((left, right))
        self.assertEqual(cuts[0][0], cuts[1][0])
        self.assertIsNotNone(live.produce(cuts[0][1]))
        self.assertEqual(cuts[1][1].pending[0].successor, (158, 240))
        self.assertIsNone(live.produce(cuts[1][1]))
        left, right = cuts[1]
        left = live.further_work(left)
        self.assertIsNone(live.further_work(left))
        self.assertIsNone(live.further_work(right))
        mark, right = live.contact(right)
        self.assertFalse(mark)
        self.assertEqual(live.further_work(right).slip, (398, 240))

    def test_free_first_join_and_late_commission(self):
        # The dealer's prescribed prejoin is essential for tag (60,6).
        # Use actual held joins and actual receipt contacts, keeping
        # all spare material in the same local stock.
        def join(stock, a, b):
            result = live.slips.join(a, b)
            after = list(stock)
            after.remove(a)
            after.remove(b)
            after.append(result)
            self.assertTrue(any(sorted(s) == sorted(after)
                                for s, _ in actions(stock, False)))
            return tuple(after), result

        def call(stock, active, remaining):
            pending = live.produce(live.Hand(active, remaining))
            mark, returned = live.contact(pending)
            self.assertEqual(returned.remaining, remaining - 1)
            after = list(stock)
            after.remove(active)
            after.append(returned.slip)
            self.assertTrue(any(sorted(s) == sorted(after)
                                for s, _ in actions(stock, False)))
            return tuple(after), returned.slip, mark

        j = live.ARRIVALS[1]
        tag = live.TAGS[0]
        stock, active = join((live.P, tag, j), tag, j)
        stock, active, first = call(stock, active, 2)
        self.assertEqual(active, (111, 206))
        self.assertTrue(held(active))
        stock, active = join(stock, active, live.P)
        self.assertEqual(active, (145, 227))
        stock, active, second = call(stock, active, 1)
        self.assertEqual((first, second), (False, False))
        self.assertEqual(stock, ((372, 227),))
        # If that first call is unmarked and the commission starts
        # only after the final join, the later first mark is still zero.
        unmarked = live.slips.move((111, 95))
        self.assertTrue(held(unmarked))
        late = live.Hand(live.slips.join(unmarked, live.P))
        late_first, late = live.contact(live.produce(late))
        late_second, late = live.contact(live.produce(late))
        self.assertEqual(late.slip, (372, 599))
        self.assertEqual((late_first, late_second), (False, True))

        right = live.prepare(0, live.TAGS[1])
        x, right = live.contact(live.produce(right))
        y, right = live.contact(live.produce(right))
        self.assertEqual((x, y), (False, False))
        # Deliberately apply the installed reader outside its licence.
        # The changed JE histories counterfeit the EE signature.
        for marks in ((first, x, y, second), (late_first, x, y, late_second)):
            memory = (0, 0, None)
            for bit in marks[:3]:
                memory, verdict = dido.four_marks(memory, bit)
            self.assertEqual(verdict, ((False, False),))
        self.assertEqual((first, x, y, second), (False,) * 4)
        self.assertEqual((late_first, x, y, late_second), (False, False, False, True))

    def test_finished_memory_cannot_validate_the_installation(self):
        # Prediction: 0001 cannot be produced by the ordered hands, but
        # the memory after it equals the one for the legal JE tape 0010.
        # Check all tapes, including those outside the paid order.
        legal = set()
        for origins in product((0, 1), repeat=2):
            for tape in live.survey(origins)['completed']:
                legal.update(tape[:n] for n in range(1, 5))
        self.assertEqual(len(legal), 27)
        accepted, saved = set(), {}
        for length in range(1, 5):
            for tape in product((False, True), repeat=length):
                memory = (0, 0, None)
                for bit in tape:
                    memory, verdict = dido.four_marks(memory, bit)
                if verdict:
                    accepted.add(tape)
                saved[tape] = memory, verdict
        self.assertEqual(accepted - legal, {(0, 0, 0, 1)})
        self.assertEqual(saved[0, 0, 0, 1], saved[0, 0, 1, 0])
        self.assertEqual(saved[0, 0, 0][1], ((False, False),))
        self.assertEqual(saved[0, 0, 0, 1][1], ((True, False),))

    def test_even_tag_without_prescribed_first_join(self):
        # Prediction: with (12,6) on both sides, every legal local
        # first join preserves E00/J11. The aggregate identifies EE
        # at 000 even without ordering, but cannot identify which
        # hand received J when exactly one did.
        tag = (12, 6)

        def routes(stock, marks=()):
            if len(marks) == 2:
                yield marks, stock
                return
            for after, _ in actions(stock, False):
                if len(after) < len(stock):
                    yield from routes(after, marks)
                else:
                    active, = (s for s in stock if min(s) > 0
                               and s[0] != s[1] and not held(s))
                    mark, back = live.contact(live.produce(live.Hand(active, 2-len(marks))))
                    self.assertIn(back.slip, after)
                    yield from routes(after, marks + (mark,))

        codes = []
        for origin in live.ARRIVALS:
            stock = (live.P, tag, origin)
            first_joins = [after for after, _ in actions(stock, False)]
            self.assertEqual(len(first_joins), 3)
            leaves = [list(routes(after)) for after in first_joins]
            self.assertTrue(all(leaves))
            self.assertEqual(sum(map(len, leaves)), 3)
            marks = {m for routes_after in leaves for m, _ in routes_after}
            self.assertEqual(len(marks), 1)
            codes.append(marks.pop())
            self.assertEqual(sum(tag in s for paths in leaves for _, s in paths), 1)
        self.assertEqual(codes, [(False, False), (True, True)])
        for a, b in product((0, 1), repeat=2):
            marks = codes[a] + codes[b]
            if marks.count(False) >= 3:
                self.assertEqual((a, b), (0, 0))
        self.assertEqual(sorted(codes[0]+codes[1]), sorted(codes[1]+codes[0]))

    def test_unordered_reader_exact(self):
        prefixes = defaultdict(set)
        reports = {}
        for origins in product((0, 1), repeat=2):
            for trace in live.survey(origins, interlocked=False, reader_ordered=False)['completed']:
                memory = (0, 0, None)
                for n, bit in enumerate(trace, 1):
                    memory, candidates = dido.four_marks(memory, bool(bit), ordered=False)
                    prefixes[trace[:n]].add(origins)
                    reports[trace[:n]] = candidates
        for prefix, possible in prefixes.items():
            self.assertEqual(set(reports[prefix]), possible, prefix)


if __name__ == '__main__':
    unittest.main()
