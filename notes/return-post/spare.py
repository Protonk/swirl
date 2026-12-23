"""Prediction. The two fresh marks before sending help will both be 00.
A fixed choice of (3,5) or (5,3) cannot buy the third zero. With the
second spare in reach a fixed first choice will suffice, without a reply.
"""
from itertools import product
from typing import NamedTuple

from notes.appointment.three import actions, held
from swirl import slips

GUEST = (500, 300)
RIGHT = (110, 195)
LEFT = (195, 110)
OFFERS = ((3, 5), (5, 3))


def ordinary(s):
    result = slips.move(s)
    if result is None or ((result,), None) not in actions((s,), guard=False):
        return None
    return result


def meet(x, y):
    result = slips.join(x, y)
    if not any(stock == (result,) for stock, _ in actions((x, y), guard=False)):
        raise ValueError(f"No meeting between {x} and {y}")
    return result


class Trial(NamedTuple):
    calls: tuple
    side: str
    stopped: tuple
    answers: tuple

    @property
    def marks(self):
        return tuple(c % 2 for c in self.calls)


def trial(x, y):
    # The visitor becomes available only once the stopped pair has met.
    pair = meet(ordinary(x), ordinary(y))
    first = meet(pair, GUEST)
    second = ordinary(first)
    if second is None:
        return None
    after = ordinary(second)
    assert held(after)
    answers = []
    for offer in OFFERS:
        paid = meet(after, offer)
        answers.append(sum(paid) if ordinary(paid) is not None else None)
    return Trial((sum(first), sum(second)), "right" if first[0] > first[1] else "left",
                 after, tuple(answers))


def both_in_reach(after, first):
    # Failure to join a moving slip is enforced by the arithmetic.
    # No player gets a message reporting that a move has failed.
    paid = meet(after, OFFERS[first])
    other = OFFERS[1 - first]
    if held(paid):
        paid = meet(paid, other)
        other = None
    assert ordinary(paid) is not None
    return sum(paid), other


def demonstrate():
    for x, y in product((RIGHT, LEFT), repeat=2):
        t = trial(x, y)
        print(x, y, t)
        if t is not None:
            print("Two spares, first (3,5)", both_in_reach(t.stopped, 0))


if __name__ == "__main__":
    demonstrate()
