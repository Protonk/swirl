"""The empty place is on a particular side of an actual join."""
from collections import Counter
from itertools import product
import unittest

from notes.room import pond, replay
from swirl import dido, slips


class Room(unittest.TestCase):
    def test_first_three_calls_have_actual_successors(self):
        frames = next(replay.rounds(1))
        self.assertEqual(frames, [
            (((13, 8), (34, 21)), (21, 34), None),
            ((None, (47, 29)), (55, 34), 55),
            (((47, 76), None), (55, 34), 76),
            (((47, 76), None), (55, 89), 89),
            (((47, 76), (144, 89)), None, 144),
        ])
        self.assertIsNone(replay.cross(frames[0]))
        self.assertIsNone(replay.visit(frames[1]))
        self.assertIsNone(replay.cross(frames[2]))
        self.assertIsNone(replay.visit(frames[-1]))
        self.assertEqual(slips.join(*frames[0].places), frames[1].places[1])

    def test_miss_and_an_unusable_vacancy(self):
        self.assertEqual(dido.room_offer(replay.opening(), (22, 33)),
                         (replay.opening(), (55, 33)))
        self.assertIsNone(dido.room_offer(replay.opening(), (6, 6)))
        # Both old marks are real, but the two gaps cancel.
        start = replay.opening((1, 2), (3, 1))
        first, last = replay.round_trip(start, (1, 4))
        self.assertEqual(first.places, ((3, 2), (3, 4)))
        self.assertEqual(last.places, (None, (6, 6)))
        self.assertIsNone(replay.visit(last))
        self.assertIsNone(replay.cross(last))

    def test_two_misses_can_be_necessary(self):
        start = replay.opening((1, 12), (1, 13))
        trace = replay.round_trip(start, (1, 14))
        self.assertEqual([f.word for f in trace[1:]], [15, 52, 29, 44, 73])
        self.assertEqual(trace[-1].places, ((27, 52), (44, 73)))
        self.assertFalse(slips.accepts((27, 52), (27, 28)))

    def test_somebody_else_can_take_the_place(self):
        vacancy = next(replay.rounds(1))[2]
        # The visitor need never come back. No recognition of its name.
        b = replay.Frame(vacancy.places, (48, 49), None)
        taken = replay.visit(b)
        self.assertEqual(taken.places, ((47, 76), (97, 49)))
        self.assertIsNone(taken.visitor)
        self.assertIsNotNone(slips.move(slips.join(*taken.places)))
        self.assertEqual(dido.room_offer(taken.places, vacancy.visitor),
                         (taken.places, (55, 89)))

    def test_first_opportunity_breaks_the_second_renewal(self):
        early = list(replay.rounds(2, immediate=True))
        self.assertEqual([tuple(map(max, t[-1].places)) for t in early],
                         [(76, 89), (267, 191)])
        with self.assertRaises(ValueError):
            replay.supplied(early[-1][-1].places)
        repeated = list(replay.rounds(2))[1]
        self.assertEqual([f.word for f in repeated[1:]], [212, 356, 356, 568])
        self.assertNotEqual(repeated[2].places[0], repeated[3].visitor)

    def test_replenish_one_at_a_time(self):
        for trace in replay.rounds(50):
            self.assertIn(len(trace), (5, 6))
            a, b = trace[-1].places
            self.assertGreaterEqual(max(b) - max(a), 3)
            self.assertIsNotNone(slips.move(slips.join(a, b)))

    def test_all_small_occupied_openings(self):
        # Postmoves with entries 1..12, including both orientations.
        papers = [s for s in product(range(1, 13), repeat=2)
                  if min(s) < max(s) < 2 * min(s)]
        census = Counter()
        for a, b in product(papers, repeat=2):
            if max(a) >= max(b):
                continue
            guest = replay.supplied((a, b))
            for order in (guest, guest[::-1]):
                trace = replay.round_trip((a, b), order)
                if slips.move(slips.join(a, b)) is None:
                    self.assertEqual(len(trace), 2)
                    census["quiet"] += 1
                    continue
                self.assertIn(len(trace), (5, 6))
                census[len(trace)-3] += 1
                p, q = trace[-1].places
                self.assertLess(max(p), max(q))
                self.assertIsNotNone(slips.move(slips.join(p, q)))
        self.assertTrue(all(census[k] for k in ("quiet", 2, 3)))

    def test_pond_views(self):
        old, new = pond.check()
        self.assertEqual(old - new, {(4, 5): 1})
        split, joint = replay.two_views()
        self.assertEqual(split, [{4}, {5}])
        self.assertEqual(joint, [set(), {4, 5}])
        self.assertEqual(pond.singles(split), pond.singles(joint))
        self.assertEqual(pond.dark_pair_counts(joint) - pond.dark_pair_counts(split), old - new)
