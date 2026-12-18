"""The reviewer sees the counts. No counter is in a Ring."""

from functools import lru_cache
from itertools import product
from unittest import TestCase

from growth.clearance import (Ring, act, budget, exposure, film, first_arrivals,
                              guarded_shutter, joined, journal, moves, ninth,
                              places, shutter, stamped, third_trials, view)
from swirl.dido import agreement_after_silence


def subsets(n):
    for mask in range(1 << n):
        yield frozenset(i for i in range(n) if mask & (1 << i))


class LightTests(TestCase):
    def test_one_door_forever(self):
        tapes = []
        for ends, order in [('111', '852741630'), ('101', '876543210')]:
            rows = tuple(film(joined(ends), map(int, order * 2)))
            self.assertEqual(rows[0], rows[-1])
            self.assertTrue(all(x != y for x, y in zip(rows[0], rows[9])))
            tapes.append(journal(rows, 0))
        self.assertEqual(tapes[0], tapes[1])

    def test_which_side_of_the_ninth(self):
        records = set()
        for quiet in range(8, 13):
            order = ninth(quiet)
            rows = tuple(film(joined('111'), order))
            self.assertEqual(order.index(0), quiet)
            self.assertEqual(exposure(rows), quiet)
            self.assertIs(agreement_after_silence(0, quiet), True if quiet > 8 else None)
            records.add(tuple(journal(rows, i) for i in range(9)))
        self.assertEqual(len(records), 1)

    def test_even_with_all_ticks_and_five_digits(self):
        # The last two rounds return both rings to the start of round two.
        a = tuple(film(joined('111'), map(int, '875465210' + '876345210' * 2)))
        b = tuple(film(joined('101'), map(int, '876543210' * 3)))
        for rows in (a, b):
            self.assertEqual(rows[9], rows[-1])
        for x, y in zip(a, b):
            self.assertEqual(x[-2:] + x[:3], y[-2:] + y[:3])

    def test_every_neighbourhood_including_the_repeat(self):
        for groups, sharp in product(range(3, 21), (False, True)):
            n = 3 * groups
            records = []
            for order, light in zip(shutter(groups, sharp), (3, n-1 if sharp else n-3)):
                self.assertEqual(sorted(order), list(range(n)))
                rows = tuple(film(joined('1' * groups), order * 2))
                self.assertEqual((rows[n], rows[-1]), ('010' * groups, rows[0]))
                self.assertEqual(exposure(rows), 2 * light)
                records.append(tuple(journal(rows, i) for i in range(n)))
            self.assertEqual(*records)

    def test_wider_views_with_clock_readings(self):
        for s, t, r in ((12, 12, 1), (16, 24, 2), (18, 24, 4)):
            start, orders = guarded_shutter(s, t, r)
            n = len(start.bits)
            a, b = (tuple(film(start, order)) for order in orders)
            self.assertEqual(a[-1], b[-1])
            self.assertEqual(exposure(a), 3)
            self.assertEqual(exposure(b), 3 + t*(t+1)//(2*n)*(2*n))
            for i in range(n):
                self.assertEqual(tuple(stamped(a, i, r, 2*n)), tuple(stamped(b, i, r, 2*n)))


class WithoutReturnWire(TestCase):
    def test_two_answers_at_the_third_switch(self):
        for ends in product('01', repeat=3):
            agree = len(set(ends)) == 1
            answers = list(third_trials(ends))
            self.assertEqual(len(answers), 1779 if agree else 1)
            for order, tape, answer in answers:
                self.assertIs(answer, agree)
                if ends[0] == ends[-1]:
                    self.assertNotIn(0, order)
                self.assertEqual(tape, journal(film(joined(ends), order), 2))
            if agree:
                self.assertEqual({len(t) for _, t, _ in answers}, {3, 6})
            else:
                self.assertEqual(len(answers[0][0]), 0 if ends[0] != ends[1] else 11)

    def test_remove_the_pin_even_giving_the_clock_back(self):
        a = tuple(film(joined('111'), map(int, '218708543' + '210678543' * 2)))
        b = tuple(film(joined('110'), map(int, '210876543' * 3)))
        for rows in (a, b):
            self.assertEqual(rows[9], rows[-1])
        self.assertEqual([x[1:6] for x in a], [x[1:6] for x in b])

    def test_bar_zero_and_leave_the_answer_at_one(self):
        for ends in product('01', repeat=3):
            agree = len(set(ends)) == 1
            todo = [joined(ends)]
            seen = set()
            while todo:
                ring = todo.pop()
                if ring in seen:
                    continue
                seen.add(ring)
                more = [act(ring, e) for e in moves(ring) if e[1] != 0]
                shown = view(ring.bits, 1) in ('000', '111')
                if shown or not more:
                    self.assertEqual(shown, agree)
                if shown:
                    self.assertTrue(all(view(s.bits, 1) == view(ring.bits, 1) for s in more))
                todo.extend(more)

    def test_waiting_for_a_new_input(self):
        # Agreement leaves every ordinary choice. In a mixed run, no
        # path reaches a copy at zero. Installing one move late can do this too.
        def check(start, live):
            seen = set()
            todo = [(start, frozenset({0, 3, 6}))]
            while todo:
                w, waiting = todo.pop()
                if (w, waiting) in seen:
                    continue
                seen.add((w, waiting))
                choices = list(first_arrivals(w, waiting))
                if live:
                    self.assertEqual([i for i, _, _ in choices], [i for _, i in moves(Ring(w))])
                else:
                    self.assertFalse(any(i == 0 for i, _, _ in choices))
                todo.extend((v, pending) for _, v, pending in choices)
        for ends in product('01', repeat=3):
            check(joined(ends).bits, len(set(ends)) == 1)
        check(act(joined('111'), ('copy', 8)).bits, False)


class RequestTests(TestCase):
    def test_room_is_reserved_even_if_the_letter_is_late(self):
        # Site 1 sees two empty places. Site 0 has nothing to send yet.
        ring = joined('111')
        requests = {0}
        for i in (2, 1, 5, 4, 3, 2):
            self.assertNotIn(('offer', 0), moves(ring, requests))
            self.assertIn(('copy', i), moves(ring, requests))
            ring = act(ring, ('copy', i))
        self.assertIn(('offer', 0), moves(ring, requests))
        ring = act(ring, ('offer', 0))
        self.assertNotIn(('copy', 0), moves(ring, requests))
        for i in (8, 7, 6, 5, 4, 3):
            self.assertIn(('copy', i), moves(ring, requests))
            ring = act(ring, ('copy', i))
            self.assertEqual(view(ring.bits, 1), '111')
        self.assertIn(('copy', 0), moves(ring, requests))
        self.assertFalse(act(ring, ('copy', 0)).offers)

    def test_a_move_of_one_place(self):
        a, b = joined('111'), joined('101')
        self.assertEqual(budget(a.bits, {0, 2, 4}), (0, 1, 1, 1, 1, 2, 1, 1, 1))
        self.assertIsNone(budget(a.bits, {0, 1, 4}))
        for req in ({0, 2, 4}, {0, 1, 4}):
            self.assertEqual(sum(budget(b.bits, req)), 4)
        self.assertEqual(sum(budget(a.bits, {0, 3, 6})), 6)
        for ends in product('01', repeat=3):
            bound = budget(joined(ends).bits, {0})
            self.assertEqual(bound is None, len(set(ends)) == 1)

    def test_sites_name_a_set_on_the_ring(self):
        ring = joined('111')
        self.assertIsNone(budget(ring.bits, [0, 0, 0]))
        for i in (-1, 9):
            with self.assertRaises(ValueError):
                budget(ring.bits, {i})
            with self.assertRaises(ValueError):
                list(moves(ring, {i}))

    def test_all_small_rings_against_moving_letters(self):
        # Independent dynamics. Slide a 1 into a 0, requiring a second 0
        # where requested. Erase offers here, then check actual offers below.
        for n in range(3, 8):
            for req in subsets(n):
                @lru_cache(None)
                def bound(w):
                    return budget(w, req)

                for bits in product('01', repeat=n):
                    w = ''.join(bits)
                    left = bound(w)
                    busy = places(w)
                    stuck = True
                    for i in range(n):
                        if not busy[i-1] or busy[i] or (i in req and busy[(i+1) % n]):
                            continue
                        stuck = False
                        v = w[:i] + str(1 - int(w[i])) + w[i+1:]
                        self.assertEqual(places(v), tuple(
                            x + (j == i) - (j == (i-1) % n) for j, x in enumerate(busy)))
                        self.assertEqual(bound(v), None if left is None else
                                         tuple(x - (i == j) for j, x in enumerate(left)))
                    self.assertEqual(stuck, left == (0,) * n)

    def test_all_three_piece_orders_with_offers(self):
        # Inspect the entire reachable graph for each installation. A copy
        # spends exactly one unit of any finite bound. Offers cannot cycle.
        for req in subsets(9):
            @lru_cache(None)
            def bound(w):
                return budget(w, req)

            seen = set()
            todo = [joined(e) for e in product('01', repeat=3)]
            while todo:
                ring = todo.pop()
                if ring in seen:
                    continue
                seen.add(ring)
                word, offered = ring
                left = bound(word)
                busy = places(word)
                self.assertTrue(offered <= req)
                self.assertTrue(all(not busy[i] and not busy[(i+1) % 9] for i in offered))
                choices = set(moves(ring, req))
                self.assertEqual(not choices, left == (0,) * 9)
                if not choices:
                    self.assertFalse(offered)
                for event in choices:
                    kind, i = event
                    after = act(ring, event)
                    if kind == 'offer':
                        self.assertNotIn(i, offered)
                        self.assertEqual(after, Ring(word, offered | {i}))
                    else:
                        self.assertTrue(i not in req or i in offered)
                        self.assertEqual(after.offers, offered - {i})
                        self.assertEqual(bound(after.bits), None if left is None else
                                         tuple(x - (i == j) for j, x in enumerate(left)))
                    todo.append(after)
