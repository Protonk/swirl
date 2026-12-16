import math
import unittest
from fractions import Fraction
from random import Random

from swirl.dido import FlockSetup, excludes_seven, heading_counts, signed_travel
from swirl.eighth_bird import CLOSED, OPEN, collision, late_crossing
from swirl.flock import Bird, DT, FORWARD, SPEED, coordinates, moved, partner_law, release, run


class GeometryTests(unittest.TestCase):
    def test_only_r_moves_and_didos_entire_law_is_preserved(self):
        closed, opened = coordinates(CLOSED), coordinates(OPEN)
        self.assertEqual(closed.keys(), opened.keys())
        self.assertEqual([i for i in closed if closed[i] != opened[i]], ["R"])
        self.assertEqual(closed["R"], (0, -4, 0))
        self.assertEqual(opened["R"], (0, 4, 0))
        for name, theta in zip(("L90", "L60", "L30", "R", "U30", "U60", "U90"), range(-90, 91, 30)):
            _, y, z = closed[name]
            self.assertAlmostEqual(y, -4*math.cos(math.radians(theta)))
            self.assertAlmostEqual(z, 4*math.sin(math.radians(theta)))
        for positions in (closed, opened):
            distances = {i: math.dist(positions["Dido"], p) for i, p in positions.items()}
            self.assertEqual(distances["Alice"], 8)
            self.assertEqual(sorted(distances.values()), [0] + [4]*7 + [8])
        for machine in ("A", "B"):
            law = partner_law(release(CLOSED, 1), "Dido", machine)
            self.assertEqual(law, partner_law(release(OPEN, 1), "Dido", machine))
            self.assertAlmostEqual(sum(law.values()), 1)
            for name, p in law.items():
                expected = 1/7 if machine == "B" else (1/15 if name == "Alice" else 2/15)
                self.assertAlmostEqual(p, expected)

    def test_closed_cut_and_open_tie_at_the_last_slot(self):
        for sign in (-1, 1):
            closed, opened = release(CLOSED, sign), release(OPEN, sign)
            group = set(closed) - {"Alice"}
            for i in group:
                self.assertEqual(set(partner_law(closed, i, "B")), group - {i})
                self.assertEqual("Alice" in partner_law(opened, i, "B"), i == "R")
            r = partner_law(opened, "R", "B")
            self.assertIn("L30", r)
            self.assertNotIn("U30", r)
            self.assertEqual(r["Alice"], r["Dido"])

    def test_guaranteed_first_update_distance_and_rank(self):
        for sign in (-1, 1):
            for d in (6, 8, 12, 16, 19):
                setup = FlockSetup("closed", d)
                t = run(setup, "A", 1, None, sign=sign, dido_first=True, script=[("Dido", "Alice")])
                self.assertAlmostEqual(t.updates[0].probability, 4/(7*d+4))
                self.assertAlmostEqual(signed_travel(t.record()), .2 * math.sin(math.radians(2)))
                self.assertEqual(t.record().steps, Fraction(1, 9))
                self.assertNotIn("Alice", partner_law(t.initial, "Dido", "B"))
            for g in (7.9, 8, 8.1):
                birds = release(FlockSetup("rank", 8, g), sign)
                self.assertEqual(math.dist(birds["Dido"].position, birds["Alice"].position), 8)
                self.assertAlmostEqual(partner_law(birds, "Dido", "A")["Alice"], g/(13*g+8))
                self.assertAlmostEqual(partner_law(birds, "Dido", "B").get("Alice", 0),
                                       0 if g < 8 else 1/13)


class UpdateTests(unittest.TestCase):
    def test_sight_before_rank_and_strict_outer_radius(self):
        focal = Bird((0., 0., 0.), FORWARD)
        flock = {"Dido": focal}
        for i in range(1, 8):
            flock[str(i)] = Bird((0., i, 0.), FORWARD)
        flock.update(rear=Bird((-0.5, 0., 0.), FORWARD), rim=Bird((100., 0., 0.), FORWARD),
                     seam=Bird((-2., 2., 0.), FORWARD), outside=Bird((-2.1, 2., 0.), FORWARD))
        all_visible = partner_law(flock, "Dido", "A")
        self.assertEqual(set(all_visible), {str(i) for i in range(1, 8)} | {"seam"})
        self.assertEqual(set(partner_law(flock, "Dido", "B")), set(all_visible) - {"7"})
        isolated = Bird((1., 2., 3.), FORWARD, 16)
        self.assertEqual(moved(isolated, None), Bird((1.4, 2., 3.), FORWARD, 16))

    def test_zones_turn_speed_and_position_use_the_new_velocity(self):
        focal = Bird((0., 0., 0.), FORWARD)
        for d, speed, y, z in ((.5, 8, -1, 0), (1, 8, 0, 1), (19.9, 8, 0, 1), (20, 16, 1, 0)):
            # Away, along the partner, and toward it are three distinct directions.
            other = Bird((0., d, 0.), (0., 0., 1.), 16)
            bird = moved(focal, other)
            self.assertEqual(bird.speed, speed)
            a = math.radians(3)
            self.assertAlmostEqual(bird.heading[0], math.cos(a))
            self.assertAlmostEqual(bird.heading[1], y*math.sin(a))
            self.assertAlmostEqual(bird.heading[2], z*math.sin(a))
            self.assertEqual(bird.position, tuple(v * (DT*speed) for v in bird.heading))
        self.assertEqual(moved(focal, focal).heading, FORWARD)
        opposite = moved(focal, Bird((0., 2., 0.), (-1., 0., 0.)))
        self.assertAlmostEqual(math.hypot(*opposite.heading), 1)
        self.assertAlmostEqual(opposite.heading[0], math.cos(math.radians(3)))

    def test_replay_rejects_illegal_draws(self):
        for pair in (("Dido", "Dido"), ("Dido", "Alice"), ("Dido", None)):
            with self.assertRaises(ValueError):
                run(CLOSED, "B", 1, None, sign=1, script=[pair])
        with self.assertRaises(ValueError):
            collision("B", True, 1)
        with self.assertRaises(ValueError):
            run(OPEN, "A", 1, None, sign=1, script=[("R", "Alice")], dido_first=True)


class HiddenClockTests(unittest.TestCase):
    def test_induction_margins_for_all_prefixes(self):
        # Under the induction hypothesis the *sum* of all travel is <= travel;
        # any pair's relative transverse drift is <= side, even for nine repeats.
        travel = 9 * SPEED * DT
        side = travel * math.sin(math.radians(2))
        for setup in (CLOSED, OPEN, FlockSetup("closed", 16)):
            pos = coordinates(setup)
            for i in pos:
                base = {j: math.dist(p, pos[i]) for j, p in pos.items() if j != i}
                lower = {j: d-side for j, d in base.items()}
                upper = {j: math.hypot(travel, d+side) for j, d in base.items()}
                self.assertGreater(min(lower.values()), 1)
                self.assertLess(92 + math.degrees(math.atan(travel / min(lower.values()))), 135)
                self.assertLess(max(upper.values()), 100)
                # All partners in the base releases, at least seven for B at 16 m.
                n_align = sum(bound < 20 for bound in upper.values())
                self.assertGreaterEqual(n_align, 8 if setup.alice_distance == 8 else 7)
                if i != "Alice" and (setup.layout == "closed" or i != "R"):
                    self.assertLess(max(u for j, u in upper.items() if j != "Alice"), lower["Alice"])

    def test_closed_finite_witness_and_shared_zero_records(self):
        for sign in (-1, 1):
            t = run(CLOSED, "A", 9, None, sign=sign,
                    script=[("Dido", "Alice")] + [("R", "L30")]*8)
            self.assertTrue(excludes_seven(t.record()))
            self.assertEqual(heading_counts(t.record()), (0, 1))
            self.assertAlmostEqual(t.updates[0].probability, 1/135)
            for k in range(10):
                script = [("Dido", "R")]*k + [("R", "L30")]*(9-k)
                a, b = [run(CLOSED, m, 9, None, sign=sign, script=script) for m in ("A", "B")]
                self.assertEqual(a.record(), b.record())
                self.assertEqual(heading_counts(b.record()), (k, 0))
                self.assertFalse(excludes_seven(b.record()))

    def test_same_motion_and_different_edges_every_draw(self):
        for sign in (-1, 1):
            relay_b = collision("B", False, sign, True)
            relay_a = collision("A", False, sign, True)
            direct = collision("A", True, sign, True)
            for t in (relay_b, relay_a, direct):
                self.assertEqual(t.initial, direct.initial)
                before = t.initial
                for u, v in zip(t.updates, direct.updates):
                    self.assertEqual(u.after, v.after)
                    self.assertEqual([i for i in before if before[i] != u.after[i]], [u.focal])
                    self.assertGreater(u.probability, 1/1008)
                    before = u.after
                self.assertEqual(t.record(), direct.record())
                self.assertEqual(heading_counts(t.record()), (0, 8))
            self.assertEqual([t.updates[1].partner for t in (relay_b, relay_a, direct)],
                             ["R", "R", "Alice"])
            self.assertEqual([t.contact_bit for t in (relay_b, relay_a, direct)], [False, False, True])
            self.assertIsNone(collision("A", True, sign).contact_bit)
            # Same Dido-only record, now even the first crossing edge changes.
            only_direct = run(OPEN, "A", 9, None, sign=sign,
                              script=[("U30", "U60")] + [("Dido", "Alice")]*8)
            self.assertEqual(relay_b.record(), only_direct.record())
            self.assertNotEqual(relay_b.updates[0].after, only_direct.updates[0].after)

    def test_changing_rank_and_coarsening_the_clock(self):
        for sign in (-1, 1):
            rank = run(FlockSetup("rank", 8, 7.9), "B", 9, None, sign=sign,
                       script=[("G", "Dido")]*8 + [("Dido", "Alice")])
            self.assertGreater(signed_travel(rank.record()), 0)
            t = late_crossing(sign)
            self.assertEqual(signed_travel(t.record(9)), 0)
            self.assertGreater(signed_travel(t.record()), 0)
            self.assertLess(len(partner_law(t.updates[21].after, "Dido", "A")), 8)
            self.assertFalse(excludes_seven(t.record()))
            with self.assertRaises(ValueError):
                heading_counts(t.record())

    def test_open_endpoint_support_for_every_pair_of_move_counts(self):
        for straight in range(10):
            for tilted in range(10 - straight):
                spare = 9 - straight - tilted
                direct = ([("Dido", "U90")] * straight + [("Dido", "Alice")] * tilted
                          + [("R", "Alice")] * spare)
                a = run(OPEN, "A", 9, None, sign=1, script=direct)
                self.assertEqual(heading_counts(a.record()), (straight, tilted))
                self.assertEqual(excludes_seven(a.record()), tilted > 0 and spare == 0)
                if spare or not tilted:
                    relay = ([("R", "Alice")] * spare + [("Dido", "U90")] * straight
                             + [("Dido", "R")] * tilted)
                    b = run(OPEN, "B", 9, None, sign=1, script=relay)
                    self.assertEqual(b.record(), a.record())

    def test_public_decoder_scores_random_updates_without_receiving_them(self):
        rng = Random(63)
        for setup in (CLOSED, OPEN):
            for machine in ("A", "B"):
                for _ in range(40):
                    t = run(setup, machine, 9, rng)
                    own = [u.after["Dido"].heading for u in t.updates if u.focal == "Dido"]
                    straight = own.count(FORWARD)
                    self.assertEqual(heading_counts(t.record()), (straight, len(own) - straight))
                    self.assertEqual(t.record()._fields, ("setup", "sign", "start", "finish", "steps"))
