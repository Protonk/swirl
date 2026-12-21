"""Replay Sol's turnover and both examiners' arithmetic on watch 01."""

from functools import reduce
from itertools import combinations, product
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from reports.flight.board.check import price
from swirl.after_you import join, move


def lamps(s):
    return tuple(a ^ b for a, b in zip(s, s[1:] + s[:1]))


def contacts(states):
    return [{i for i, s in enumerate(states) if s[a] == s[b]}
            for a, b in combinations(range(len(states[0])), 2)]


def cut_rings(n):
    ends = list(product((0, 1), repeat=n))
    reports = []
    moving = []
    for bits in ends:
        s = tuple(x for b in bits for x in (b, 1-b, b))
        row = lamps(s)
        edges = tuple(a ^ b for a, b in zip(bits, bits[1:]))
        seams = edges + (sum(edges) % 2,)
        assert row == tuple(x for e in seams for x in (1, 1, e))
        reports.append(row)
        legal = []
        for i, x in enumerate(s):
            can = s[i-1] != s[(i+1) % len(s)] and s[i-1] != x
            assert can == (row[i-1] == 1 and row[i] == 0)
            if can:
                t = s[:i] + (s[i-1],) + s[i+1:]
                after = list(row)
                after[i-1], after[i] = 0, 1
                assert lamps(t) == tuple(after)
                legal.append(i)
        moving.append(bool(legal))
    assert all(moving) == bool(n % 2)
    assert len(set(reports)) == 2**(n-1)
    if n <= 6:
        wires = contacts(ends)
        assert price(moving, wires) == (0 if n % 2 else n-1)
        assert price(reports, wires) == n-1
    return len(ends)


def replay():
    def gauge(x):
        return sum(x), abs(x[0] - x[1])

    third = (11, 6)
    for a, b, last in [((3, 5), (2, 4), (25, 15)), ((5, 3), (4, 2), (20, 20))]:
        assert (gauge(a), gauge(b)) == ((8, 2), (6, 2))
        assert (a[0] < a[1]) == (b[0] < b[1])
        joined = join(a, b)
        assert gauge(joined) == (14, 4)
        stepped = move(joined)
        assert max(stepped) == 14 and gauge(stepped) == (23, 5)
        assert join(stepped, third) == last
        assert (move(last) is None) == (last == (20, 20))


def dispatch(sides):
    """Astra's order for six equal nonzero gaps, using equality alone."""
    same = [i for i in (0, 2, 4) if sides[i] == sides[i+1]]
    if len(same) == 2:
        return sides[same[0]] == sides[same[1]]
    return bool(same)


def bench(weights):
    settings = list(product((1, -1), repeat=len(weights)))
    moving = []
    for s in settings:
        gap = abs(sum(w*b for w, b in zip(weights, s)))
        if len(weights) == 4:
            answers = tuple(s[0] == x for x in s[1:])
            assert (gap == 0) == (answers == (False, False, True))
            assert (gap != 0) == (s[0] != s[3] or s[0] == s[1] or s[0] == s[2])
        else:
            assert dispatch(s) == (gap != 0)
        moving.append(gap != 0)
    return moving.count(False), price(moving, contacts(settings))


def handoff():
    before = [(9, 3)] * 3 + [(3, 9)] * 3
    after = [(7, 5)] + before[1:]
    assert [sum(s) for s in before] == [sum(s) for s in after]
    assert [x > y for x, y in before] == [x > y for x, y in after]
    assert reduce(join, before) == (36, 36)
    assert reduce(join, after) == (34, 38)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    count = sum(cut_rings(n) for n in range(2, 9))
    assert count == 508
    print("All 508 cut preparations through eight triples. Optimal prices through six.")
    replay()
    print("One log. One fixed worker. One moving and one resting result.")
    for weights, expected in [((1, 2, 3, 4), (2, 3)), ((1,) * 6, (20, 4))]:
        rest, cost = bench(weights)
        assert (rest, cost) == expected
        print(weights, rest, "resting preparations. Worst price", cost)
    handoff()
    print("Uncertified supply. The changed gap is four.")
