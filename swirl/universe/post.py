"""The relay, the two cuts and one reusable receiver.

Only the investigator has the whole state. A launch occurs after the last
letter and the two crossed receipts. No meeting number is kept in the world.
"""

from dataclasses import dataclass
from typing import NamedTuple

from ..dido import repair_order
from .rings import passage
from .shear import Shear


@dataclass(frozen=True)
class World:
    rings: tuple            # in permanent A, B, C order
    desk: str               # first, second, waiting
    direct: int
    field: Shear = Shear()

    @classmethod
    def start(cls, opening="+-+", direct=3):
        if len(opening) != 3 or any(x not in "+-" for x in opening):
            raise ValueError("set three clocks with + or -")
        if direct not in (3, 4):
            raise ValueError("the direct road must have length 3 or 4")
        return cls(tuple("101" if x == "+" else "010" for x in opening), "ABC", direct)

    def row(self, name):
        return self.rings["ABC".index(name)]

    def signs(self):
        return "".join("+" if row == "101" else "-" for row in self.rings)


class Letter(NamedTuple):
    time: int
    door: str


def race(direct, pace=1):
    """A common departure. At the straight door send the first letter back once."""
    if type(pace) is not int or pace < 1:
        raise ValueError("use a positive integer transit time per road unit")
    return tuple(sorted((Letter(pace * direct, "straight"), Letter(pace * 3 * direct, "straight"),
                         Letter(pace * (13 - direct), "detour"))))


@dataclass(frozen=True)
class Meeting:
    """Referee's record. The listening post receives only ticket."""
    before: World
    letters: tuple
    pulse: Shear
    sample: Shear
    bright: bool
    payer: str
    repair: tuple
    joined: tuple
    after: World

    @property
    def ticket(self):
        # A separate return punches the slip. The two crossed returns issue it.
        return "1" if self.repair else "0"

    @property
    def work(self):
        return len(self.repair) + len(self.joined)


def encounter(world, *, live=True, cycle=False, choose=min, error=0, delay=0, pace=1):
    """One split to the next. The desk gets no speed, dates, switch rows or totals.

    live wires a separate return to the turnout. cycle disconnects the payer
    from the invitation. Each copy takes one travel unit in this replay.
    delay is optional extra time before the next launch. A pace above one
    deliberately breaks the calibration and can leave the desk waiting.
    """
    first, second, waiting = world.desk
    rows = [world.row(first), world.row(second)]
    letters = race(world.direct, pace)
    opening, reading, last = letters

    # The first letter closes both contacts. Only this receiver sees their sum.
    pulse = world.field.age(opening.time).add(rows[0][-1]).add(rows[1][-1])
    sample = pulse.age(reading.time - opening.time)
    bright = sample.lamp(error)
    if bright is None:
        raise ValueError("the receiver cannot resolve the threshold")
    side = repair_order(reading.door, bright)

    # Swallow the remaining letter before serving the desk. A fresh permission
    # is issued only when every receipt for the previous release has arrived.
    field = sample.age(last.time - reading.time)
    stay = 1
    direct = world.direct
    repair = ()
    payer = ""
    if side is not None:
        repair = passage(rows[side], choose=choose)
        rows[side] = repair[-1].after.bits
        payer = world.desk[side]
        if live:
            direct = 7 - direct
        if not cycle:
            stay = side

    joined = passage(*rows, choose=choose)
    bits = joined[-1].after.bits
    rings = list(world.rings)
    for i, name in enumerate((first, second)):
        rings["ABC".index(name)] = bits[3*i:3*i+3]
    next_desk = world.desk[stay] + waiting + world.desk[1-stay]
    field = field.age(len(repair) + len(joined)).age(delay)
    after = World(tuple(rings), next_desk, direct, field)
    return Meeting(world, letters, pulse, sample, bright, payer, repair, joined, after)


def run(world, **options):
    """An unbounded post. Only the caller decides how many meetings to inspect."""
    while True:
        meeting = encounter(world, **options)
        yield meeting
        world = meeting.after
