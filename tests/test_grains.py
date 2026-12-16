"""Compare exact motion with the word construction and the repair prices."""

import unittest
from itertools import product

from swirl.grains import chain, first_loss, moved, penny_contacts, row_starts, settings
from swirl.grains import sample_contacts, sample_settings


class GrainTests(unittest.TestCase):
    def test_all_starts_with_at_most_twelve_bits(self):
        for ticks in range(1, 5):
            marks = range(1 << ticks)
            for size in range(1, 7):
                if ticks * size > 12:
                    continue
                ring = chain(size, closed=True)
                survivors = {start for start in product(marks, repeat=size)
                             if first_loss(ring, start, ticks) is None}
                expected = set()
                line = chain(size)
                for pushes in product((0, 1), repeat=ticks):
                    prepared = row_starts(size, pushes)
                    if size % 2 == 0:
                        expected.add(prepared)
                    fits = [start for start in product(marks, repeat=size)
                            if first_loss(line, start, ticks, pushes) is None]
                    self.assertEqual(fits, [prepared])
                    changed = pushes[:-1] + (1 - pushes[-1],)
                    self.assertEqual(moved(prepared, row_starts(size, changed)), size)
                    self.assertEqual(first_loss(line, prepared, ticks, changed), (ticks, (0,)))
                self.assertEqual(survivors, expected)

    def test_three_minute_replay(self):
        self.assertEqual(row_starts(5, (0, 1, 0)), (2, 5, 2, 5, 2))
        self.assertEqual(row_starts(5, (0, 1, 1)), (3, 4, 3, 4, 3))


class PennyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tables = []
        for changed in (False, True):
            films = list(settings(penny_contacts(changed)))
            cls.tables.append({s[0:6:2]: s for s in films})
            if len(films) != 8:
                raise AssertionError("expected eight surviving slices")

    def test_prices_over_every_single_knock_setting(self):
        for changed, prices in enumerate(((16, 18, 14, 5), (16, 18, 14, 16))):
            films = self.tables[changed]
            self.assertEqual(set(films), set(product((0, 1), repeat=3)))
            before = films[0, 1, 0]
            for (p, x, y), film in films.items():
                self.assertEqual(len(film), 19)
                self.assertIsNone(first_loss(penny_contacts(changed), film, 1))
                self.assertEqual(film[8], p if changed else p * (1 - x*y))
                if p:
                    self.assertEqual(moved(before, film), prices[2*x + y])

    def test_the_same_film_and_one_decisive_intervention(self):
        def marks(table, last):
            first, second = table[0, 1, 0], table[1, 0, 1]
            return tuple(4*a + 2*b + c for a, b, c in zip(first, second, table[last]))

        before = marks(self.tables[0], (0, 1, 0))
        self.assertEqual(before, marks(self.tables[1], (0, 1, 0)))
        for changed in (False, True):
            self.assertIsNone(first_loss(penny_contacts(changed), before, 3))
        try_five = marks(self.tables[0], (1, 1, 1))
        self.assertEqual(moved(before, try_five), 5)
        self.assertIsNone(first_loss(penny_contacts(), try_five, 3))
        self.assertEqual(first_loss(penny_contacts(True), try_five, 3), (3, (6,)))

    def test_a_changed_mark_can_cost_more_than_one_bit(self):
        # One changed column gives identical minimum prices under two tariffs.
        # Ask for the same change at BOTH ends of 010 to tell them apart.
        for changed, price in enumerate((5, 14)):
            table = self.tables[changed]

            def marks(columns):
                return tuple(4*a + 2*b + c for a, b, c in zip(*columns))

            side, middle = table[0, 1, 0], table[1, 0, 1]
            start = marks((side, middle, side))
            offers = {3: [], 7: []}
            for columns in product(table.values(), repeat=3):
                end = marks(columns)
                if end[0] in offers:
                    self.assertIsNone(first_loss(penny_contacts(changed), end, 3))
                    digits = sum(bin(a ^ b).count("1") for a, b in zip(start, end))
                    offers[end[0]].append((moved(start, end), digits))
            for word, count in ((3, 1), (7, 2)):
                best_marks, best_digits = map(min, zip(*offers[word]))
                self.assertEqual((best_marks, best_digits), (price, count*price))

    def test_fixed_wiring_including_attempts_to_rewrite_the_question(self):
        wires, w = sample_contacts()
        self.assertEqual(len(wires), 269)
        films = list(sample_settings(wires))
        self.assertEqual(len({s[0:14:2] for s in films}), 128)
        for s in films:
            self.assertIsNone(first_loss(wires, s, 1))
            p, x, y = s[0:6:2]
            self.assertEqual(s[w], p * (1 - s[6:14:2][2*x + y]))
        # Compare each starting film with every requested ending, even those
        # where some or all of the four description bits have changed.
        for before in films:
            if before[0]:
                continue
            table = before[6:14:2]
            orders = [(moved(before, s), s) for s in films if s[0]]
            best = min(cost for cost, _ in orders)
            self.assertEqual(best <= 26, any(table))
            for cost, after in orders:
                if cost == best:
                    self.assertEqual(after[6:14:2], table)
                    self.assertEqual(after[w], int(not any(table)))
