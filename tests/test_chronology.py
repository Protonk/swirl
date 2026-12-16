from collections import Counter
from unittest import TestCase

from growth.chronology import (
    HORIZON, appointments, check_room, check_two_dates, extend,
    last_separation, openings, watch,
)
from growth.street import shortages, switches, vacancies
from swirl.dido import street_age


class LateArrivalTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.trials = {key: watch(phase, key) for key, phase in openings()}

    def test_two_films_and_one_missing_interval(self):
        check_two_dates()
        for bit in (0, 1):
            phase = switches({100: bit})
            for site, first, second in ((40, 224, 256), (240, 1384 + 8*bit, 1416 + 8*bit)):
                far = next(shortages(phase, site + 2, 1500))[0]
                near = next(t for t, _ in shortages(phase, site, 1500) if t > far + 4)
                self.assertEqual((far, near), (first, second))
                self.assertEqual(near - far, 32)

    def test_earliest_and_last_separations(self):
        rows = list(self.trials.values())
        self.assertEqual(Counter(r.waking for r in rows),
                         {1416: 1, 1424: 4, 1432: 6, 1440: 4, 1448: 1})
        self.assertEqual(len({r.calls for r in rows}), 9)
        self.assertEqual(len({r.calls[:3876//4] for r in rows}), 1)
        self.assertEqual(len({r.calls[3876//4] for r in rows}), 2)
        self.assertEqual(last_separation(rows)[0], 16412)
        a, b = self.trials["1000"], self.trials["1001"]
        self.assertNotEqual(a.waking, b.waking)
        self.assertEqual(a.calls[:16412//4], b.calls[:16412//4])
        self.assertEqual((a.calls[16412//4], b.calls[16412//4]), (1, 2))

    def test_no_timestamps_needed(self):
        for bits, row in self.trials.items():
            self.assertNotIn(0, row.calls)
            even = (bits[0] == '0') + (bits[2] == '1')
            odd = (bits[1] == '0') + (bits[3] == '1')
            self.assertEqual(row.waking, 1416 + 8*(even + odd))
            r, s = appointments(row.calls)
            self.assertEqual((r, s), (3876 + 16*even, 16396 + 16*(odd - even)))
            self.assertEqual((r//4 % 2, s//4 % 2), (1, 1))
            self.assertLessEqual(s, HORIZON)
            self.assertIsNone(street_age(row.calls[:s//4]))
            self.assertEqual(street_age(iter(row.calls)), row.waking)
        for bad in ([2], [1, 0], [1, 3]):
            with self.assertRaises(ValueError):
                street_age(bad)

    def test_the_street_can_go_on(self):
        for key, phase in openings():
            long = extend(phase, 360)
            row = watch(long, key, 504)
            self.assertEqual(row.waking, self.trials[key].waking)
            self.assertEqual([(4*n, c) for n, c in enumerate(row.calls) if c < 2],
                             [(0, 1), (8, 1), (12, 1), (16, 1), (24, 1)])
            # Every visit on the extension advances one corner. This
            # checks the two starting dates for the induction in WHEN.md.
            visits = []
            for t, empty in vacancies(long):
                if t > row.waking + 504:
                    break
                for s in empty:
                    j = s + (s + t//2) % 2
                    if j >= 330:
                        visits.append((t - row.waking, j))
            self.assertEqual(sorted(visits), sorted((n, 330 + (n-start)//2)
                             for start in (464, 500) for n in range(start, 505, 2)))

    def test_reference_post_on_both_sides_of_the_first_dispute(self):
        for bit in (0, 1):
            check_room(switches({100: bit}), 560)
