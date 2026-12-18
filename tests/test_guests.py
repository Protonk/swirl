"""Follow the bits also in the ordinary post where the host can change."""

from collections import Counter
from copy import deepcopy
from unittest import TestCase

from growth.guests import Guests, best_opening, circuits
from growth.invitations import learn
from growth.post import Post
from growth.turn import PERIOD


class GuestTests(TestCase):
    def test_no_named_recipient(self):
        for spec in ({}, {'equal': True}, {'sigma': -1}, {'frozen': True}):
            p = Post(4, 4, **spec)
            for _ in range(64):
                p.step()
            book = learn(deepcopy(p), 12)
            g = Guests(p)
            g.ink = [-1 if i % 3 else 1 for i in range(len(g.ink))]
            g.mail = [(-1 if v % 5 else 1) if v else 0 for v in p.letters]
            before = deepcopy(g)
            pending = {}
            for t in range(30):
                # The roll calls predict the name and delay.
                # Neither participates in Guests. Read each old promise
                # before placing its successor.
                here = book.positions()
                counts = Counter(book.meeting(i) for i in here.values())
                for host, i in here.items():
                    if i in pending:
                        self.assertEqual(pending.pop(i), (host, t, g.ink[i]))
                    guest = book.guests[host]
                    flip = book.meeting(i) is not None and counts[book.meeting(i)] == 2
                    pending[i] = guest, t+len(book.words[guest]), (-1 if flip else 1)*g.mail[i]
                old = g.ink.copy()
                wires = g.routes.copy()
                self.assertEqual(g.step(), book.step())
                self.assertEqual({j for j, a in enumerate(g.mail) if a}, set(book.positions().values()))
                for i in here.values():
                    self.assertEqual(g.mail[wires[i]], old[i])
            self.assertTrue(all(t >= 30 for _, t, _ in pending.values()))
            for _ in range(30):
                g.step(reverse=True)
            self.assertEqual(vars(g), vars(before))

    def test_both_launches_and_covers(self):
        for c in (False, True):
            direction = -1 if c else 1
            base = list(circuits(c))
            self.assertEqual(Counter((len(b.path), b.turns, b.sign) for b in base),
                             {(3, direction, 1): 2, (10, -2*direction, -1): 2,
                              (13, 3*direction, 1): 1})
            for n in range(1, 9):
                expected = Counter()
                for b in base:
                    m, length, sign = b.copies(n)
                    expected[length, sign] += m
                observed = Counter((len(b.path), b.sign) for b in circuits(c, n))
                self.assertEqual(observed, expected)
                p = best_opening(c, n)
                start = deepcopy(p)
                for _ in range(PERIOD):
                    p.step()
                self.assertEqual(p.routes, start.routes)
                misses = sum(a != b for a, b in zip(p.ink+p.mail, start.ink+start.mail))
                self.assertEqual(misses, (0, 2, 4, 2)[n % 4])
                for _ in range(PERIOD):
                    p.step(reverse=True)
                self.assertEqual(vars(p), vars(start))
