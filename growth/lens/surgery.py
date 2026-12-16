"""Cut the present routing diagram. Compare it with an ordinary traveller."""

from typing import NamedTuple, Optional

from .passages import entrances
from .street import (ANNA, LAG, PHASES, STEP, WEST, checkpoint, company,
                     entrance, frames, local_post, orbit, road, state)


class Diagram(NamedTuple):
    through: tuple
    circles: tuple

    def lengths(self):
        return len(self.through), tuple(sorted(map(len, self.circles)))


def diagram(room, x):
    """The directed interval and all remaining circles, including empty ones."""
    unused = set(road(room, x) + orbit(room, x))

    def follow(first, stop):
        route = []
        a = first
        while a in unused:
            unused.remove(a)
            route.append(a)
            town, i = a
            j = room.edits.get(a, room.base[i])
            a = room.destination(town, i, j), j
        assert a == stop
        return tuple(route)

    through = follow(entrance(x), entrance(x+1))
    circles = []
    while unused:
        first = min(unused)
        circles.append(follow(first, first))
    return Diagram(through, tuple(circles))


class Cut(NamedTuple):
    knock: int
    inputs: tuple
    action: str
    lengths: tuple


class Trace(NamedTuple):
    cuts: tuple
    final: Diagram
    walked: tuple
    arrival: Optional[int]
    trapped: bool


def inspect(start, x, phase, incoming, *, lag=None):
    """Anna leaves one knock after the last entrant. Override for a control.
    Compare every frame against the same history without Anna.
    """
    if lag is None:
        lag = 1 + LAG*incoming
    base = local_post(start, x, phase)
    live = local_post(start, x, phase)
    end = STEP + 2*LAG + 1
    ref = frames(base, x, incoming, through=end)
    walk = frames(live, x, incoming, anna=lag, through=end)
    cuts, walked = [], []
    last = {}
    arrival = None
    pending = None
    for (t, old), (u, new) in zip(ref, walk):
        assert t == u
        assert old == [pair for pair in new if pair[1] != ANNA]
        if (t, ANNA) in new:
            arrival = t
        if ANNA in live.mail:
            assert not company(live, ANNA)
            walked.append(live.mail[ANNA])
        letters, wires = state(live)
        letters.pop(ANNA, None)
        assert (letters, wires) == state(base)
        for a in base.mail.values():
            last[a] = t

        shape = diagram(base, x)
        if pending is not None:
            inputs, same, before = pending
            assert len(shape.circles) == before + (1 if same else -1)
            cuts.append(Cut(t-1, inputs, "split" if same else "join", shape.lengths()))
            pending = None
        for (town, _), group in entrances(base).items():
            if len(group) == 2:
                assert pending is None  # at most three letters in the section
                inputs = tuple(sorted(group))
                a, b = ((town, i) for i in inputs)
                same = any(a in c and b in c for c in (shape.through,) + shape.circles)
                pending = inputs, same, len(shape.circles)
        if t == end-LAG:
            settled = state(live)
    # The entire state repeats, including a trapped traveller in the control.
    assert pending is None and state(live) == settled
    assert (arrival is None) == (ANNA in live.mail)
    if lag == 1 + LAG*incoming:
        assert arrival is not None and tuple(walked) == shape.through
        assert all(last[a] == lag+j-1 for j, a in enumerate(walked))
    return Trace(tuple(cuts), shape, tuple(walked), arrival, arrival is None)


def show_surgery():
    start = checkpoint()
    print("Anna starts one knock after the last entrant.")
    print("  town  phase  incoming  surgeries                  final road  circles    lag leaving")
    for x in (WEST, WEST+1):
        for phase in PHASES:
            for incoming in (False, True):
                t = inspect(start, x, phase, incoming)
                cuts = " ".join(f"{c.knock}{c.action[0]}" for c in t.cuts)
                length, circles = t.final.lengths()
                print(f"  {x:4}  {str(phase):5}  {int(incoming):8}  {cuts:26}"
                      f" {length:2}    {str(circles):9}  {t.arrival-STEP}")
    early = inspect(start, WEST+1, 4, True, lag=1)
    print("  Move Anna six knocks earlier, behind Eve at an occupied odd 4.")
    print("  Trapped:", early.trapped, "  Last six slots:", *(i for _, i in early.walked[-6:]))


if __name__ == "__main__":
    show_surgery()
