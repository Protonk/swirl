"""Prediction. Two written columns and unequal words will keep the
appointment possible even after the marks exchange roles. A continuing
stranger should need at most four offers. Try dropping alternate visits.

All supplies, choices of access and histories belong to this bench.
"""

from . import counterfeit, replay
from swirl import dido, slips


def play(places, visitor):
    return replay.round_trip(places, visitor, offer=dido.side_offer)


def descending():
    """Choose the second visitor's orientation to recover the old failure."""
    places = replay.opening()
    for visitor in [(21, 34), (89, 13), (76, 267)]:
        trace = play(places, visitor)
        yield trace
        places = trace[-1].places


def hidden():
    """Turn one resident before joining. Give the same caller access."""
    for first in [(5, 8), (8, 5)]:
        crossing = play(replay.opening(first), (21, 34))[2]
        places = crossing.places
        other = (46, 44)
        old = dido.room_offer(places, other)
        new = dido.side_offer(places, other)
        yield places[0], old[1] is None, new[1] is None


def fourth():
    return play(replay.opening((4, 1), (5, 1)), (1, 6))


def small_hand():
    """Let the caller who made 55 go. A stranger brings the least live paper.

    The bench supplies another worker at (73,3). That worker makes a
    move away from the desk before attempting the next contact here.
    """
    vacancy = next(descending())[2].places
    filled, remaining = dido.side_offer(vacancy, (2, 1))
    assert remaining is None
    start = (73, 3)
    return start, play(filled, slips.move(start))


def alternate(n):
    """One addition away, one here. Only the latter reaches the place."""
    crossing = next(descending())[2]
    places, visitor = crossing.places, crossing.visitor
    for _ in range(n):
        absent = slips.move(visitor)
        places, visitor = dido.side_offer(places, absent)
        yield max(absent), sum(absent), places
        if visitor is None:
            return


def show_written_side():
    print("Can either mark be the centre?")
    for trace in descending():
        print("  marks", tuple(map(max, trace[0].places)), "visitor", trace[0].visitor,
              "calls", [f.word for f in trace[1:]], "left behind", trace[-1].places)
    print("  same 76, old and new decisions", list(hidden()))
    print("  four offers", [f.word for f in fourth()[3:]])
    start, trace = small_hand()
    print("  after a stranger leaves 3", trace[0].places, "next worker",
          start, trace[0].visitor, trace[1].visitor)
    print("  only alternate offers reach the desk",
          [(away, here) for away, here, _ in alternate(4)])
    counterfeit.check()


if __name__ == "__main__":
    show_written_side()
