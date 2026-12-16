"""The examiner can read the whole post. The watch sees a local coincidence."""

from fractions import Fraction as Q
from unittest import TestCase

from growth.peg import DIDO, MOVED, Stop, repeat_interval
from growth.turn import Pond
from growth.watch import DELAY, MODES, PULSE, census, chase, delayed, plant, rehearsal, run


SPAN = Q(9, 8)


class WatchTests(TestCase):
    def test_two_different_itineraries_keep_the_appointment(self):
        r = rehearsal("live")
        self.assertEqual(r.outward, ((3, 0), (3, 1), (3, 2), (3, 3), (3, 0), (3, 1)))
        self.assertEqual(r.reply, ((3, 0), (2, 3), (2, 0), (2, 1), (2, 2), (3, 1)))
        self.assertEqual(r.partial, SPAN/PULSE**11)
        self.assertTrue(1 < r.partial < PULSE**2)
        self.assertEqual(r.duration, SPAN)
        for door in (DIDO, MOVED):
            self.assertEqual(plant(door, r), (repeat_interval(door), True, None))

    def test_early_contact_and_repair(self):
        for mode in ("fresh", "undo"):
            early = rehearsal(mode)
            self.assertEqual(early.duration, SPAN/PULSE**10)
            self.assertEqual(len(early.reply), 2)
            self.assertEqual(plant(DIDO, early).mistake, Stop(4, "post", "keep"))
            r = rehearsal(mode, penny="company")
            self.assertEqual(r.contacts, 2)
            self.assertEqual(r.reply, r.outward if mode == "fresh" else r.outward[::-1])
            self.assertEqual(r.duration, SPAN)
            self.assertTrue(plant(DIDO, r).verified)

    def test_one_mark_for_two_distinct_intervals(self):
        short = SPAN/PULSE**10
        a, b = (run(t, "fresh") for t in (short, SPAN))
        self.assertNotEqual(a.outward, b.outward)
        self.assertEqual((a.outward[-1], a.partial), (b.outward[-1], b.partial))
        self.assertEqual((a.duration, b.duration), (short, short))
        for cut in (short, SPAN):
            self.assertEqual(run(cut, "fresh", penny="home").duration, cut)

    def test_the_entrance_has_a_past(self):
        # One uniform pulse per knock, reflecting opening. The fresh copy
        # reaches the right stop once. The return to the origin is ambiguous.
        def read(mode):
            return run(PULSE**9, mode, seal=1, crossed=False, rate=lambda _: PULSE)
        fresh, undo = read("fresh"), read("undo")
        self.assertEqual(fresh.duration, PULSE**9)
        self.assertEqual(undo.duration, PULSE**3)
        self.assertEqual(undo.outward[0], undo.outward[6])
        self.assertEqual(undo.reply, undo.outward[:5:-1])

    def test_cut_inside_a_dwell(self):
        for mode in MODES:
            opts = dict(penny=None if mode == "live" else "company")
            x, y = SPAN, SPAN*DELAY
            self.assertTrue(PULSE**11 < x < y < PULSE**13)
            exact = [run(t, mode, **opts) for t in (x, y)]
            self.assertEqual([r.duration for r in exact], [x, y])
            clipped = [run(t, mode, retain=False, **opts) for t in (x, y)]
            self.assertEqual([r.duration for r in clipped], [PULSE**11]*2)
            for r in clipped:
                self.assertEqual((r.outward, r.reply), (exact[0].outward, exact[0].reply))
            self.assertEqual(plant(DIDO, clipped[0]).mistake, Stop(38, "post", "keep"))
        # Cutting at the boundary commits the knock and leaves no partial wait.
        edge = run(PULSE**11, "live")
        self.assertEqual((len(edge.outward), edge.partial), (6, 1))

    def test_one_pause_can_hide_another(self):
        early = Stop(14203, "post", "keep")
        late = Stop(12873, "keep", "post")
        clean, slow = rehearsal("live"), rehearsal("live", rate=delayed)
        self.assertEqual((clean.outward, clean.reply), (slow.outward, slow.reply))
        self.assertEqual(slow.duration, SPAN*DELAY)
        for drive, reading, wait, error in (
                ("time", clean, DELAY, early), ("time", slow, 1, late),
                ("time", slow, DELAY, None), ("travel", clean, DELAY, None),
                ("travel", slow, DELAY, late)):
            p = plant(DIDO, reading, wait=wait, drive=drive)
            self.assertEqual((p.verified, p.mistake), (error is None, error))
        self.assertEqual(plant(DIDO, clean, wait=2).peg, DIDO)

    def test_prove_silence_with_full_arrays(self):
        # Check all three silent clocks with a separate reading of company.
        for crossed, seal, period, visits in ((True, 4, 2088, 105),
                                              (False, 7, 4848, 162),
                                              (True, 7, 4848, 196)):
            r = rehearsal("live", penny="company", crossed=crossed, seal=seal)
            self.assertEqual((r.outcome, len(r.reply)-1, r.contacts), ("cycle", period, visits))
            self.assertIsNone(plant(DIDO, r))
            p = Pond(crossed)
            home = p.positions()[seal]
            mask = 1 << (seal-1)
            mark = 0
            for _ in range(5):
                p.step()
                mark ^= p.frame().meetings & mask
            self.assertEqual(mark, mask)
            slot = p.positions()[seal]
            self.assertEqual(p.letters[home], 0)
            p.letters[home], p.letters[slot] = seal, 0
            before = p.routes[:], p.letters[:]
            hits = face = 0
            for _ in range(period):
                if p.letters[slot] == seal:
                    hits += 1
                    self.assertNotEqual(face, mark)
                p.step()
                face ^= p.frame().meetings & mask
            self.assertEqual((hits, face), (visits, 0))
            self.assertEqual((p.routes, p.letters), before)

    def test_cutoff_is_not_a_cycle_and_an_occupied_start_stays_occupied(self):
        short = rehearsal("live", penny="company", limit=2087)
        busy = rehearsal("live", seal=2)
        self.assertEqual((short.outcome, busy.outcome), ("limit", "occupied"))
        for r in (short, busy):
            self.assertIsNone(r.duration)
        with self.assertRaises(ValueError):
            run(SPAN, "undo", rate=lambda _: 1)
        with self.assertRaises(ValueError):
            run(1.125, "fresh")

    def test_both_openings_and_every_seal(self):
        for mode in ("fresh", "undo", "chase"):
            self.assertEqual(census(mode, None), {"exact": 5, "wrong": 9})
            n = 6 if mode == "chase" else 8
            self.assertEqual(census(mode, "company"), {"exact": n, "wrong": 14-n})
            self.assertEqual(census(mode, "home"), {"exact": 14})
        self.assertEqual(census("live", None), {"exact": 5, "wrong": 8, "occupied": 1})
        self.assertEqual(census("live", "company"),
                         {"exact": 2, "wrong": 8, "cycle": 3, "occupied": 1})
        self.assertEqual(census("live", "home"), {"exact": 10, "wrong": 3, "occupied": 1})

    def test_a_running_hand_can_be_caught_twice(self):
        early = chase(SPAN)
        self.assertEqual(early.duration, SPAN/PULSE**10)
        self.assertEqual(plant(DIDO, early).mistake, Stop(4, "post", "keep"))
        for cut in (SPAN, SPAN*DELAY):
            c = chase(cut, penny="company")
            self.assertEqual(c.matches, (
                (6, 2, (3, 2), (True, False), cut/PULSE**10),
                (9, 9, (2, 3), (False, False), cut)))
        # The homeward flip on the boundary is already visible at contact.
        self.assertEqual(chase(PULSE**10, penny="home").matches, (
            (4, 0, (3, 0), (True, False), 1),
            (8, 8, (3, 0), (False, False), PULSE**10)))

    def test_range_of_the_home_penny(self):
        # Independent certificate for every real cut below 20 pulses.
        # Collect slot entrances before 40 directly from the pond. For a
        # repeat at u < t, the earliest cut spoiling the chase is t-u/2.
        least = []
        for crossed in (False, True):
            for seal in range(1, 8):
                p = Pond(crossed)
                home = slot = p.positions()[seal]
                t = flips = 0
                previous = {}
                while t < 40:
                    key = (slot, flips % 2)
                    if key in previous:
                        # Only the latest repeat can minimize 2t-u.
                        least.append(2*t-previous[key])
                    previous[key] = t
                    t += p.place[slot][1]+1
                    p.step()
                    slot = p.positions()[seal]
                    flips += (slot == home)
        self.assertEqual(min(least), 40)
        for cut, expected in ((PULSE**20/DELAY, PULSE**20/DELAY),
                              (PULSE**20, 1), (PULSE**20*DELAY, DELAY)):
            for mode in ("fresh", "undo"):
                self.assertEqual(run(cut, mode, penny="home").duration, expected)
            self.assertEqual(chase(cut, penny="home").duration, expected)
