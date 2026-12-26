"""Wiring for two meetings. Each occupied place holds one actual paper.

The only numeric operations are the existing bindings and desk. A
station takes all its inputs and leaves its outputs. Neither a history
nor a list of the other enabled operations reaches a station.
"""

from typing import Callable, NamedTuple

from . import dido, slips


class Station(NamedTuple):
    inputs: tuple
    action: Callable
    outputs: tuple

    def fire(self, stock):
        """Return the new stock, or None if the operation cannot fire."""
        if not all(place in stock for place in self.inputs):
            return None
        made = self.action(*(stock[place] for place in self.inputs))
        if made is None:
            return None
        if len(made) != len(self.outputs):
            raise ValueError("Wrong number of outlets")
        rest = stock.copy()
        for place in self.inputs:
            del rest[place]
        for place, paper in zip(self.outputs, made):
            if paper is not None:
                if place in rest:
                    raise ValueError("Two papers reached " + place)
                rest[place] = paper
        return rest


def _move(s):
    t = slips.move(s)
    return None if t is None else (t,)


def _join(a, b):
    return (slips.join(a, b),)


def _across(s):
    result = dido.room_across((None, s))
    if result is not None:
        return (result[1][0],)


def _full(a, b, s):
    """On a miss two residents remain and the caller keeps the result."""
    result = dido.side_offer((a, b), s)
    if result is not None:
        (left, right), kept = result
        if left is None:
            return right, kept, None, None, None
        return None, None, left, right, kept


def _vacant(a, s):
    result = dido.side_offer((a, None), s)
    if result is not None:
        (left, right), kept = result
        return left, right, kept


def _exchange(arriving, waiting):
    """The arriving paper goes on to the desk, displacing the waiting one."""
    return arriving, waiting


def _checked_cross(joint, worker):
    if dido.same_reflection(joint, worker):
        moved = _across(joint)
        if moved is not None:
            return moved[0], worker


# The names distinguish physical places. They carry no values or dates.
# The traveller can start without the other six papers.
START = Station(("start",), _move, ("walking",))
UPSTREAM = {
    "first": Station(("one",), _move, ("a",)),
    "second": Station(("two",), _move, ("b",)),
    "bridge": Station(("seed",), _move, ("bridge",)),
    "meeting": Station(("a", "b", "visitor"), _full,
                       ("joint", "moving", "a", "b", "passed")),
    "inherit": Station(("joint", "walking"), _join, ("waiting",)),
    "combine": Station(("moving", "bridge"), _join, ("right",)),
    "cross": Station(("right",), _across, ("resident",)),
}

# The front paper can take the seat or bounce. These are separate
# outlets. In particular a delayed return cannot release the helper.
CRADLE = {
    "offer": Station(("resident", "lead"), _vacant, ("left", "seat", "back")),
    "displace": Station(("back", "helper"), _exchange, ("retry", "operand")),
    "retry": Station(("left", "retry"), _vacant, ("l", "r", "turned_away")),
    "release": Station(("left", "seat", "helper"), _full,
                       ("unexpected_join", "unexpected_worker", "l", "r", "operand")),
    "equip": Station(("waiting", "operand"), _join, ("approach",)),
    "knock": Station(("l", "r", "approach"), _full,
                     ("joined", "leaving", "l", "r", "missed")),
}
STATIONS = {**UPSTREAM, **CRADLE}
CROSS_AGAIN = Station(("joined",), _across, ("resident",))
CHECKED_CROSS = Station(("joined", "leaving"), _checked_cross, ("resident", "leaving"))
# A refused successor comes straight back. A seated paper has left the
# worker's hand, so there is no further input to this station.
RETURN = Station(("resident", "leaving"), _vacant, ("resident", "seat", "leaving"))
WITH_RETURN = {**STATIONS, "test": CHECKED_CROSS, "return": RETURN}


def paths(first, second):
    """Two fixed roads to one join. Each place can hold a single paper.

    The builder sets their lengths. A station has no counter, no test of
    the other hand and no access to the desk that released its input.
    """
    stations = {}
    ends = []
    for inlet, length in (("a", first), ("b", second)):
        if length < 0:
            raise ValueError("A road cannot have negative length")
        here = inlet
        for i in range(length):
            there = inlet + str(i+1)
            stations[there] = Station((here,), _move, (there,))
            here = there
        ends.append(here)
    stations["share"] = Station(tuple(ends), _join, ("leaving",))
    return stations


def run(stock, stations=STATIONS):
    """One legal execution. The bench varies the order separately."""
    while True:
        for station in stations.values():
            successor = station.fire(stock)
            if successor is not None:
                stock = successor
                break
        else:
            return stock
