"""One local installation at every house, with the investigator outside."""

from itertools import product
from unittest import TestCase

from growth.house import (Houses, collapse, controls, every_start, reports,
                          sightings, unwrite, write)
from growth.post import PORTS
from growth.turn import PERIOD, Pond, current, history
from swirl.dido import house_signal


class InkTests(TestCase):
    def test_three_visits_at_every_house(self):
        for c, h, t in ((False, 6, 296), (True, 5, 42)):
            for villages in (1, 2, 3, 5):
                period, rows = reports(Pond(c, villages))
                self.assertEqual(period, PERIOD)
                self.assertEqual(list(sightings(rows)),
                                 [(h+7*i, t, 'sxs') for i in range(villages)])
                # The final letter is sent back by the entrance it came in.
                # Port 2 faces the next house, port 1 the previous one.
                here, = [(a, b) for a, b, k in rows[h-1] if k == t]
                self.assertEqual(here, (1, 1) if c else (2, 2))
            self.assertEqual(current(list(history(c, steps=PERIOD-1))), (-1 if c else 1,)*7)

    def test_the_wrong_phase(self):
        early, late = list(controls(1)), list(controls(-1))
        self.assertEqual(len(early), 314)
        self.assertTrue(all(r[4] == 0 for r in early))
        self.assertEqual(max(r[0] for r in early), 16)
        self.assertIn((23, True, 3, 6116, 0, 2, 3692), late)

    def test_the_last_loss_even_with_seals(self):
        for c, k, last, h, books in (
                (False, 1073, 1068, 0, ((1, 2), (2, 2))),
                (True, 819, 814, 2, ((2, 1), (1, 1)))):
            for named in (False, True):
                run = collapse(Pond(c), named)
                self.assertEqual((run.beginning, run.period), (k, 152 if named else 76))
                self.assertEqual((run.net, len(run.trades), run.trades[-1]),
                                 ((0,)*7, 33, (last, h+1)))
                (a, p), (b, q) = run.before
                self.assertEqual(a, b)
                self.assertEqual([(i, x, y) for i, (x, y) in enumerate(zip(p, q)) if x != y],
                                 [(h, *books)])
            starts = list(every_start(c))
            self.assertEqual(len(starts), 336)
            self.assertEqual({count for _, count in starts}, {33})
            self.assertEqual((min(starts), max(starts)), ((785, 33), (1120, 33)))

    def test_the_scroll_keeps_the_film(self):
        for c in (True, False):
            short, long = Houses(Pond(c)), Houses(Pond(c), 'scroll')
            before = long.state(True)
            for k in range(1400):
                self.assertEqual(long.step(), short.step())
                self.assertEqual(long.pond.frame(), short.pond.frame())
                if k == (814 if c else 1068):
                    self.assertEqual(max(map(len, long.books))-2, 297 if c else 383)
            for _ in range(1400):
                long.back()
            self.assertEqual(before, long.state(True))
            with self.assertRaises(ValueError):
                short.back()

    def test_one_more_place(self):
        # 0 denotes cancellation or a clean entry. 3 denotes both wires.
        for width, first, h in ((399, 1524, 6), (400, 1294, 2)):
            ring, ref = Houses(Pond(), width), Houses(Pond(), 'scroll')
            before = ring.state(True)
            fires = []
            for k in range(first):
                fires.extend(ring.step())
                ref.step()
                self.assertEqual(ring.pond.frame(), ref.pond.frame())
                if k == 1294:
                    self.assertEqual(ring.books[2][-3:], (2, 1, 0))
                    self.assertEqual(ref.books[2][-402:-399], (1, 3, 2))
            self.assertEqual(len(fires), 33)
            self.assertEqual(ring.step(), (h,))
            self.assertEqual(ref.step(), ())
            self.assertEqual(ring.books[h][-3:], (1, 3, 1))
            if width == 400:
                self.assertEqual(ref.books[h][-3:], (3, 2, 2))
                self.assertEqual(ref.books[h][-403:-400], (2, 1, 3))
            for _ in range(first+1):
                ring.back()
            self.assertEqual(ring.state(True), before)

    def test_local_inverse_on_arbitrary_ink(self):
        for width in (3, 4):
            for old in product(range(4), repeat=width):
                for v in (1, 2, 3):
                    self.assertEqual(unwrite(write(old, v, width), v, width), old)
        for q, side, old in product((False, True), (1, 2, 3), product(range(4), repeat=3)):
            # Both previous modes of the switch, either visitor and both.
            post = Houses(Pond(q), 3)
            p = post.pond
            p.letters[:] = [0]*len(p.letters)
            i = 2 * PORTS
            p.letters[i:i+2] = [side & 1, side & 2]
            post.books[2] = old
            saved = (p.letters.copy(), p.routes.copy(), post.books.copy())
            post.step()
            post.back()
            self.assertEqual(saved, (p.letters, p.routes, post.books))
        for n in (0, 1, 2):
            with self.assertRaises(ValueError):
                Houses(Pond(), n)

    def test_both_directions_at_a_single_visit(self):
        for a, b, c in product(range(4), repeat=3):
            for out in (1, 2, 3):
                self.assertEqual(house_signal((a, b, c), out),
                                 (a, b, c, out) in ((1,3,1,1), (2,3,2,2)))
