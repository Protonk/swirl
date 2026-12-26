"""Print one offline film of the table experiment. Run python3 -m swirl.openwork."""

import heapq
import json
from itertools import count
from pathlib import Path

from .after_you import move
from .tables import arrive

HERE = Path(__file__).resolve().parents[1] / "figures" / "openwork"
OUTPUT = HERE / "index.html"
COLUMNS, ROWS = 12, 4
COUNT = COLUMNS * ROWS * 12
UNIT = 100 * 2**32     # Exact integer dates, including every fraction of a delay.
END = 58 * UNIT
LEAD = 32 * 2**32


def draws():
    """The original take used two draws per triangle for the glaze first."""
    state = 787
    for _ in range(2*COUNT):
        state = (1664525*state + 1013904223) % 2**32
    while True:
        state = (1664525*state + 1013904223) % 2**32
        yield state


def addresses():
    e, y = 8, 5
    for _ in range(COUNT):
        yield e, y
        e, y = 2*e + y, e + y


def record():
    """Index each visit by the number actually written. Nothing sees the folds.

    A row starts with the side of the seated guest's larger entry. Visits after
    that carry a date and an action. Cuts include both return delays and the
    onward journey. A pass through a spent table needs just the journey.
    """
    rng = draws()
    queue, serial = [], count()
    tables, rows, index = {}, [], {}

    def send(t, slip):
        if t <= END:
            heapq.heappush(queue, (t, next(serial), slip))

    def travel(t, slip):
        delay = 115 * 2**32 + 78 * next(rng)
        # Halfway across the edge this guest says an odd-indexed Fibonacci
        # number. None has a table. Schedule the addition on the far side.
        assert sum(slip) not in index
        send(t + delay, move(slip))
        return delay

    gap = 3
    for i, (e, y) in enumerate(addresses()):
        index[e] = i
        tables[e] = None
        left = 100 * next(rng) < 84 * 2**32
        seated = (e-y, y) if left else (y, e-y)
        arrive(seated, tables)
        rows.append(["left" if left else "right"])
        gap -= 1
        if not gap:
            send(1000 * next(rng), seated[::-1])
            gap = 10 + 15 * next(rng) // 2**32

    while queue:
        t, _, slip = heapq.heappop(queue)
        e = sum(slip)
        if e not in index:  # Past the last tile.
            continue
        row = rows[index[e]]
        present = e in tables
        free = arrive(slip, tables, split=True)
        if not present:
            row.append((t, "pass", travel(t, free[0])))
        elif not free:
            row.append((t, "left" if tables[e][0] == e else "right"))
        elif len(free) == 1:
            # This exit goes on between the Fibonacci words (notes/MEETINGS.md).
            row.append((t, "spent"))
        else:
            a, b, away = free
            l = 255 * 2**32 + 340 * next(rng)
            r = 170 * 2**32 + 480 * next(rng)
            assert sum(a) not in index
            send(t + l, move(a))
            send(t + r, b)
            row.append((t, "cut", l, r, travel(t + LEAD, away)))
    return rows


def standalone():
    film = dict(unit=UNIT, start=11, end=END//UNIT, lead=LEAD,
                columns=COLUMNS, rows=ROWS, visits=record())
    template = (HERE / "film.html.in").read_text(encoding="utf-8")
    data = json.dumps(film, separators=(",", ":"))
    return template.replace("/* SCORE */", "const score = " + data + ";")


if __name__ == "__main__":
    OUTPUT.write_text(standalone(), encoding="utf-8")
