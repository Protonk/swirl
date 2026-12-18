from itertools import product
from unittest import TestCase

from growth.callers import ready
from growth.clearance import Ring, film, places, view
from growth.vacancies import count_orders, differences, incoming, opening, readings


class VacancyTests(TestCase):
    def test_same_journal_even_with_ticks(self):
        a, b = opening('1101010'), opening('1100010')
        p, q = tuple(map(int, '0654321')), tuple(map(int, '0623541'))
        films = []
        for row, order in ((a, p), (b, q)):
            rows = list(film(Ring(row.bits), order*2))
            self.assertEqual(rows[-1], rows[0])
            films.append([view(w, 0) for w in rows])
            self.assertEqual(list(readings(row, order*6, 0)), [(1, None), (0, None)]*3)
        self.assertEqual(films[0], films[1])
        self.assertEqual(incoming(a, 0), (0,))
        self.assertEqual(incoming(b, 0), (0, 2, 3))
        self.assertEqual(count_orders(a, 6), 1)
        self.assertEqual(count_orders(b, 2), 11923)
        self.assertEqual(count_orders(b, 6), 83572893013555)

    def test_every_ink_and_every_switch(self):
        q = tuple(map(int, '0623541'))
        for ink in product((0, 1), repeat=3):
            row = opening('1100010', ink)
            self.assertEqual(count_orders(row, 6), 83572893013555)
            for i in range(7):
                seen = [answer for _, answer in readings(row, q*3, i)]
                self.assertIsNone(seen[0])
                self.assertEqual(True in seen, ink not in ((1, 0, 0), (0, 1, 1)))

    def test_every_moving_ring_through_seven(self):
        for n in range(3, 8):
            for bits in map(''.join, product('01', repeat=n)):
                if len(set(places(bits))) < 2:
                    continue
                gaps = places(bits).count(0)
                # A single distinguished discrepancy in each possible position.
                for j in range(gaps):
                    ink = [int(bits[i]) for i in incoming(opening(bits), 0)]
                    ink[j] ^= 1
                    row = opening(bits, ink)
                    self.assertGreater(count_orders(row, 2), 0)
                    for i in range(n):
                        if ready(bits, i):
                            after = row.copy(i)
                            for k in range(n):
                                word = differences(row, k)
                                self.assertEqual(differences(after, k),
                                                 word[1:]+word[:1] if k == i else word)

    def test_condition_for_a_copy_is_unchanged(self):
        for bits in ('0101', '111', '01', 'xx1'):
            with self.assertRaises(ValueError):
                opening(bits)
        with self.assertRaises(ValueError):
            opening('110', (1, 1))
        with self.assertRaises(ValueError):
            opening('110').copy(1)
