"""One unknown launch switch, two complete diaries and a junction archive."""

from itertools import product
from unittest import TestCase

from growth.post import PORTS, Post
from swirl.dido import penny_relay


def desk(post, slot):
    """All named mail and exits at a junction, or one's own private wait."""
    if slot < PORTS*post.volume:
        start = slot//PORTS*PORTS
        here = slice(start, start+PORTS)
    else:
        here = slice(slot, slot+1)
    return post.letters[here], post.routes[here]


def diary(post, seal):
    slot = post.letters.index(seal)
    return slot, desk(post, slot)


def affected(post, *, before):
    """Measure the components meeting the two inputs. Exclude simultaneous
    cuts elsewhere on those components, so the sign needs no ordering rule.
    """
    pair = {439, 443}
    loops = [c for c in post.circuits() if pair.intersection(c)]
    if before:
        switches = {i for c in loops for i in c
                    if i < PORTS*post.volume and post.letters[i]
                    and desk(post, i)[0].count(0) == PORTS-2}
        assert switches == pair
    return sorted(map(len, loops))


class SurgeryTests(TestCase):
    def test_who_can_tell_a_join_from_a_split(self):
        straight, crossed = posts = [Post(4, 149, sigma=s) for s in (1, -1)]
        self.assertEqual(straight.letters, crossed.letters)
        self.assertEqual([i for i, (a,b) in enumerate(zip(straight.routes, crossed.routes))
                          if a != b], [1200, 1201])
        for t in range(65):
            a, b = (desk(p, 439) for p in posts)
            if t <= 38:
                for tag in (371, 64):
                    self.assertEqual(diary(straight, tag), diary(crossed, tag))
            if t < 44:
                self.assertEqual(a, b)
            if t == 44:
                self.assertEqual([p.letters[449] for p in posts], [209, 222])
            if t < 64:
                self.assertEqual(list(map(bool, a[0])), list(map(bool, b[0])))
                self.assertEqual(a[1], b[1])
            if t == 64:
                self.assertEqual([p.letters[439] for p in posts], [266, 0])
            if t == 38:
                self.assertEqual((straight.letters[439], straight.letters[443]), (371, 64))
                self.assertEqual((straight.routes[439], straight.routes[443]), (474, 462))
                self.assertEqual([affected(p, before=True) for p in posts], [[34,94], [208]])
            if t == 39:
                self.assertEqual((straight.routes[439], straight.routes[443]), (462, 474))
                self.assertEqual([affected(p, before=False) for p in posts], [[128], [38,170]])
            for p in posts:
                p.step()

    def test_what_the_traveller_missed_between_visits(self):
        self.assertEqual(55//PORTS, 70//PORTS)
        openings = ((1, [23,29], False), (-1, [23,27,31], True))
        for (sign, intervening, split), door in product(openings, (False, True)):
            post = Post(4, 149, sigma=sign)
            carried = False
            flashes, calls = [], []
            for t in range(38):
                flash = bool(post.letters[70])
                if flash:
                    flashes.append(t)
                caller = post.letters[55] == 64
                door, reply = penny_relay(door, flash, carried if caller else None)
                if caller:
                    calls.append(t)
                    carried = reply
                post.step()
            self.assertEqual(calls, [21,33])
            self.assertEqual([t for t in flashes if calls[0] < t <= calls[1]], intervening)
            self.assertEqual(post.letters[443], 64)
            self.assertEqual(carried, split)
