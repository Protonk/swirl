"""The referee can see switches and time. Dido at the waiting door receives six bits."""

from dataclasses import replace
from fractions import Fraction
from itertools import islice, permutations, product
import unittest

from growth.clearance import places
from swirl.dido import repair_order, road_from_receipts, roads_from_total
from swirl.universe import World, encounter, run
from swirl.universe.post import race
from swirl.universe.press import OUTPUT, edition, standalone
from swirl.universe.rings import Gate, NoReturn, passage
from swirl.universe.shear import ROOTS, SCALE, Shear


def orders(gate):
    """Continue right up to a mechanical stop, even if both receipts are already in."""
    moves = gate.available()
    if not moves:
        yield (), gate
    for move in moves:
        for tail, final in orders(gate.copy(move)):
            yield (move,) + tail, final


def six(world, **options):
    return tuple(islice(run(world, **options), 6))


def tape(film):
    return "".join(m.ticket for m in film)


class RingTests(unittest.TestCase):
    def test_lamp_collision_and_silent_join(self):
        self.assertEqual(places("101"), places("010"))
        for a, b in zip(passage("101"), passage("010")):
            self.assertEqual(a.switch, b.switch)
            self.assertEqual(places(a.after.bits), places(b.after.bits))
        for a, b in (("101", "010"), ("010", "101")):
            self.assertFalse(Gate.release(a, b).available())
            with self.assertRaises(NoReturn):
                passage(a, b)

    def test_all_legal_schedules(self):
        for sign, other in (("101", "010"), ("010", "101")):
            for size, count in ((1, 1), (2, 18)):
                start = Gate.release(*([sign] * size))
                paths = list(orders(start))
                self.assertEqual(len(paths), count)
                for path, final in paths:
                    self.assertEqual(sorted(path), list(range(3 * size)))
                    self.assertEqual(final.bits, other * size)
                    self.assertFalse(any(final.permissions))
                    self.assertTrue(all(final.returns))
                    gate = start
                    for i in path:
                        self.assertFalse(all(gate.returns))
                        prior = gate.bits
                        gate = gate.copy(i)
                        self.assertEqual(gate.bits[i], prior[i - 1])
                        self.assertEqual(sum(a != b for a, b in zip(gate.bits, prior)), 1)
                        self.assertEqual(sum(places(gate.bits)), 2 * size)

    def test_closed_gate(self):
        last = passage("101")[-1].after
        self.assertTrue(all(last.returns))
        with self.assertRaises(ValueError):
            last.copy(2)
        with self.assertRaises(ValueError):
            Gate.release("110")


class ReceiverTests(unittest.TestCase):
    def test_two_arrivals(self):
        self.assertEqual(race(3), ((3, "straight"), (9, "straight"), (10, "detour")))
        self.assertEqual(race(4), ((4, "straight"), (9, "detour"), (12, "straight")))
        self.assertEqual(repair_order("straight", False), 0)
        self.assertEqual(repair_order("detour", False), 1)
        self.assertIsNone(repair_order("straight", True))
        self.assertIsNone(Shear(0, SCALE).lamp())
        with self.assertRaises(ValueError):
            repair_order("detour", None)

    def test_outward_rounding(self):
        for r, k in enumerate(ROOTS):
            self.assertLessEqual((2**r) * k**3, SCALE**3)
            self.assertGreater((2**r) * (k+1)**3, SCALE**3)
        for n in range(40):
            for x in (-2*SCALE, -5, 0, 1, SCALE):
                low, high = Shear(x, x).age(n)
                self.assertLessEqual(2**n * low**3, x**3)
                self.assertGreaterEqual(2**n * high**3, x**3)
        self.assertEqual(Shear(-88, 16).age(9), (-11, 2))
        self.assertEqual(Shear(-3, 2).speed(), (0, Fraction(3, SCALE)))

    def test_entire_invariant_interval_and_a_used_receiver(self):
        # Give the investigator the full uncertainty at launch in one enclosure.
        # The first contact comes at least three units later.
        for d, a, b in product((3, 4), "+-", "+-"):
            world = replace(World.start(a+b+"+", d), field=Shear(-SCALE//2, SCALE//2))
            for error in (Fraction(-1, 8), Fraction(1, 8)):
                m = encounter(world, error=error)
                self.assertEqual(m.bright, a == b)
                self.assertLessEqual(m.after.field.speed()[1], Fraction(1, 2))
        film = six(World.start())
        self.assertGreater(film[2].sample.low, 0)
        self.assertFalse(film[2].bright)
        self.assertEqual(tape(film), tape(six(World.start(), delay=100, choose=max)))

    def test_a_stretched_clock_has_the_same_doors(self):
        self.assertEqual([l.door for l in race(3)], [l.door for l in race(3, 3)])
        world = World.start("++-")
        self.assertTrue(encounter(world).bright)
        self.assertEqual(Shear().add("1").add("1").age(18).speed(), (Fraction(1, 32),)*2)
        with self.assertRaisesRegex(NoReturn, "010101"):
            encounter(world, pace=3)


class PostTests(unittest.TestCase):
    def test_first_proposal(self):
        for d, work, signs in ((3, [9, 6]*3, "+++"), (4, [9]*6, "--+")):
            film = six(World.start(direct=d), live=False, cycle=True)
            self.assertEqual([m.before.desk[:2] for m in film], ["AB", "BC", "CA"]*2)
            self.assertEqual([m.work for m in film], work)
            self.assertEqual(film[0].after.signs(), signs)

    def test_all_six_invitations_but_no_thermal_return(self):
        film = six(World.start())
        self.assertEqual([m.before.desk[:2] for m in film], "AB AC CB BA BC CA".split())
        self.assertEqual([m.payer for m in film], ["A", "", "B", "B", "", "A"])
        self.assertEqual(tape(film), "101101")
        self.assertEqual(sum(m.work for m in film), 48)
        end = film[-1].after
        self.assertEqual(replace(end, field=Shear()), World.start())
        self.assertGreater(end.field.low, 0)
        self.assertEqual(tape(six(end)), tape(film))

    def test_blind_listener(self):
        words = {"live": set(), "3": set(), "4": set()}
        for signs, d, live, cycle in product(product("+-", repeat=3), (3, 4), (False, True), (False, True)):
            world = World.start("".join(signs), d)
            film = six(world, live=live, cycle=cycle)
            rule = "live" if live else str(d)
            words[rule].add(tape(film))
            self.assertEqual(road_from_receipts(tape(film)), rule)
            for m in film:
                first, second, idle = m.before.desk
                self.assertEqual(m.before.row(idle), m.after.row(idle))
                self.assertEqual(m.after.row(first), m.after.row(second))
                self.assertEqual(m.after.desk[1], idle)
                self.assertEqual(m.ticket == "1", m.before.row(first) != m.before.row(second))
        self.assertEqual({k: len(w) for k, w in words.items()}, {"live": 8, "3": 4, "4": 4})
        for a, b in permutations(words, 2):
            self.assertFalse(words[a] & words[b])

    def test_five_do_not_suffice(self):
        world = World.start("++-")
        locked, live = (tape(six(world, live=setting)) for setting in (False, True))
        self.assertEqual((locked, live), ("001010", "001011"))
        with self.assertRaises(ValueError):
            road_from_receipts(locked[:5])

    def test_only_the_total_survives(self):
        actual = {}
        for signs, d, live in product(product("+-", repeat=3), (3, 4), (False, True)):
            post = run(World.start("".join(signs), d), live=live)
            count = 0
            for n in range(1, 31):
                count += int(next(post).ticket)
                actual.setdefault((n, count), set()).add("live" if live else str(d))
        clear = []
        for n in range(1, 31):
            for k in range(n + 1):
                self.assertEqual(set(roads_from_total(n, k)), actual.get((n, k), set()))
            if all(len(actual.get((n, k), set())) <= 1 for k in range(n + 1)):
                clear.append(n)
        self.assertEqual(clear, [15] + list(range(17, 31)))
        self.assertEqual(roads_from_total(16, 9), ("3", "live"))

    def test_six_seats_after_the_two_opening_tickets(self):
        for signs, d in product(product("+-", repeat=3), (3, 4)):
            post = run(World.start("".join(signs), d))
            next(post)
            next(post)
            six_visits = tuple(islice(post, 6))
            self.assertEqual({m.before.desk[:2] for m in six_visits},
                             {"".join(p) for p in permutations("ABC", 2)})
            start, end = six_visits[0].before, six_visits[-1].after
            self.assertEqual(replace(end, field=start.field), start)


class PlayerTests(unittest.TestCase):
    def test_self_contained_reading_copy(self):
        page = OUTPUT.read_text(encoding="utf-8")
        self.assertEqual(page, standalone())
        self.assertNotIn("<script src=", page)
        self.assertNotIn("<link rel=", page)

    def test_six_local_films_cover_all_768_meetings(self):
        data = edition()
        self.assertEqual(len(data["rolls"]), 64)
        self.assertEqual(len(data["films"]), 6)
        for key, roll in data["rolls"].items():
            self.assertEqual(len(roll), 12)
            signs, road, live, _ = key.split("/")
            word = "".join(m["ticket"] for m in roll[:6])
            self.assertEqual(data["verdicts"][word], "live" if live == "1" else road)
            for m in roll:
                incoming = "".join("101" if m["signs"]["ABC".index(n)] == "+" else "010"
                                   for n in m["desk"][:2])
                frames = data["films"][m["film"]]
                self.assertEqual(len(frames), 7 + 3 * int(m["ticket"]))
                for bits, switch in frames:
                    changes = [i for i, (x, y) in enumerate(zip(incoming, bits)) if x != y]
                    self.assertEqual(changes, [] if switch is None else [switch])
                    incoming = bits
                self.assertEqual(incoming, "".join("101" if m["final"]["ABC".index(n)] == "+"
                                                   else "010" for n in m["desk"][:2]))


if __name__ == "__main__":
    unittest.main()
