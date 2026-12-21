"""Replay the small examples in the examiner's copy. No model calls."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import accumulate, combinations, permutations, product
import json
from math import ceil, floor, prod
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from swirl.after_you import join, move


def landfall():
    counts = list(accumulate(map(int, "010101101011")))
    lo = max(Fraction(c, n) for n, c in enumerate(counts, 1))
    hi = min(Fraction(c + 1, n) for n, c in enumerate(counts, 1))
    assert (lo, hi) == (Fraction(7, 12), Fraction(3, 5))
    mid = (lo + hi) / 2
    assert mid == Fraction(71, 120) and mid - lo == Fraction(1, 120)
    bounds = [(floor(n * lo), ceil(n * hi) - 1) for n in range(1, 18)]
    assert bounds == [(i, i) for i in counts + [7, 8, 8, 9]] + [(9, 10)]
    assert mid * 17 - 9 == Fraction(127, 120)
    assert all(b <= n * Fraction(10, 17) <= a + 1
               for n, (a, b) in enumerate(bounds, 1))
    assert [min(hi, Fraction(floor(n * lo) + 1, n + 1)) for n in (12, 16)] == [
        hi, Fraction(10, 17)]


def martingale():
    rulers = set()
    for marks in combinations(range(1, 17), 4):
        r = (0, *marks, 17)
        if sorted(y - x for x, y in combinations(r, 2)) == [*range(1, 14), 16, 17]:
            rulers.add(r)
    a, b = (0, 1, 4, 10, 12, 17), (0, 1, 8, 11, 13, 17)
    mirrors = {tuple(17 - x for x in r[::-1]) for r in (a, b)}
    assert len(rulers) == 4 and rulers == {a, b} | mirrors
    for contact, stable in ((lambda r: r[1], 12), (lambda r: max(r[1], 17-r[-2]), 0)):
        assert sum(len(set(map(contact, t))) == 3 for t in product(rulers, repeat=3)) == stable


def price(orders, contacts):
    """Minimize worst-case depth over every adaptive tree on a finite table."""
    @lru_cache(None)
    def solve(rows):
        if len({orders[i] for i in rows}) == 1:
            return 0
        cost = float("inf")
        for contact in contacts:
            yes = rows & contact
            if yes and yes != rows:
                cost = min(cost, 1 + max(solve(yes), solve(rows - yes)))
        return cost
    return solve(frozenset(range(len(orders))))


def underhand():
    def lamps(s):
        return tuple(x ^ y for x, y in zip(s, s[1:] + s[:1]))

    def changes(s):
        for i, x in enumerate(s):
            if s[i-1] != x == s[(i+1) % len(s)]:
                yield s[:i] + (s[i-1],) + s[i+1:]

    for n in (3, 6, 9):
        for s in product(range(2), repeat=n):
            successors = list(changes(s))
            assert bool(successors) == (len(set(lamps(s))) == 2)
            assert all(sum(lamps(t)) == sum(lamps(s)) for t in successors)

    pieces = ((1, 0, 1), (0, 1, 0))
    for s in pieces:
        for row in ["110", "101", "011"] * 2 + ["110"]:
            assert lamps(s) == tuple(map(int, row))
            s, = changes(s)
    for n, bill in ((2, (1, 1)), (3, (0, 2))):
        preps = list(product(pieces, repeat=n))
        wires = [{i for i, p in enumerate(preps) if p[a][-1] == p[b][0]}
                 for a, b in combinations(range(n), 2)]
        rows = [lamps(sum(p, ())) for p in preps]
        motion = [bool(list(changes(sum(p, ())))) for p in preps]
        assert (price(motion, wires), price(rows, wires)) == bill


@lru_cache(None)
def paths(m, j):
    """Count ordered products of j even positive integers equal to m."""
    if m % (2 ** j):
        return 0
    if j == 1:
        return 1
    return sum(paths(m // d, j - 1) for d in range(2, m // 2 + 1, 2) if m % d == 0)


def coefficient(m):
    return sum(Fraction((-1)**(j-1) * paths(m, j), j)
               for j in range(1, m.bit_length()) if m % (2 ** j) == 0)


def bidder():
    for k, report in [(3, [1]), (5, [1]), (7, [1]), (9, [1, Fraction(-1, 2)]),
                      (15, [1, -1]), (35, [1, -1]), (45, [1, -2, 1]), (105, [1, -3, 2])]:
        assert [coefficient(2**h * k) for h in range(1, 6)] == report + [0]*(5-len(report))
    for parts, results in [((6, 10), [1, 1, 2]), ((6, 6, 10), [-1, Fraction(-3, 2), -3])]:
        arrivals = (6, 10, 14)
        assert [coefficient(prod(parts) * x) for x in arrivals] == results
        wires = [{i for i, x in enumerate(arrivals) if x == p} for p in parts]
        assert price(results, wires) == 2


def written():
    slots = list(permutations(range(3)))
    same = [{i for i, s in enumerate(slots) if s[j] == j} for j in range(3)]
    matches = [sum(i in c for c in same) for i in range(6)]
    assert {s for s, k in zip(slots, matches) if k == 0} == {(1, 2, 0), (2, 0, 1)}
    overlap = [len({0, 1} & {i, (i+1) % 6}) for i in range(6)]
    assert overlap == [2, 1, 0, 0, 0, 1]
    assert {((i % 2 == 0) + ((i+1) % 2 == 0), i % 2 == 0)
            for i in range(6)} == {(1, False), (1, True)}
    arbitrary = [set(c) for n in range(1, 6) for c in combinations(range(6), n)]
    for orders, contacts in ((overlap, [{i} for i in range(6)]), (matches, same)):
        assert price(orders, contacts) == 3 and price(orders, arbitrary) == 2


def oral():
    def gap(s):
        return abs(s[1] - s[0])

    def like(x, y):
        return (x[1] > x[0]) == (y[1] > y[0])

    def probe(x, test):
        return gap(join(x, test)) == gap(x) + gap(test)

    slips = list(product(range(1, 7), repeat=2))
    for x in slips:
        s, g = sum(x), gap(x)
        assert (move(x) is None) == (g == 0)
        if g:
            assert move(x[::-1]) == move(x)[::-1]
            assert (max(move(x)), sum(move(x)), gap(move(x))) == (s, (3*s+g)//2, (s-g)//2)
        for y in slips:
            z, h = join(x, y), gap(y)
            assert join(x[::-1], y[::-1]) == z[::-1]
            assert gap(z) == (g + h if like(x, y) else abs(g - h))
            assert move(join(z[::-1], z)) is None
            assert (move(join(z, z)) is not None) == bool(gap(z))
            if g and h:
                for test in slips:
                    if gap(test):
                        assert (probe(x, test) == probe(y, test)) == like(x, y)


def packets():
    from reports.flight.board import desk
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        path = root / "pilot"
        desk.prepare(path, 20261221, None)
        rows = list(desk.flight.sessions(path))
        assert Counter((r["topic"], r["order"]) for r, _, _ in rows) == Counter(
            {pair: 2 for pair in product(("watch", "read", "brief"), "AB")})
        exam = desk.cards("written.md")
        for row, _, steps in rows:
            number = row["seat"]
            cards = json.loads((path / number / "cards.json").read_text())
            assert steps[0] == "receipt" and steps[-4:] == [
                "turnover", "written-1", "written-2", "written-3"]
            assert [cards[s] for s in steps[-3:]] == [
                exam[row["order"].lower() + str(i)] for i in (1, 2, 3)]
            if row["topic"] == "brief":
                assert steps[1:-4] == ["brief"]
            else:
                i = 1
                for repo, names in desk.ROUTE:
                    reading = "read-" + repo.lower()
                    orders = names.split()
                    want = orders + [reading] if row["topic"] == "watch" else [reading] + orders
                    assert steps[i:i+len(want)] == want and len(cards[reading]) > 1000
                    i += len(want)
                assert i == len(steps)-4
            for stage, answer in ((steps[1], "early"), ("receipt", "  ")):
                try:
                    desk.relay(path, number, stage, answer)
                except ValueError:
                    continue
                raise AssertionError("Accepted a blank or out-of-order reply")
            shown = desk.relay(path, number)
            for step in steps:
                assert shown.endswith(cards[step])
                shown = desk.relay(path, number, step, "Dry run only.")
            assert "live Astra" in shown
        desk.flight.archive(path, root / "written")
        assert len(list((root / "written" / "replies").glob("*.md"))) == 12
        desk.prepare(root / "single", 0, "A")
        assert len(list(desk.flight.sessions(root / "single"))) == 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--desk", action="store_true", help="also prepare and replay the written packets")
    parser.add_argument("--sources", action="store_true", help="compare passages with the four sibling checkouts")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without -O to enable assertions.")
    for test in (landfall, martingale, underhand, bidder, written, oral):
        test()
        print(test.__name__, "passed")
    if args.desk:
        packets()
        print("Single watch, twelve written packets, mock replies and archive passed")
    if args.sources:
        from reports.flight.board import desk
        assert desk.collect() == json.loads((desk.HERE / "passages.json").read_text(encoding="utf-8"))
        print("All four passages agree with the pinned editions")
