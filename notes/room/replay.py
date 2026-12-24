"""Prediction. Two occupied places suffice to start. The first
refill can spoil a second appointment. Compare the two active
smaller entries and let misses keep moving. The earlier visitor
should lodge on its second or third move back.

Only the bench supplies stock, chooses access and keeps this trace.
"""

from typing import NamedTuple, Optional

from swirl import dido, slips
from . import pond


class Frame(NamedTuple):
    places: tuple
    visitor: Optional[tuple]
    word: Optional[int]


def opening(a=(5, 8), b=(13, 21)):
    """Both real additions happened before the visitor approached."""
    p = slips.move(a), slips.move(b)
    if None in p:
        raise ValueError("The two openings must be able to move.")
    return p


def visit(frame, *, offer=dido.room_offer):
    if frame.visitor is None:
        return None
    result = offer(frame.places, frame.visitor)
    if result is None:
        return None
    places, visitor = result
    return Frame(places, visitor, sum(frame.visitor))


def cross(frame):
    result = dido.room_across(frame.places)
    if result is None:
        return None
    word, places = result
    return Frame(places, frame.visitor, word)


def round_trip(places, visitor, *, immediate=False, offer=dido.room_offer):
    """One actual visitor, given access again after the residents work.

    'immediate' changes the rule. The first offered successor goes
    into the vacant place regardless of its entries.
    """
    before = Frame(places, visitor, None)
    struck = visit(before, offer=offer)
    if struck is None or struck.places[0] is not None:
        raise ValueError("The supplied visitor must meet both marks.")
    moved = cross(struck)
    if moved is None:
        return [before, struck]
    trace = [before, struck, moved]
    if immediate:
        guest = moved.visitor
        trace.append(Frame((moved.places[0], slips.move(guest)), None, sum(guest)))
    else:
        while trace[-1].visitor is not None:
            trace.append(visit(trace[-1], offer=offer))
    return trace


def supplied(places):
    """Experimenter's witness. No participant gets this subtraction."""
    x, y = map(max, places)
    if not 0 < x < y:
        raise ValueError("No possible visitor.")
    return y-x, y


def rounds(n, *, immediate=False):
    places = opening()
    for _ in range(n):
        trace = round_trip(places, supplied(places), immediate=immediate)
        yield trace
        places = trace[-1].places


def two_views():
    """Price a finer observation. Lift the sole resident and land its
    successor. The traveller in transit is still carrying the paper.
    """
    before, joined, moved, *_ = next(rounds(1))
    resident = joined.places[1]
    in_transit = slips.move(resident)
    during = (None, None)
    assert (in_transit, None) == moved.places
    assert dido.room_offer(during, (55, 89)) is None
    assert dido.room_across(during) is None

    def dark(places):
        return {i for i, s in zip((4, 5), places) if s is None}

    separate = [dark(joined.places), dark(moved.places)]
    together = [dark(before.places), dark(during)]
    assert pond.singles(separate) == pond.singles(together)
    assert pond.lit_together(separate, (4, 5)) == 0
    assert pond.lit_together(together, (4, 5)) == 1
    return separate, together


def show_vacant_place():
    print("Can a full pair of papers make room?")
    for i, trace in enumerate(rounds(3), 1):
        print("  round", i, "resident marks", tuple(map(max, trace[0].places)),
              "visitor", trace[0].visitor, "words", [f.word for f in trace[1:]],
              "left behind", trace[-1].places)
    early = [tuple(map(max, t[-1].places)) for t in rounds(2, immediate=True)]
    print("  first offer taken each time", early)
    print("  dark pairs in two views", two_views())
    pond.check()


if __name__ == "__main__":
    show_vacant_place()
