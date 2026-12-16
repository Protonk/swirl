"""Score retirements with the actual penny post and an independent walk."""
from collections import Counter
from fractions import Fraction as Q
from itertools import groupby, islice, product
from math import ceil, floor
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl.clocks import walk
from swirl.dido import door_bounds, meeting_points
from growth.returns import ALICE, DIDO, MOVED, appointments, pennies

BALANCE = Q(5, 3)
THRESHOLD = Q(1280, 729)


def film(y, length):
    """Rows at departure. First row is launch, never a retirement."""
    start = Q(1)
    a = d = order = False
    calls = appointments(y)
    post = pennies(appointments(y))
    for end, _ in walk(length):
        x, z = next(calls)
        new, _, _ = next(post)
        assert (a != d) == (ALICE < start < y)
        assert new == (a ^ d ^ (z if order else x) ^ True)
        yield order, x, z, new, a, d, start
        a, d, start, order = a ^ x, d ^ z, end, new


def price(rows):
    # A local rule is one Boolean table per door indexed by (order, visitor).
    # Rejecting every table on a finite prefix is a lower bound even with memory.
    demands = {(q, x, z, new) for q, x, z, new, *_ in rows[1:]}
    return sum(all((t[2*q+x] == t[4+2*q+z]) == new for q,x,z,new in demands)
               for t in product((False, True), repeat=8))


def common_block(n, same_date):
    """Can both player doors give the same n orders? Test every starting arc."""
    if n < 7:
        raise ValueError("need at least one Alice order")
    size = n + 5
    points = sorted(meeting_points(size))
    points.extend([2*x for x in points])

    def gap_fits(ratio):
        return any(points[i+1]*ratio.denominator > points[i]*ratio.numerator
                   for i in range(size))

    if same_date:
        return gap_fits(MOVED/DIDO)
    short, long = DIDO/BALANCE, MOVED/BALANCE
    if gap_fits(long):  # no hits in either world
        return True
    j = 1
    for i in range(1, size+1):
        # Take the longest block beginning at i that fits the short arc.
        # The first point outside it can only move forward as i advances.
        while points[j]*short.denominator < points[i]*short.numerator:
            j += 1
        if points[j]*long.denominator > points[i-1]*long.numerator:
            return True
    return False


def longest():
    """Witness the lower bounds on the post. Exclude one more at any phase."""
    cases = ((54057, 54057, 8280), (1269, 54057, 11357))
    length = max(max(i, j)+n+1 for i, j, n in cases)
    left, right = ([order for order, *_ in islice(pennies(appointments(y)), length)]
                   for y in (DIDO, MOVED))
    for i, j, n in cases:
        assert left[i:i+n] == right[j:j+n]
        assert left[i+n] != right[j+n]
        assert common_block(n, i == j)
        assert not common_block(n+1, i == j)
        print("Skip", i, "and", j, "orders. Longest agreement:", n)
        if i != j:
            lo, hi = door_bounds(left[i:i+n], only_sixes=True)
            assert lo < DIDO < MOVED < hi
            assert door_bounds(left[i:i+n+1], only_sixes=True)[1] < MOVED
            assert door_bounds(right[j:j+n+1], only_sixes=True)[0] > DIDO


def check():
    print("Door, surviving tables, runs, lower and upper labels in millionths")
    print("Indented rows give retirement, old order, Eve at A/D, new order, old A/D faces")
    for y in (Q(10,7), Q(8,5), BALANCE, Q(17,10), DIDO, Q(1751,1000),
              THRESHOLD, Q(44,25), Q(1767,1000)):
        rows = list(film(y, 97+4096))
        possible = price(rows[:4097])
        assert bool(possible) == (y == BALANCE)
        tape = [r[3] for r in rows]
        # The stranger gets only a clip of consecutive announcements.
        clip = tape[97:]
        runs = [(q, len(list(g))) for q, g in groupby(clip)]
        counts = Counter(n for q, n in runs[1:-1] if q)
        low, high = door_bounds(clip)
        assert low <= y <= high
        allowed = {1} if y < BALANCE else set() if y == BALANCE else {6} if y <= THRESHOLD else {6,11}
        assert set(counts) == allowed
        if y == BALANCE:
            assert not any(tape)
        unit = 10**6
        print(y, possible, dict(counts), floor(low*unit), ceil(high*unit))
        if y in (DIDO, BALANCE, Q(8,5)):
            for k in ((3,27,38) if y == DIDO else (1,2,3,6,8)):
                print("  ", k, *map(int,rows[k][:6]))
    longest()


if __name__ == "__main__":
    check()
