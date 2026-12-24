"""The visitor brings the mirror. A vacancy observes two agreements."""

from itertools import product
import unittest

from notes.room import counterfeit, replay, side
from swirl import dido, slips


class WrittenSide(unittest.TestCase):
    def test_the_old_failure_is_an_appointment(self):
        first, second, third = side.descending()
        self.assertEqual(first[-1].places, ((47, 76), (55, 89)))
        self.assertEqual(second[-1].places, ((267, 165), (191, 102)))
        self.assertEqual(third[0].visitor, (76, 267))
        self.assertEqual(third[1].places, (None, (458, 267)))
        self.assertEqual(third[1].visitor, (343, 267))
        self.assertEqual(third[-1].places, ((458, 725), (343, 610)))
        # Holding the old mirror fixed would have let this paper go.
        self.assertEqual(dido.room_offer(third[0].places, third[0].visitor),
                         (third[0].places, (343, 267)))

    def test_the_new_rule_cannot_copy_the_old(self):
        self.assertEqual(list(side.hidden()),
                         [((47, 76), False, True), ((42, 76), True, True)])
        # A single turned slip leaves the two spoken words untouched.
        vacancy = ((47, 76), None)
        self.assertEqual(dido.side_offer(vacancy, (55, 34)), (((47, 76), (55, 89)), None))
        self.assertEqual(dido.side_offer(vacancy, (34, 55)), (vacancy, (89, 55)))
        self.assertEqual(dido.side_offer(((76, 47), None), (34, 55)),
                         (((76, 47), (89, 55)), None))

    def test_four_after_the_crossing(self):
        trace = side.fourth()
        self.assertEqual([f.word for f in trace], [None, 7, 20, 13, 20, 33, 53])
        for f in trace[2:-1]:
            self.assertEqual(f.places, ((20, 11), None))
            self.assertIsNotNone(f.visitor)
        self.assertEqual(trace[-1], (((20, 11), (53, 33)), None, 53))

    def test_the_two_contacts_and_both_refusals(self):
        report = counterfeit.check()
        self.assertEqual(report["vacancy_controls"], ((77, 48), (48, 76)))
        self.assertEqual(report["four_calls"], [39, 76, 115, 191])

    def test_previous_additions(self):
        start, trace = side.small_hand()
        self.assertEqual(start, (73, 3))
        self.assertEqual(trace[0], (((47, 76), (2, 3)), (73, 76), None))
        self.assertEqual(trace[1], ((None, (49, 79)), (149, 76), 149))
        # Ordinary moves strictly raise the high entry. For y <= 20,
        # no larger initial entries could reach the required input.
        inputs = set(product(range(1, 21), repeat=2))
        for depth in (1, 2):
            inputs = {t for s in inputs if (t := slips.move(s)) is not None}
            for y in range(2, 21):
                for x in range(1, y):
                    possible = 2*x < y and (depth == 1 or y < 3*x)
                    for paper in [(y-x, y), (y, y-x)]:
                        self.assertEqual(paper in inputs, possible)

    def test_small_hand_at_every_small_live_crossing(self):
        papers = [s for s in product(range(1, 13), repeat=2)
                  if min(s) < max(s) < 2 * min(s)]
        for a, b in product(papers, repeat=2):
            if max(a) >= max(b):
                continue
            crossing = dido.room_across((None, slips.join(a, b)))
            if crossing is None:
                continue
            y, vacant = crossing
            self.assertGreaterEqual(y, 12)
            for small in [(1, 2), (2, 1)]:
                p, work = dido.side_offer(vacant, small)
                if work is not None:
                    p, work = dido.side_offer(p, work)
                self.assertIsNone(work)
                x = max(p[1])
                self.assertIn(x, (3, 5))
                guest = slips.move((y-x, x))
                opened, held = dido.side_offer(p, guest)
                self.assertEqual(held, (2*y-x, y))
                self.assertIsNotNone(dido.room_across(opened))

    def test_every_other_move_can_miss_indefinitely(self):
        samples = list(side.alternate(128))
        self.assertEqual(len(samples), 128)
        self.assertEqual([(a, b) for a, b, _ in samples[:3]],
                         [(89, 144), (233, 377), (610, 987)])
        self.assertTrue(all(p == ((47, 76), None) for _, _, p in samples))

    def test_two_strangers_with_different_words_on_the_required_side(self):
        # No common history or clock. The first 76 is a real addition.
        # Another copy of the same approach may fail just as often.
        p = ((47, 76), None)
        for _ in range(3):
            self.assertEqual(dido.side_offer(p, (48, 28)), (p, (48, 76)))
        self.assertEqual(dido.side_offer(p, (2, 1)), (((47, 76), (2, 3)), None))
        # Even this very small deposit admits another worker.
        opened, visitor = dido.side_offer(((47, 76), (2, 3)), (73, 76))
        self.assertEqual((opened, visitor), ((None, (49, 79)), (149, 76)))
        self.assertEqual(dido.room_across(opened), (128, ((128, 79), None)))

    def test_silence_and_wrong_centre(self):
        places = replay.opening()
        self.assertEqual(dido.side_offer(places, (22, 33)), (places, (55, 33)))
        self.assertIsNone(dido.side_offer(places, (4, 4)))
        self.assertIsNone(dido.side_offer((None, None), (1, 2)))
        quiet = side.play(replay.opening((1, 2), (3, 1)), (1, 4))
        self.assertEqual(quiet[-1].places, (None, (6, 6)))
        self.assertIsNone(dido.side_offer(quiet[-1].places, (1, 2)))
        self.assertIsNone(replay.cross(quiet[-1]))
        with self.assertRaises(ValueError):
            dido.side_offer(places, (0, 34))

    def test_either_orientation_of_the_old_grip_on_one_move(self):
        # Compare against the two older grips. These two test runs do
        # not give the real visitor a second addition or another slip.
        for x, y in product(range(3, 11), repeat=2):
            places = ((x, x-1), (y-1, y))
            for s in product(range(1, 11), repeat=2):
                result = dido.side_offer(places, s)
                if s[0] == s[1]:
                    self.assertIsNone(result)
                    continue
                old = [dido.room_offer(order, s) for order in (places, places[::-1])]
                hits = [out for out in old if out[0][0] is None]
                self.assertLessEqual(len(hits), 1)
                self.assertEqual(result, hits[0] if hits else (places, slips.move(s)))

    def test_every_small_stranger_can_supply_an_appointment(self):
        # Any postmove resident and any live visitor with entries 1..12.
        lengths = set()
        pairs = list(product(range(1, 13), repeat=2))
        for r in pairs:
            if not min(r) < max(r) < 2 * min(r):
                continue
            for s in pairs:
                if s[0] == s[1]:
                    continue
                places = (r, None)
                for n in range(1, 5):
                    successor = slips.move(s)
                    places, s = dido.side_offer(places, s)
                    if s is None:
                        lengths.add(n)
                        self.assertEqual(places, (r, successor))
                        break
                    self.assertEqual((places, s), ((r, None), successor))
                else:
                    self.fail("four consecutive moves failed to lodge")
                # Exercise the promised work. Only the bench sizes the caller.
                x, y = sorted(map(max, places))
                self.assertLess(x, y)
                for guest in [(y-x, y), (y, y-x)]:
                    hit, kept = dido.side_offer(places, guest)
                    self.assertEqual(hit, (None, slips.join(*places)))
                    self.assertEqual(kept, slips.move(guest))
                    self.assertIsNotNone(dido.room_across(hit))
        self.assertEqual(lengths, {1, 2, 3, 4})
