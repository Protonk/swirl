"""One Bit Is All You Need. Run a race or export the investigator's replay.

Positions and velocities are complex numbers in the plane. The three named
stars occupy the unit ring. Time is in radians of its rotation. No integrator
or supplied orbit table is needed. Only first_home() crosses to the listener.
"""

import argparse
from cmath import rect
import json
from math import asin, cos, pi, sin, sqrt
from random import Random
from typing import NamedTuple

from .dido import galaxy_turn


NAMES = "ADE"
ROUTES = ("ADEA", "AEDA")
SPEED = 5
POSTS = (0, 1, 2)


class Star(NamedTuple):
    position: complex
    velocity: complex

    def at(self, t):
        """Exact flow about the resting centroid at zero, evaluated in floats."""
        q, v = self
        return Star(q*cos(t) + v*sin(t), v*cos(t) - q*sin(t))


def disk(turn, *, pairs=0, seed=25):
    """Initial data. Add equal and opposite pairs so the centroid stays put."""
    if turn not in ("D", "E") or pairs < 0:
        raise ValueError("choose D or E and a nonnegative number of pairs")
    points = [1+0j, complex(-.5, sqrt(3)/2), complex(-.5, -sqrt(3)/2)]
    rng = Random(seed)
    for _ in range(pairs):
        z = rect(2*rng.random(), 2*pi*rng.random())
        points.extend((z, -z))
    spin = 1j if turn == "D" else -1j
    return tuple(Star(z, spin*z) for z in points)


def plate(stars, tilt):
    """Tilt about the first axis. Keep sky positions and signed depth speeds."""
    return tuple((q.real, q.imag*cos(tilt), v.imag*sin(tilt)) for q, v in stars)


class Leg(NamedTuple):
    sender: str
    receiver: str
    sent: float
    arrived: float


def front(source, age, strength):
    """Centre and radius of a pulse. Source is the star AT LAUNCH.

    Each possible messenger adds the same speed in its own direction.
    Use this front only until first contact with the addressed receiver.
    """
    if not 0 <= strength <= 2 or not 0 <= age <= .5:
        raise ValueError("need strength in [0, 2] and a leg age in [0, 1/2]")
    w = sqrt(strength)
    a = cos(w*age)
    b = sin(w*age)/w if w else age
    return a*source.position + b*source.velocity, SPEED*b


def flight(source, target, strength):
    """First contact for two unit-ring stations, both given at departure."""
    if strength == 1:
        # Constant separation sqrt(3). The common formula keeps exact ties.
        return asin(sqrt(3)/SPEED)
    lo, hi = 0., .5
    for _ in range(54):
        age = (lo+hi)/2
        centre, radius = front(source, age, strength)
        if abs(target.at(age).position - centre) > radius:
            lo = age
        else:
            hi = age
    return hi


def relay(stars, route, strength):
    """Each receiver sends a new pulse from its own state at contact."""
    start = 0.
    for a, b in zip(route, route[1:]):
        sender = stars[NAMES.index(a)].at(start)
        receiver = stars[NAMES.index(b)].at(start)
        end = start + flight(sender, receiver, strength)
        yield Leg(a, b, start, end)
        start = end


def race(stars, strength):
    """The first three stars must be the co-rotating triangle in disk()."""
    return tuple(tuple(relay(stars, route, strength)) for route in ROUTES)


def first_home(routes):
    """Leave the latch blank for a tie or a numerically unresolved order."""
    d, e = (path[-1].arrived for path in routes)
    return None if abs(d-e) <= 1e-12 else int(e < d)


def replay(stars, strength):
    """Investigator's data for frame(). Store the launch and events only."""
    paths = race(stars, strength)
    return {
        "strength": strength,
        "speed": SPEED,
        "stations": NAMES,
        "initial": [[q.real, q.imag, v.real, v.imag] for q, v in stars],
        "routes": {name: [leg._asdict() for leg in legs]
                   for name, legs in zip(ROUTES, paths)},
        "first_home": first_home(paths),
    }


def frame(scene, time):
    """Sample a replay at any nonnegative time, including after a JSON trip.

    A relay switches fronts at the instant of contact. The observer has
    access just to the latch, never to the coordinates or the schedule.
    """
    if time < 0 or scene["speed"] != SPEED:
        raise ValueError("expected nonnegative time and the paper's launch speed")
    stars = [Star(complex(x, y), complex(u, v)) for x, y, u, v in scene["initial"]]
    points = []
    for star in stars:
        z = star.at(time).position
        points.append([z.real, z.imag])
    pulses = []
    latch = None
    for name, legs in scene["routes"].items():
        if time >= legs[-1]["arrived"]:
            latch = scene["first_home"]
        for leg in legs:
            if leg["sent"] <= time < leg["arrived"]:
                i = scene["stations"].index(leg["sender"])
                sender = stars[i].at(leg["sent"])
                z, radius = front(sender, time-leg["sent"], scene["strength"])
                pulses.append(dict(route=name, receiver=leg["receiver"],
                                   centre=[z.real, z.imag], radius=radius))
    return dict(points=points, pulses=pulses, latch=latch)


def show_galaxy():
    print("\nOne Bit Is All You Need")
    print("Turn   strength   ADEA       AEDA       bit   next site")
    for turn in "DE":
        stars = disk(turn)
        for strength in POSTS:
            paths = race(stars, strength)
            d, e = (path[-1].arrived for path in paths)
            bit = first_home(paths)
            answer = galaxy_turn(bit, strength=strength) if bit is not None else "tie"
            print(f"{turn}      {strength}          {d:.6f}   {e:.6f}   {str(bit):4}  {answer}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="export one scene instead of the table")
    parser.add_argument("--turn", choices=("D", "E"), default="D")
    parser.add_argument("--strength", type=float, default=0, help="0 coasts, 1 ties, 2 doubles")
    parser.add_argument("--pairs", type=int, default=0, help="extra pairs of stars in the scene")
    parser.add_argument("--seed", type=int, default=25)
    args = parser.parse_args()
    if args.json:
        if args.pairs < 0 or not 0 <= args.strength <= 2:
            parser.error("need nonnegative pairs and strength in [0, 2]")
        print(json.dumps(replay(disk(args.turn, pairs=args.pairs, seed=args.seed), args.strength)))
    else:
        show_galaxy()
