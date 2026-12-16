from random import Random
from unittest import TestCase

from growth.calendars import check_wall, listen, side_street, wager
from growth.chronology import openings
from growth.street import shortages, street, switches
from swirl.dido import anna_date, corrected_date, echo_date


class CalendarTests(TestCase):
    def test_wall_without_a_sister(self):
        for _, phase in openings():
            dates = [t for t, _ in shortages(phase, 240, 18000)]
            self.assertEqual(echo_date(t-dates[4] for t in dates[4:]), dates[4])
        self.assertEqual(check_wall(1, 240), 1408)
        self.assertEqual(check_wall(5001, 120), 720)
        self.assertEqual(check_wall(5300, 120), 808)

    def test_read_only_what_was_heard(self):
        self.assertIsNone(echo_date([0, 8, 12, 16, 24]))
        for dates in ([4], [0, 2], [0, 8, 8], [0, 12, 4]):
            with self.assertRaises(ValueError):
                echo_date(dates)
        with self.assertRaises(ValueError):
            echo_date([0], site=120, restored=True)
        with self.assertRaises(ValueError):
            anna_date(471)

    def test_two_calibrations_on_the_same_report(self):
        # First calls of the nine bursts on 1110 with Anna's letter returned.
        starts = [0, 972, 4044, 5080, 7992, 9152, 12072, 13232, 16164]
        self.assertIsNone(echo_date(starts[:-1], restored=True))
        self.assertEqual(echo_date(starts, restored=True), 1424)
        self.assertEqual(echo_date(starts), 1456)

    def test_correction_uses_the_signed_difference(self):
        # 1100, with an exchange at 100 or 99 on knock 800. The longer
        # --repair runs obtain both inputs from Room on all 16 openings.
        self.assertEqual(corrected_date(1420, 1424), 1416)
        self.assertEqual(corrected_date(1412, 1408), 1416)
        # Exchange at 100 delayed until 1450. The correction now misses.
        self.assertEqual(corrected_date(1416, 1424), 1408)

    def test_a_sisters_prediction_and_an_empty_appointment(self):
        def try_anna(seed, delay):
            rng = Random(seed)
            phase = switches({j: rng.randrange(2) for j in range(50, 220)})
            return listen(street(phase), 1940, keep=delay)

        held_out = try_anna(314159, 524)
        self.assertEqual(held_out.waking, 1432)
        self.assertEqual(held_out.before[5], (472, 1))
        self.assertEqual(anna_date(472), held_out.waking)
        with self.assertRaises(ValueError):
            held_out.dates()
        self.assertEqual(try_anna(314159, 520).before[5][0], 476)
        collision = try_anna(759, 524)
        self.assertEqual(collision.waking, 1680)
        self.assertEqual(collision.before[4:6], ((24, 0), (32, 1)))
        self.assertEqual(anna_date(32), 1652)

    def test_side_street_leaves_every_letter_in_play(self):
        room = street(switches())
        side_street(room)
        letters = set(room.mail)
        r = listen(room, 1940)
        self.assertEqual(set(room.mail), letters)
        self.assertEqual(len(set(room.mail.values())), 340)
        self.assertEqual(r.before[5], (504, 1))
        self.assertEqual(r.waking, anna_date(504))

    def test_same_guests_up_to_one_renaming(self):
        x, y, renamed, first = wager()
        self.assertEqual((x.waking, y.waking), (1416, 1424))
        self.assertEqual(x.before, y.before)
        self.assertEqual(x.after, (0, 8, 12, 16, 24))
        self.assertEqual(anna_date(x.before[5][0]), y.waking)
        self.assertEqual(renamed, 255)
        self.assertEqual(first, (24, (117, None), (121, None)))
