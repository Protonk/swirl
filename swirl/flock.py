"""Nine asynchronous birds. The complete states and listening edges belong to the scorer."""

from fractions import Fraction
from math import cos, fsum, hypot, radians, sin, sqrt
from typing import Dict, NamedTuple, Optional, Tuple

from .dido import BirdRecord, FlockSetup, Point


DT = 0.025
SPEED = 8.0
TURN = radians(120) * DT
VIEW_COS = cos(radians(135))
FORWARD = (1.0, 0.0, 0.0)


def coordinates(setup):
    """The six fixed arc points use the exact 30-degree triangle, up to float sqrt."""
    if setup.layout not in ("closed", "open", "rank") or not 4 < setup.alice_distance < 20:
        raise ValueError("use closed, open or rank with Alice inside (4, 20) metres")
    root = 2 * sqrt(3)
    positions = {
        "Dido": (0., 0., 0.), "Alice": (0., setup.alice_distance, 0.),
        "L90": (0., 0., -4.), "L60": (0., -2., -root), "L30": (0., -root, -2.),
        "U30": (0., -root, 2.), "U60": (0., -2., root), "U90": (0., 0., 4.),
    }
    if setup.layout == "rank":
        if setup.alice_distance != 8 or setup.gate_distance is None or not 4 < setup.gate_distance < 20:
            raise ValueError("rank trials use Alice at 8 and G inside (4, 20)")
        positions["G"] = (0., -setup.gate_distance, 0.)
    else:
        if setup.gate_distance is not None:
            raise ValueError("only the rank experiment has a gate bird")
        positions["R"] = (0., 4. if setup.layout == "open" else -4., 0.)
    return positions


class Bird(NamedTuple):
    position: Point
    heading: Point  # unit vector
    speed: float = SPEED


def release(setup, sign):
    if sign not in (-1, 1):
        raise ValueError("the turn sign must be +1 or -1")
    tilt = (cos(radians(2)), 0., sign * sin(radians(2)))
    return {name: Bird(pos, tilt if name == "Alice" else FORWARD)
            for name, pos in coordinates(setup).items()}


def delta(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def dot(a, b):
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]


def unit(v):
    length = hypot(*v)
    return tuple(x / length for x in v)


def partner_law(flock, focal, machine):
    """Filter by sight first, then rank by (distance, label), then normalize."""
    if machine not in ("A", "B"):
        raise ValueError("machine must be A or B")
    bird = flock[focal]
    visible = []
    for name, other in flock.items():
        if name == focal:
            continue
        offset = delta(other.position, bird.position)
        distance = hypot(*offset)
        if distance < 100 and dot(bird.heading, offset) >= VIEW_COS * distance:
            visible.append((distance, name))
    visible.sort()
    if machine == "B":
        visible = visible[:7]
    weights = {name: 1 / (distance or 1e-9) for distance, name in visible}
    total = fsum(weights.values())
    return {name: weight / total for name, weight in weights.items()}


def turn_toward(heading, target):
    projection = dot(heading, target)
    if projection >= cos(TURN):
        return target
    # Go along the great circle towards target; choose a meridian at antipodes.
    tangent = tuple(t - projection*h for t, h in zip(target, heading))
    if hypot(*tangent) < 1e-14:
        axis = min(range(3), key=lambda k: abs(heading[k]))
        tangent = tuple(float(k == axis) - heading[axis]*h for k, h in enumerate(heading))
    direction = unit(tangent)
    return unit(tuple(cos(TURN)*h + sin(TURN)*d for h, d in zip(heading, direction)))


def moved(bird, partner):
    heading, speed = bird.heading, bird.speed
    if partner is not None:
        offset = delta(partner.position, bird.position)
        distance = hypot(*offset)
        speed = SPEED
        if distance < 1:
            target = unit(tuple(-x for x in offset)) if distance else heading
        elif distance < 20:
            target = partner.heading
        else:
            target, speed = unit(offset), 2 * SPEED
        heading = turn_toward(heading, target)
    position = tuple(x + DT*speed*h for x, h in zip(bird.position, heading))
    return Bird(position, heading, speed)


class Update(NamedTuple):
    focal: str
    partner: Optional[str]
    probability: float  # focal AND partner, conditional on the previous history
    after: Dict[str, Bird]


class Trial(NamedTuple):
    setup: FlockSetup
    sign: int
    initial: Dict[str, Bird]
    updates: Tuple[Update, ...]
    contact_bit: Optional[bool]

    def record(self, count=None):
        """Only Dido's endpoint readings and public design cross this interface."""
        if count is None:
            count = len(self.updates)
        if not 0 <= count <= len(self.updates):
            raise ValueError("frame falls outside this trial")
        final = self.updates[count - 1].after if count else self.initial
        return BirdRecord(self.setup, self.sign, self.initial["Dido"].position,
                          final["Dido"].position, Fraction(count, len(self.initial)))


def run(setup, machine, count, rng, *, sign=None, script=(), dido_first=False, tag=False):
    """A script replays specified draws through the live law. Random draws fill the suffix.

    Only dido_first changes the focal law. The optional tag arms one sticky bit at release.
    """
    if count < len(script) or count < 0:
        raise ValueError("the scripted prefix must fit the trial")
    if sign is None:
        sign = rng.choice((-1, 1))
    initial = flock = release(setup, sign)
    names = tuple(flock)
    updates = []
    contact = False if tag else None
    for index in range(count):
        prescribed = dido_first and index == 0
        if index < len(script):
            focal, partner = script[index]
            if focal not in flock or (prescribed and focal != "Dido"):
                raise ValueError(f"illegal focal bird at draw {index + 1}: {focal}")
        else:
            focal = "Dido" if prescribed else rng.choice(names)
        law = partner_law(flock, focal, machine)
        if index >= len(script):
            partner = rng.choices(tuple(law), weights=law.values())[0] if law else None
        if (law and partner not in law) or (not law and partner is not None):
            raise ValueError(f"illegal partner at draw {index + 1}: {focal} <- {partner}")
        if tag and focal == "Dido" and partner == "Alice":
            contact = True
        probability = law.get(partner, 1.0) / (1 if prescribed else len(names))
        after = flock.copy()
        after[focal] = moved(flock[focal], flock.get(partner))
        updates.append(Update(focal, partner, probability, after))
        flock = after
    return Trial(setup, sign, initial, tuple(updates), contact)
