"""The penny, the two wires, and the picture received at the other end."""

from collections import Counter
from unittest import TestCase

from swirl.dido import TURN_GATE, turn_penny
from growth.exposures import controls, fresh
from growth.packets import packet_blocks
from growth.reunion import (BITS, MODES, audit, calendar, deliveries, dispatched, gates,
                             messages, observe, pairs, pixel, reports, scores, trials)


class MeetingTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = fresh(packet_blocks()[1])

    def test_two_knocks_of_storage(self):
        for f in range(4):
            for hits in self.rows.values():
                original = list(deliveries(hits, f, "apart"))
                carried = list(deliveries(hits, f, "carry"))
                self.assertEqual(len(carried), 258)
                self.assertEqual([r[1:] for r in original], [r[1:] for r in carried])
                self.assertEqual(carried[-1][0], 520+f)
                for delivery, date, who, bit in carried:
                    self.assertEqual(delivery % 4, f)
                    self.assertEqual(delivery-date, 2 if who == "Dido" else 0)
        here = self.rows[650, 0, -2]
        self.assertEqual([(t, d) for t, d, _, lit in deliveries(here, 0, "carry") if lit],
                         [(12, 10), (12, 12)])
        self.assertEqual([(t, d) for t, d, _, lit in deliveries(here, 0, "restamp") if lit],
                         [(12, 12), (12, 12)])

    def test_shortest_period_and_inverse(self):
        self.assertEqual(list(gates(self.rows)), [[]]*11+[[TURN_GATE]])
        for phase in range(4):
            counts = Counter()
            for a, d, truth in trials(self.rows, phase):
                dates = sorted(a+d)
                counts[sum(TURN_GATE[t % 12] for t in dates)] += 1
                for face in (False, True):
                    end = turn_penny(dates, heads=face)
                    self.assertEqual(end != face, truth)
                    self.assertEqual(turn_penny(reversed(dates), heads=end), face)
            self.assertEqual(counts, {0: 128, 1: 5, 3: 1, 35: 2})
        with self.assertRaises(ValueError):
            turn_penny([5])
        with self.assertRaises(ValueError):
            turn_penny([], gate=())

    def test_identical_flashes_cancel(self):
        self.assertEqual([scores(self.rows, m) for m in MODES],
                         [[0]*4, [0]*4, [5, 0, 0, 5], [8]*4])
        for phase in range(4):
            for a, d, _ in trials(self.rows, phase, "together"):
                self.assertEqual(a, d)
        self.assertEqual(scores(controls(self.rows)[1], "apart"), [9, 6, 9, 6])

    def test_two_messages_attain_the_branching_bound(self):
        for f, widths in enumerate(((2, 1), (1, 2), (1, 2), (2, 1))):
            test = list(trials(self.rows, f))
            self.assertEqual(tuple(messages(test, i) for i in (0, 1)), widths)
            self.assertEqual(tuple(messages(test, i, True) for i in (0, 1)), (1, 1))


class PortraitTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sky = observe()
        cls.rows = reports(cls.sky)
        cls.counts = pairs(cls.rows)

    def test_reassemble_by_address(self):
        self.assertEqual(len(self.sky), 16499)
        self.assertEqual([sum(len(r[i]) for r in self.rows.values()) for i in (0, 1)],
                         [28180, 28153])
        self.assertEqual(sum(bool(a and d) for a, d in self.rows.values()), 1218)
        exchanged = reports(self.sky, exchange=True)
        for i in (0, 1):
            self.assertEqual(Counter(v[i] for v in self.rows.values()),
                             Counter(v[i] for v in exchanged.values()))
        for p in exchanged:
            self.assertEqual(len(exchanged[p][1]), len(self.rows[p][1]))
        def census(counts):
            return (sum(counts.values()), len(counts),
                    sum(n for (a, d), n in counts.items() if 172 < abs(a-d) < 344),
                    sum(n for (a, d), n in counts.items() if abs(a-d) == 258))
        self.assertEqual(census(self.counts), (26997, 3639, 175, 5))
        self.assertEqual(census(pairs(exchanged)), (26997, 6630, 1044, 18))
        self.assertEqual(census(pairs(reports(self.sky, "together"))), (28180, 129, 0, 0))

    def test_a_deadline_preserves_rank(self):
        for m, expected in (("apart", [0, 18111, 26906, 26906]),
                            ("carry", [11215, 11215, 26901, 26906])):
            self.assertEqual([sum(pairs(self.rows, m, w).values()) for w in (0, 2, 258, 260)],
                             expected)
        lost = pairs(self.rows, "apart", 258)-pairs(self.rows, "carry", 258)
        self.assertEqual(lost, {(s, s+258): 1 for s in (34, 238, 242, 246, 250)})
        self.assertEqual(lost, pairs(self.rows, "carry", 260)-pairs(self.rows, "carry", 258))
        self.assertEqual(reports(self.sky, "carry"), self.rows)
        self.assertEqual(self.rows[145, 0, 3][0][0], 42)
        self.assertEqual(self.rows[145, 0, 3][1][0], 508)

    def test_calendar_and_repair(self):
        self.assertEqual(len(list(calendar())), 129**2)
        self.assertEqual(audit(self.counts, 516, 12), (3635, 26992, 16512, 40))
        self.assertEqual(audit(self.counts, 516, 16), (3635, 26992, 16512, 40))
        self.assertEqual(audit(self.counts, 517, 12), (3637, 26992, 16504, 15))
        self.assertEqual(audit(self.counts, 517, 14), (3639, 26994, 16540, 3))
        self.assertEqual(audit(self.counts, 517, 15), (3639, 26997, 16639, 0))
        self.assertEqual(audit(self.counts, 517, 16), (3639, 26997, 16641, 0))
        self.assertEqual(pixel((186, 444), 517, 15), pixel((446, 188), 517, 15))
        self.assertEqual(audit(pairs(reports(self.sky, "restamp")), 516, 12, "restamp")[1],
                         11215)

    def test_the_arrival_clock_and_one_bit(self):
        self.assertEqual(audit(self.counts, 516, 12, timed=True), (3635, 26997, 16641, 0))
        self.assertEqual(audit(self.counts, 516, 12, "carry", timed=True),
                         (3635, 26992, 16513, 5))
        diameters = [p for p in calendar() if abs(p[0]-p[1]) == 258]
        self.assertEqual(len(diameters), 129)
        self.assertEqual(len({dispatched(p, "apart") for p in diameters}), 129)
        self.assertEqual(len({dispatched(p, "carry") for p in diameters}), 65)
        self.assertEqual({p for p in diameters if dispatched(p, "carry") == 504},
                         {(238, 496), (498, 240)})
        self.assertEqual(len({(dispatched(p, "carry"), p[0] < p[1]+2)
                              for p in diameters}), 129)

    def test_true_half_cells_go_up(self):
        for bits in BITS:
            for a in (86, 430):
                for d in (86, 430):
                    self.assertEqual(pixel((a, d), 516, bits)[1], 1-(1 << (bits-2)))
