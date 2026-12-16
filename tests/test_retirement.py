"""Replay the succession experiment and test the observer on undated clips."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from itertools import islice, product
import json
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory
from unittest import TestCase

from swirl.dido import door_bounds
from growth.returns import DIDO, MOVED, appointments, pennies
from reports.flight import flight, play

HERE = flight.ROOT / "reports/retirement-01"
deal = runpy.run_path(str(HERE/"deal.py"))
bench = runpy.run_path(str(HERE/"bench.py"))


def orders(y, count):
    return [q for q, *_ in islice(pennies(appointments(y)), count)]


class Retirements(TestCase):
    def test_alternative_dealers(self):
        # A deck is given by its first colour and subsequent comparisons.
        # Check four comparisons, fair and both pairing offsets separately.
        for forced in (None, 0, 1):
            tapes = list(product(*[(1,) if i % 2 == forced else (0,1) for i in range(10)]))
            target = Counter((c, f[:4]) for f in tapes for c in (0,1))
            adaptive, dated, changed = Counter(), Counter(), Counter()
            for f in tapes:
                c = f[0] ^ f[1]
                t = 2 + 2*c
                adaptive[c, f[t:t+4]] += 2
                dated[t+2, f[2] ^ f[3], f[t+2:t+6]] += 4
                penny = (1 - f[1]) ^ f[2]
                self.assertEqual(c ^ penny, f[2] ^ (1 - f[0]))
                changed[c, (c ^ penny,) + f[3:6]] += 2
            self.assertEqual(adaptive, target)
            self.assertEqual(changed, target)
            self.assertEqual(dated, {(t,c,tail): n for (c,tail),n in target.items()
                                     for t in (4,6)})

    def test_closing_faces_and_obligations(self):
        rows = list(bench["film"](DIDO, 39))
        for i in (3, 27):
            self.assertEqual(rows[i][:3], rows[38][:3])
            self.assertNotEqual(rows[i][3], rows[38][3])
        self.assertEqual(bench["price"](rows), 0)
        balanced = list(bench["film"](Q(5, 3), 200))
        self.assertFalse(any(row[3] for row in balanced))
        self.assertEqual([r[4:6] for r in (balanced[i] for i in (1,2,3,6))],
                         [(1,0), (1,1), (0,0), (0,1)])
        self.assertTrue(bench["price"](balanced))
        below = list(bench["film"](Q(8, 5), 9))
        self.assertEqual([below[i][:4] for i in (1,2,3,8)],
                         [(0,0,1,0), (0,1,1,0), (0,1,0,0), (0,0,0,1)])
        self.assertEqual(bench["price"](below), 0)

    def test_clipped_runs(self):
        for y in (Q(10,7), Q(5,3), DIDO, bench["THRESHOLD"], Q(44,25), Q(1767,1000)):
            tape = orders(y, 256)
            for start in range(128):
                for length in (1, 2, 6, 11, 17, 40, 128):
                    lo, hi = door_bounds(tape[start:start+length])
                    self.assertTrue(lo <= y <= hi, (y, start, length, lo, hi))
        for bad in ([], [2], [True]*12, [0,1,1,0]):
            with self.assertRaises(ValueError):
                door_bounds(bad)

    def test_observer_can_separate_the_two_player_worlds(self):
        old = door_bounds(orders(DIDO, 4193)[97:])
        new = door_bounds(orders(MOVED, 4193)[97:])
        self.assertTrue(old[0] <= DIDO <= old[1] < new[0] <= MOVED <= new[1])

    def test_longest_common_orders(self):
        with redirect_stdout(StringIO()):
            bench["longest"]()
        for y in (Q(17,10), DIDO, MOVED, bench["THRESHOLD"]):
            tape = orders(y, 160)
            for start in range(128):
                for length in (1, 6, 7, 8, 32):
                    lo, hi = door_bounds(tape[start:start+length], only_sixes=True)
                    self.assertTrue(lo <= y <= hi, (y, start, length, lo, hi))

    def test_sealed_transfer_and_optional_ending(self):
        owners, staff = deal["roster"](deal["SEED"])
        self.assertEqual(Counter(s[1] for s in owners), Counter(s[1] for s in staff))
        self.assertEqual(sum(x[1] != y[1] for x,y in zip(owners, staff)), 8)
        run = deal["run"]
        with TemporaryDirectory() as tmp:
            work = Path(tmp)
            run(work, "owners")
            with self.assertRaises(ValueError):
                run(work, "staff")
            for stage in deal["STAGES"]:
                if stage == "staff":
                    run(work, stage, ending="split")
                if stage == "reunion":
                    run(work, stage)
                desk = work / stage
                endings = Counter()
                for row, _, keys in flight.sessions(desk):
                    seat = row["seat"]
                    cards = json.loads((desk/seat/"cards.json").read_text())
                    if stage == "staff":
                        self.assertIn("manual by " + seat, cards["shift"])
                        self.assertNotIn("forecast by", cards["shift"])
                        self.assertIn("forecast by " + seat, cards["challenge"])
                        if "**Try a different order.**" not in cards["readback"]:
                            endings[row["model"]] += 1
                    if stage == "reunion":
                        self.assertIn("shift by " + seat, cards["reunion"])
                        self.assertIn("challenge by " + seat, cards["reunion"])
                        self.assertNotIn("readback by", cards["reunion"])
                    for key in keys:
                        play.deal(desk, seat, key, key+" by "+seat)
                if stage == "staff":
                    self.assertEqual(endings, {deal["ASTRA"]: 2, deal["SOL"]: 5})
            run(work, "archive")
            with redirect_stdout(StringIO()):
                deal["verify"](work/"archive")
