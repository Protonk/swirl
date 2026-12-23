from collections import defaultdict
from importlib import import_module
from itertools import product
import unittest

from swirl import dido
from notes.appointment.three import held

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
