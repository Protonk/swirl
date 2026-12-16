"""One Bit Is All You Need. Independent checks on the stars, mail and latch."""

from fractions import Fraction as Q
from itertools import combinations
import json
from math import factorial, pi
import unittest

from swirl.dido import galaxy_turn
from swirl.galaxy import NAMES, POSTS, ROUTES, disk, first_home, frame, front, plate, race, relay, replay


def series(t, m, offset):
    """Lower and upper bounds for cos(sqrt(m)t) or sin(sqrt(m)t)/sqrt(m).

    On our half-unit interval the alternating terms decrease from the start.
    The expression works at m = 0 too.
    """
    terms = [(-m)**k * t**(2*k+offset) / factorial(2*k+offset)
             for k in range(9)]
    return sum(terms[:-1]), sum(terms)


def contact_bounds(t, m, along):
    """Enclose squared range minus squared front radius without using flight()."""
    a = series(t, m, 0)
    b = series(t, m, 1)
    c = series(t, 1, 0)
    s = series(t, 1, 1)
    root = (Q("1.73205080756887"), Q("1.73205080756888"))
    assert root[0]**2 < 3 < root[1]**2

    def parts(i):
        # All factors are nonnegative. Bound the two sums separately.
        plus = 1 + a[i]**2 + a[i]*c[i] + b[i]*s[i]
        minus = 24*b[i]**2
        left, right = a[i]*s[i], b[i]*c[i]
        if not along:
            left, right = right, left
        return plus + root[i]*left, minus + root[i]*right

    p0, n0 = parts(0)
    p1, n1 = parts(1)
    return p0-n1, p1-n0


class GalaxyTests(unittest.TestCase):
    def test_exchanges_rulers_and_plate(self):
        right, left = (disk(turn, pairs=7) for turn in "DE")
        self.assertEqual(plate(right, .4), plate(left, -.4))
        self.assertNotEqual(plate(right, .4), plate(left, .4))
        for stars, site in ((right, 1), (left, 2)):
            self.assertAlmostEqual(stars[0].at(2*pi/3).position, stars[site].position)
            for time in (0, .25, 1, 2, 2*pi):
                frame = [star.at(time) for star in stars]
                for star in frame:
                    force = sum(other.position-star.position for other in frame)/len(frame)
                    self.assertAlmostEqual(force, -star.position)
                for i, j in combinations(range(len(stars)), 2):
                    self.assertAlmostEqual(abs(frame[i].position-frame[j].position),
                                           abs(right[i].position-right[j].position))

    def test_paper_table_with_rational_bounds(self):
        # Total times in millionths. For a complete loop each leg takes a third.
        for m, along, against in ((0, 1076209, 1066937), (1, 1061225, 1061225),
                                  (2, 1047108, 1056269)):
            paths = race(disk("D"), m)
            for path, ticks in zip(paths, (along, against)):
                lo, hi = (Q(2*ticks+i, 6000000) for i in (-1, 1))
                self.assertGreater(contact_bounds(lo, m, path[0].receiver == "D")[0], 0)
                self.assertLess(contact_bounds(hi, m, path[0].receiver == "D")[1], 0)
                self.assertLess(lo, path[-1].arrived/3)
                self.assertLess(path[-1].arrived/3, hi)

    def test_receivers_and_turn(self):
        for k in range(201):
            m = k/100
            echoes = []
            for turn in "DE":
                stars = disk(turn)
                paths = race(stars, m)
                bit = first_home(paths)
                if m == 1:
                    self.assertIsNone(bit)
                else:
                    self.assertEqual(galaxy_turn(bit, strength=m), turn)
                for path in paths:
                    last = 0.
                    for leg in path:
                        self.assertEqual(last, leg.sent)
                        source = stars[NAMES.index(leg.sender)].at(leg.sent)
                        target = stars[NAMES.index(leg.receiver)].at(leg.arrived)
                        centre, radius = front(source, leg.arrived-leg.sent, m)
                        self.assertAlmostEqual(abs(target.position-centre), radius, places=12)
                        last = leg.arrived
                for route in ("ADA", "AEA"):
                    echoes.append(tuple(relay(stars, route, m))[-1].arrived)
            self.assertAlmostEqual(min(echoes), max(echoes), places=12)

    def test_identical_report_needs_a_different_answer(self):
        bit = first_home(race(disk("D"), 0))
        self.assertEqual(bit, first_home(race(disk("E"), 2)))
        self.assertNotEqual(galaxy_turn(bit, strength=0), galaxy_turn(bit, strength=2))
        with self.assertRaises(ValueError):
            galaxy_turn(bit, strength=1)
        with self.assertRaises(ValueError):
            galaxy_turn(None, strength=0)
        self.assertIsNone(first_home(race(disk("D"), 1 + 1e-14)))

    def test_replay(self):
        for turn in "DE":
            for m in POSTS:
                data = json.loads(json.dumps(replay(disk(turn, pairs=500), m)))
                self.assertEqual(len(data["initial"]), 1003)
                self.assertEqual(data["first_home"], first_home(race(disk(turn), m)))
                finish = min(path[-1]["arrived"] for path in data["routes"].values())
                self.assertIsNone(frame(data, finish-1e-6)["latch"])
                self.assertEqual(frame(data, finish)["latch"], data["first_home"])
                self.assertEqual(frame(data, 2)["pulses"], [])
                for route in ROUTES:
                    legs = data["routes"][route]
                    self.assertEqual([leg["sender"] for leg in legs], list(route[:-1]))
                    self.assertEqual([leg["receiver"] for leg in legs], list(route[1:]))
                    for leg in legs:
                        scene = frame(data, leg["sent"])
                        pulse, = [p for p in scene["pulses"] if p["route"] == route]
                        self.assertEqual(pulse["radius"], 0)
                        self.assertEqual(pulse["centre"], scene["points"][NAMES.index(leg["sender"])])


if __name__ == "__main__":
    unittest.main()
