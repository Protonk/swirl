"""Check the photographs with the full post, and count orders using labelled mail."""

from collections import Counter
from itertools import groupby, product
from unittest import TestCase

from growth.callers import (EARLY, LATE, State, arrivals, census, desk_record,
                            old_return, opening, photographs, replay, roads,
                            seats, surviving)
from growth.post import Post


def named_count(tags, chairs):
    """Advance four named callers, one whole layer of the search at a time.

    Track positions, directions of the four changes, and whether the two
    opening callers have left. No switch updates or memoised path counts.
    """
    # Each row starts at 0 and 6. The two changes on a row have opposite
    # signs. At the desk the initial signs on the two rows also disagree.
    initial = (0, 6, 0, 6)
    signs = (1, -1, -1, 1)
    frontier = Counter({(initial, (True, True), False): 1})
    finals = Counter()
    while frontier:
        more = Counter()
        for (pos, first, closed), ways in frontier.items():
            choices, waiting = [], []
            for i, x in enumerate(pos):
                other = pos[i ^ 1]
                if (x+1) % 10 == other or (closed and x == 1):
                    continue
                if x == 0 and not first[i//2]:
                    waiting.append(i)
                elif not chairs or x != 5 or other == 4:
                    choices.append((i,))
            if len(waiting) == 2:
                a, b = waiting
                if signs[a] == signs[b]:
                    choices.append((a, b))
                else:
                    choices.extend([(a,), (b,)])
            if closed and (not chairs or not choices):
                finals[tuple(tag for _, tag in sorted(zip(
                    [10*(i//2)+x for i, x in enumerate(pos)], tags)))] += ways
                continue
            assert choices
            if closed:
                assert all(pos[i] > 1 for e in choices for i in e)
            for step in choices:
                new, credit = list(pos), list(first)
                for i in step:
                    if pos[i] == 0:
                        credit[i//2] = False
                    new[i] = (pos[i]+1) % 10
                more[(tuple(new), tuple(credit), closed or len(step) == 2)] += ways
        frontier = more
    return finals


class CallerTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.film = photographs()
        cls.split = opening(cls.film, 65)
        cls.late = opening(cls.film, 69)
        cls.chairs = seats(cls.split)
        cls.roads = roads(cls.film)

    def test_every_proper_interval(self):
        failures = [(a, b) for a in self.film for b in self.film
                    if a <= b and not surviving(self.film, a, b)]
        self.assertEqual(failures, [(64, 70)])
        self.assertEqual([len(surviving(self.film, t, t)) for t in self.film],
                         [2, 4, 4, 4, 4, 4, 2])
        self.assertEqual([c[0] for c in self.roads], [81, 82])
        self.assertEqual(self.late.rows, ('1111000000', '0000111111'))
        self.assertEqual(old_return(self.split).occupied(), ((5,), (5,)))
        self.assertEqual(self.film[70].arrivals, {11, 14, 245, 298})

    def test_one_extra_trip_recovers_the_photographs_without_resetting(self):
        # The split at 64 is already included in both settings of frame 65.
        prefix = 'A06 B06 A17 B17 A28 B28 A39 B39 '
        endings = set()
        for side in 'AB':
            states = list(replay(self.split, self.chairs, prefix + side+'0124356789 + A4 B4'))
            self.assertEqual(states[16], self.late)
            self.assertEqual(states[26].occupied(), self.late.occupied())
            for n, t in zip((0, 4, 8, 12, 16, 26, 29), (65, 66, 67, 68, 69, 69, 70)):
                s = states[n]
                digits = {i: b for c, w in zip(self.roads, s.rows) for i, b in zip(c, w)}
                self.assertEqual(s.joined, t == 70)
                self.assertEqual(arrivals(self.film[t], digits), self.film[t].arrivals)
            endings.add(states[-1].rows)
        self.assertEqual(endings, {(w, w) for w in ('1000011111', '0111100000')})

    def test_counts_and_which_letters_went_home(self):
        post = Post(3, 4)
        while post.tick < 65:
            post.step()
        def names():
            return tuple(post.letters[i] for c in self.roads for i in c if post.letters[i])
        start = names()
        while post.tick < 70:
            post.step()
        a, b, c, d = names()
        self.assertEqual((a, b, c, d), (19, 111, 3, 58))
        self.assertEqual(named_count(start, True),
                         {(a,b,d,c): 146315052576, (b,a,c,d): 146315052576})
        for run, chairs, total, pictures, low, high in (
                (self.split, (), 144295568945970084, 64, 24, 38),
                (self.late, (), 199394976, 60, 10, 22),
                (self.split, self.chairs, 292630105152, 1, 30, 30),
                (self.late, self.chairs, 624, 1, 14, 14)):
            result = census(run, chairs)
            self.assertTrue(all(r.final.joined for r in result))
            self.assertEqual(sum(result.values()), total)
            self.assertEqual(len({r.final.occupied() for r in result}), pictures)
            self.assertEqual({r.changes for r in result}, set(range(low, high+1)))
            if chairs:
                self.assertEqual({r.final.occupied() for r in result}, {((1,5),(1,5))})
        self.assertEqual(sum(named_count(start, False).values()), 144295568945970084)

    def test_right_at_the_desk(self):
        records = []
        for orders, still_due in [(EARLY, 4), (LATE, 0)]:
            states = list(replay(self.split, self.chairs, orders))
            at = next(i for i, s in enumerate(states) if s.joined)
            self.assertEqual(len(states)-1-at, still_due)
            self.assertEqual(states[at].occupied() == states[-1].occupied(), not still_due)
            # The desk hears changes at its switches and both neighbours.
            records.append([k for k, _ in groupby(map(desk_record, states))])
        self.assertEqual(records[0], records[1])
        result = census(self.split, self.chairs)
        self.assertEqual({r.after_join for r in result}, set(range(5)))

    def test_change_the_two_gaps(self):
        for far, near in product((4, 6), repeat=2):
            a = '0'*far + '1'*near
            b = '1'*far + '0'*near
            start = State((a,b), (True,True))
            outcomes = census(start, seats(start))
            self.assertEqual({r.changes for r in outcomes}, {3*(far+near)})
            expected = ((1, far-1),)*2
            self.assertEqual({r.final.occupied() for r in outcomes}, {expected})
            self.assertEqual(expected == ((1, near+1),)*2, (far, near) == (6,4))
