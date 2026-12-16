"""Give the same mail more space. Compare independent clocks and windows."""

from collections import Counter
import csv
from fractions import Fraction
from pathlib import Path
from unittest import TestCase

from swirl.dido import mean_company
from growth.packets import check_packets
from growth.room import Room, discoveries, opened
from growth.winding import winding, ZERO

HERE = Path(__file__).resolve().parents[1] / "growth/room-data"


class RoomTests(TestCase):
    def test_the_ledger_is_optional_for_the_post(self):
        post = opened(4, 4, 80)
        for rule in ("local", "held", "shared"):
            full = Room(post, rule)
            bare = Room(post, rule, track_first=False)
            for _ in range(96):
                full.step()
                bare.step()
                self.assertEqual((bare.mail, bare.edits), (full.mail, full.edits))
            self.assertIsNone(bare.first)
            self.assertEqual(bare.cells(), full.cells())
            self.assertEqual(len(bare.mail), 384)
            if rule == "local":
                self.assertEqual(len(full.first), 3159)
            with self.assertRaisesRegex(ValueError, "requires first arrivals"):
                bare.row()

    def test_receipts(self):
        self.assertEqual(mean_company([0, 3, 1, 0]), Fraction(3, 2))
        for bad in ([], [0], [-1, 3]):
            with self.assertRaises(ValueError):
                mean_company(bad)

    def test_first_name_and_date(self):
        for warm in (0, 64, 80, 90):
            post = opened(4, 4, warm)
            local, held = Room(post), Room(post, "held")
            for _ in range(96):
                local.step()
                held.step()
                self.assertEqual(len(set(local.mail.values())), 384)
            predicted = {(sheet, i): (t, tag) for t, sheet, i, tag in discoveries(post, 96)}
            self.assertEqual(local.first, held.first)
            self.assertEqual(local.first, predicted)
            self.assertNotEqual(local.mail, held.mail)
            if not warm:
                self.assertEqual(len(predicted), len(post.routes))
                self.assertLessEqual(max(t for t, tag in predicted.values()), 5)

    def test_unrolling_the_old_film_is_a_different_experiment(self):
        post = opened(4, 4, 64)
        local, shared = Room(post), Room(post, "shared")
        for t in range(1, 97):
            local.step()
            shared.step()
            post.step()
            self.assertEqual(local.first == shared.first, t < 6)
            self.assertTrue(all(post.letters[i] == tag
                                for tag, (_, i) in shared.mail.items()))
        self.assertEqual(local.row(), [2710, 198, 9, 1194, 2660, 206, 6])
        self.assertEqual(shared.row(), [4743, 153, 10, 1766, 2672, 279, 10])

    def test_release_knock(self):
        for warm, count in ((89, 5390), (90, None), (91, 4870)):
            post = opened(4, 4, warm)
            lifted = []
            for loop in post.circuits():
                w = winding(post, loop+[loop[0]])
                if w != ZERO:
                    lifted.append((len(loop), w, sum(bool(post.letters[i]) for i in loop)))
            if warm == 90:
                self.assertEqual(sorted(lifted), [(54, (0, -1, -1), 11), (282, (0, 1, 1), 56)])
            else:
                self.assertEqual(lifted, [])
                # Each occupied lift closes within the number of base slots.
                self.assertEqual(sum(1 for _ in discoveries(post, len(post.routes))), count)

    def test_shell_table_by_first_arrivals_only(self):
        post = opened(4, 4, 80)
        sides = Counter()
        leaders = set()
        total = 0
        for t, (x, y, z), i, tag in discoveries(post, 65536):
            total += 1
            a, b, c = post.xyz[i]
            x, y, z = x*4+a//2-2, y*4+b//2-2, z*4+c//2-2
            self.assertTrue(-8 <= y < 8 and -8 <= z < 8)
            if t == 65536:
                leaders.add(tag)
            r = max(x, -1-x)
            if 8 <= r < 2048:
                sides[1 << (r.bit_length()-1), x < 0] += 1
        self.assertEqual(total, 264946)
        self.assertEqual(leaders, {110, 187, 190, 285})
        with (HERE/"shells.csv").open() as source:
            rows = list(csv.DictReader(source))
        self.assertEqual(len(rows), 16)
        for row in rows:
            r = int(row["R"])
            self.assertEqual((sides[r, True], sides[r, False]), (40*r, 13*r))
            self.assertEqual(int(row["slots_minus"])+int(row["slots_plus"]), 53*r)
            self.assertEqual(int(row["box_volume"]), (4*r)**3-(2*r)**3)
            if r >= 512:
                self.assertEqual(int(row["letters_now"]), 0)

    def test_travelling_packets(self):
        self.assertEqual(check_packets(), {-1: (198, 212), 1: (549, 638)})

    def test_last_light(self):
        with (HERE/"exposures.csv").open() as source:
            rows = {(int(r["max_age"]), int(r["R"])):
                    (int(r["lit_slots"]), int(r["lit_cells"])) for r in csv.DictReader(source)}
        self.assertEqual(len(rows), 80)
        for r, last in ((512, 20608), (1024, 41088)):
            self.assertEqual(rows[65536-last-1, r], (0, 0))
            self.assertEqual(rows[65536-last, r], (1, 1))
            self.assertEqual(rows[65536, r], (53*r, 53*r//2))
        self.assertEqual(rows[32768, 512], (0, 0))
        self.assertEqual(rows[32768, 1024], (16630, 7898))

    def test_all_cuts(self):
        with (HERE/"releases.csv").open() as source:
            rows = {(r["rule"], r["cut"]): r for r in csv.DictReader(source)
                    if r["seed"] == "4" and r["warm"] == "80" and r["elapsed"] == "2048"}
        cuts = {cut for rule, cut in rows}
        self.assertEqual(len(cuts), 64)
        for cut in cuts:
            a, b = rows["local", cut], rows["held", cut]
            self.assertEqual(a["touched"], b["touched"])
            self.assertLess(int(a["squares"]), int(b["squares"]))
            self.assertGreater(int(a["fold_squares"]), int(b["fold_squares"]))
