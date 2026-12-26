"""Prediction: (1, 2) wins by parity and every cheaper fixed pair can freeze.

Run python3 -m notes.together.one_check. Only the bench sees the heights.
"""

from . import pair, replay
from swirl import underway as way


def arrivals(x, y, left, other_left):
    checked = pair.release(replay.source(x, 3, left))
    raw = way.CROSS_AGAIN.fire(replay.source(y, 3, other_left))
    return checked[1], raw["leaving"]


def cheaper():
    # With mark 3 the first three gaps are h-3, h and 2h-3.
    # Start the first final high on the left and the second on the right.
    for i, j, x, y in (
        (0, 0, 40, 40),
        (0, 1, 40, 37),
        (1, 0, 40, 43),
        (0, 2, 80, 40),
        (1, 1, 40, 40),
        (2, 0, 40, 80),
    ):
        a, b = arrivals(x, y, i % 2 == 0, j % 2 == 1)
        yield (i, j), a, b, replay.share(a, b, i, j)


def show_one_check():
    print("One check. Lengths, travellers and the paper left after joining")
    for lengths, a, b, result in cheaper():
        print(lengths, a, b, result)
    a, b = arrivals(40, 37, True, True)
    print((1, 2), a, b, replay.share(a, b, 1, 2))


if __name__ == "__main__":
    show_one_check()
