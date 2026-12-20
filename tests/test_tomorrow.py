"""The referee sees the slips and the joins. Dido hears only replacements."""

import unittest
from itertools import combinations, islice, repeat

from swirl.after_you import join, move, replies
from swirl.dido import read_addition, read_right_join
from swirl.tables import arrive
from swirl.tomorrow import (U, Kit, at_twenty, build, departures, due_at,
                            from_55, install, kits, pair, pile, play, steps)


class TableTests(unittest.TestCase):
    def test_no_installed_table(self):
        tables = {}
        for opening in (U, U[::-1], (21, 34), (34, 21)):
            current = opening
            for _ in range(128):
                result, = arrive(current, tables, split=True)
                self.assertEqual(result, move(current))
                self.assertEqual(tables, {})
                current = result

    def test_last_table_and_the_gift(self):
        for e, y in [(5, 3), (8, 5), (55, 34), (165, 99)]:
            a, b = (e-y, y), (y, e-y)
            for first, second in [(a, b), (b, a)]:
                tables = {e: None}
                source = departures(tables, first, second)
                for _ in range(50):
                    self.assertEqual(next(source), (y, e))
                    self.assertEqual(tables, {e: None})
            tables = {e: None}
            self.assertFalse(arrive(a, tables, split=True))
            self.assertEqual(arrive(a, tables, split=True), ((3*e, e+2*y),))
            self.assertFalse(tables)

    def test_the_departures_of_55(self):
        tables = {55: None}
        stock = islice(departures(tables, (21, 34), (34, 21)), 551)
        parts = from_55(stock)
        self.assertEqual(list(stock), [(34, 55)])
        self.assertEqual(parts, ((15125, 15125), (6050, 9075), (9075, 6050)))
        child = install(tables, parts)
        self.assertEqual(next(child), pile(U, 55**2))
        self.assertEqual(build(child)[0], pile((165, 165), 55**2))

    def test_twelve_separate_leaves_and_no_prepared_table(self):
        stock = repeat(U, 12)
        parts = build(stock)
        self.assertEqual(parts, ((165, 165), (66, 99), (99, 66)))
        self.assertEqual(list(stock), [])
        tables = {}
        workers = []
        scale = 1
        for _ in range(12):
            scale *= 33
            workers.append((scale, install(tables, parts)))
            for size, source in workers:
                self.assertEqual(next(source), pile(U, size))
            self.assertEqual(tables, {5*s: None for s, _ in workers})
            parts = build(workers[-1][1])
            self.assertEqual(parts, tuple(pile(p, scale) for p in
                                          ((165, 165), (66, 99), (99, 66))))

    def test_first_and_cheapest_through_165(self):
        menu = list(kits(165))
        self.assertEqual(len(menu), 839)
        self.assertEqual(menu[0], Kit(58, 28, 10, 6, 4))
        self.assertEqual([k for k in menu if k.cost <= 12], [Kit(165, 66, 5, 3, 4)])
        for k in menu:
            e, x = k.address, k.smaller
            self.assertEqual(next(departures({e: None}, (x, e-x), (e-x, x))), (e-x, e))

    def test_old_travellers_miss_the_new_tables(self):
        # Verify an entire period of the consecutive-residue pair.
        for modulus, rank, period in [(3, 4, 8), (11, 10, 10), (41, 20, 40)]:
            a, b = 0, 1
            zeros = []
            for j in range(1, 200):
                a, b = b, (a+b) % modulus
                if a == 0:
                    zeros.append(j)
                if (a, b) == (0, 1):
                    break
            self.assertEqual((a, b), (0, 1))
            self.assertEqual(j, period)
            self.assertEqual(zeros, list(range(rank, j+1, rank)))


class LateReadingTests(unittest.TestCase):
    def setUp(self):
        stock = repeat(U, 6)
        self.a, self.b = pair(stock)
        self.assertEqual(list(stock), [])
        self.assertEqual((self.a, self.b), ((131, 110), (3, 5)))
        self.left = steps(self.a, 6)
        self.right = steps(self.b, 13)

    def test_one_choice_in_the_deal(self):
        a = list(islice(play(self.a, self.b), 256))
        b = list(islice(play(self.b, self.a), 256))
        self.assertEqual([i for i, (x, y) in enumerate(zip(a, b), 1)
                          if x[0] != y[0]], [21, 23])
        self.assertEqual(a[18][1:], (self.left, self.right))
        self.assertEqual(b[18][1:], (self.right, self.left))
        self.assertEqual(a[19], (4181, (2583, 4181), (2584, 1597)))
        self.assertEqual(b[19], (4181, (2584, 4181), (2583, 1598)))
        for deal, writer, first_lead in [(a, self.left, 21), (b, self.right, 20)]:
            self.assertEqual(read_addition(deal[19][0], deal[20][0]), writer[::-1])
            first = next(j for j, (_, top, bottom) in enumerate(deal[18:], 19)
                         if all(x > y for x, y in zip(top, bottom)))
            self.assertEqual(first, first_lead)
        self.assertEqual(a[22][1:], b[22][1:][::-1])

    def test_compare_after_each_word(self):
        a = list(islice(play(self.a, self.b, finish_left=False), 256))
        b = list(islice(play(self.b, self.a, finish_left=False), 256))
        self.assertEqual([x[0] for x in a], [x[0] for x in b])
        self.assertEqual(a[19][0], 4181)
        self.assertEqual(a[20][0], 4181)
        self.assertIsNone(read_addition(a[19][0], a[20][0]))
        self.assertEqual(a[20][1:], b[20][1:][::-1])

    def test_all_orders_up_to_the_common_word(self):
        a = list(islice(replies(self.a), 6))
        b = list(islice(replies(self.b), 13))
        self.assertTrue(set(a).isdisjoint(b))
        self.assertNotIn(4181, a+b)
        n = 0
        for positions in combinations(range(19), 6):
            first, second = self.a, self.b
            for j in range(19):
                if j in positions:
                    first = move(first)
                else:
                    second = move(second)
            self.assertEqual((first, second), ((2583, 1598), (2584, 1597)))
            self.assertEqual(sum(first), sum(second))
            n += 1
        self.assertEqual(n, 27132)

    def test_speak_again_or_erase_the_order(self):
        ends = []
        a, b = self.left, self.right
        for writer, other, answer in [(a, b, 6764), (b, a, 6765)]:
            moved = move(writer)
            self.assertEqual(moved[1], 4181)
            self.assertEqual(max(move(moved)), answer)
            self.assertEqual(read_addition(4181, answer), writer[::-1])
            self.assertEqual(max(move(other)), 4181)
            self.assertIsNone(read_addition(4181, max(move(other))))
            ends.append(sorted((moved, move(other))))
        self.assertEqual(ends[0], ends[1])

    def test_the_order_of_the_joins_matters(self):
        partner = steps(U[::-1], 14)
        self.assertEqual(partner, (4181, 2584))
        a, b = self.left, self.right
        for writer, spare, middle, reply in [(a, b, (6764, 6765), 17710),
                                              (b, a, (6765, 6765), 17711)]:
            word, hidden, final, answer = at_twenty(writer, spare, partner)
            self.assertEqual((word, hidden, answer), (4181, middle, reply))
            self.assertEqual(read_right_join(word, answer, partner), hidden[0] == hidden[1])
            same, different, state, again = at_twenty(writer, spare, partner, partner_first=False)
            self.assertNotEqual(*different)
            self.assertEqual((same, state, again), (word, final, answer))

    def test_the_listener_can_also_use_two_ordinary_openings(self):
        partner = steps(join(steps(U, 9), steps(U, 10)), 3)
        self.assertEqual(partner, (4037, 2440))
        for i, j, hidden, answer in [(self.left, self.right, (6620, 6621), 17422),
                                     (self.right, self.left, (6621, 6621), 17423)]:
            word, middle, _, reply = at_twenty(i, j, partner)
            self.assertEqual((middle, reply), (hidden, answer))
            self.assertEqual(read_right_join(word, reply, partner), reply == 17423)

    def test_any_appointment_from_two_through_200(self):
        for n in range(2, 201):
            (a, k), (b, l) = due_at(n)
            self.assertEqual(k+l+1, n)
            p, q = steps(a, k), steps(b, l)
            self.assertEqual(sum(p), sum(q))
            self.assertEqual(abs(max(p)-max(q)), 1)
            self.assertGreater(p[0], p[1])
            self.assertGreater(q[0], q[1])
            first = list(islice(play(a, b), n+5))
            second = list(islice(play(b, a), n+5))
            self.assertEqual(first[n-2][1:], (p, q))
            self.assertEqual(second[n-2][1:], (q, p))
            self.assertEqual([j for j, (x, y) in enumerate(zip(first, second), 1)
                              if x[0] != y[0]], [n+1, n+3])
            self.assertEqual(read_addition(first[n-1][0], first[n][0]), p[::-1])
            self.assertEqual(read_addition(second[n-1][0], second[n][0]), q[::-1])
            for writer, other in [(p, q), (q, p)]:
                moved = move(writer)
                word = max(moved)
                self.assertEqual(read_addition(word, max(move(moved))), tuple(sorted(writer)))
                self.assertIsNone(read_addition(word, max(move(other))))
                reply = max(move(join(moved, other)))
                self.assertEqual(read_addition(word, reply, together=True), tuple(sorted(writer)))

    def test_impossible_replies(self):
        for word, answer in [(0, 0), (5, 7), (10, 15), (8, 16), (8, 20)]:
            with self.assertRaises(ValueError):
                read_addition(word, answer)
