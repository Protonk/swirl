"""Replay The Dark Window. Each tick supplies one bit for the house in view."""

from collections import Counter
from itertools import combinations

from .dido import pond_steps


WINTER = "1 - 3 4 5 6 7 1 - 3 4 5 6 7 1 - 3 45 6 7 1".split()
GIFT = "- 3 4 5 6 7 1".split()
ORDER = "3456712"


def observations(lines):
    return tuple(h in line for line in lines for h in ORDER)


def clocks(bits, period):
    """Enumerate one stay per house, including a stay across the seam.

    Lift the labels to integers. Exactly seven advances including the closing
    step make every solution a single clockwise circuit of positive stays.
    """
    allowed = [set(range(1, 8)) for _ in range(period)]
    for t, dark in enumerate(bits):
        h = int(ORDER[t % 7])
        if dark:
            allowed[t % period].intersection_update({h})
        else:
            allowed[t % period].discard(h)

    def visit(path):
        if len(path) == period:
            if path[-1] - path[0] in (6, 7):
                yield "".join(str((v - 1) % 7 + 1) for v in path)
            return
        for v in (path[-1], path[-1] + 1):
            if v <= path[0] + 7 and (v - 1) % 7 + 1 in allowed[len(path)]:
                yield from visit(path + [v])

    for start in sorted(allowed[0]):
        yield from visit([start])


def watch(clock):
    """One joint period for seven houses and a coprime clock."""
    return tuple(h == clock[t % len(clock)] for t, h in enumerate(ORDER * len(clock)))


def lines(bits, cut=0):
    """Recut the circular record without taking any new readings."""
    tape = [ORDER[t % 7] if marked else "" for t, marked in enumerate(bits)]
    tape = tape[cut:] + tape[:cut]
    return ["".join(tape[i:i + 7]) or "-" for i in range(0, len(tape), 7)]


def supper(nights):
    guest = 1
    for night in range(1, nights + 1):
        if night == 18:
            yield "45"
            guest = 6
        else:
            yield "-" if guest == 2 else str(guest)
            guest = guest % 7 + 1


def main():
    bits = observations(WINTER)
    ones = [t for t, mark in enumerate(bits) if mark and ORDER[t % 7] == "1"]
    assert ones == [5, 54, 103, 145]
    assert [pond_steps(bits[a:b + 1]) for a, b in zip(ones, ones[1:])] == [7, 7, 7]
    print("Steps from first to last sighting:", pond_steps(bits))
    print("Joint light counts through night 27:")
    for a, b in ("12", "23", "13"):
        print(a + b, sum(a not in r and b not in r for r in WINTER + GIFT[:-1]))

    # The last two sightings at 1 give P <= 42 + 6. Fit before opening the gift.
    candidates = [c for p in range(7, 49) for c in clocks(bits, p)]
    assert len(candidates) == 6 and {len(c) for c in candidates} == {47}
    print("First ticks by house and the seven predicted lines:")
    for c in candidates:
        starts = [next(t for t, v in enumerate(c) if v == h and c[t - 1] != h)
                  for h in "1234567"]
        print(starts, *lines(watch(c))[21:28])

    for j, line in enumerate(GIFT, 21):
        candidates = [c for c in candidates if lines(watch(c))[j] == line]
        print("After night", j + 1, "remaining", len(candidates))
    clock, = candidates
    tape = watch(clock)
    print("Stays:", *(clock.count(h) for h in "1234567"))
    print("All 47 nights:", *lines(tape))
    print("First difference from supper:", next(
        n for n, (a, b) in enumerate(zip(lines(tape), supper(47)), 1) if a != b))
    for cut, start in enumerate(ORDER):
        rows = lines(tape, cut)
        pairs = Counter("".join(edge) for r in rows for edge in combinations(r, 2))
        print("Start", start, "blanks", rows.count("-"), "pairs", dict(pairs))
    for s, dark in enumerate(clock):
        visits = [ORDER[t % 7] for t in range(s, len(tape), 47) if tape[t]]
        assert visits == [dark]
    print("The seven readings recover each of the 47 phases.")


if __name__ == "__main__":
    main()
