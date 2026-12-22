"""Replay the two written commissions, fixed outside worker and Luna’s question."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from swirl.dido import heard_nine
from swirl.nine import listen, spend_spare
from swirl.slips import join, move


def deal(x, k, join_first):
    traveller, spare = (x, 7 - x), (k, k)
    if join_first:
        return move(join(traveller, spare))
    return join(move(traveller), spare)


def check():
    old, extended, contact = (defaultdict(set) for _ in range(3))
    for x, k, first in product(range(1, 7), (1, 2), (False, True)):
        delivery = deal(x, k, first)
        if k == 1:
            assert delivery == spend_spare((x, 7 - x), first)
        words = tuple(listen(delivery, 2))
        a, b = words
        if k == 1:
            old[a].add(first)
            assert heard_nine(a, b) == first
        extended[words].add(first)
        # The supplier answers "is the spare (2,2)?" before consumption.
        contact[(words, k == 2)].add(first)
        assert b - a == (7 + 2*k if first else 7 + k)

    assert old == {13: {False}, 14: {False, True}, 15: {False, True}, 16: {True}}
    assert len(extended) == 10
    assert {w for w, orders in extended.items() if len(orders) > 1} == {(15, 24), (16, 25)}
    assert all(len(orders) == 1 for orders in contact.values())
    # The same ordered delivery fixes the whole future under further moves.
    assert deal(2, 1, True) == deal(3, 2, False) == (9, 6)
    assert tuple(listen((9, 6), 3)) == (15, 24, 39)
    assert deal(5, 1, True) == deal(4, 2, False) == (6, 9)
    assert deal(6, 1, True) == deal(5, 2, False) == (7, 9)


def further_join():
    # Oral 28. One outside worker stays fixed throughout.
    outside = (3, 19)
    for original, expected in (((1, 2), (45, 45)), ((2, 1), (29, 61))):
        left, right = original, original
        assert tuple(listen(left, 5)) == (3, 5, 8, 13, 21)
        for _ in range(5):
            left, right = move(left), move(right)
        assert (left[0] > left[1]) == (right[0] > right[1])
        assembly = join(left, right)
        assert (sum(assembly), abs(assembly[0] - assembly[1])) == (68, 16)
        assert join(assembly, outside) == expected
        assert (move(expected) is None) == (original == (1, 2))


def chair():
    # Oral 54–56. Compare the instruction with the actual enabled switches.
    for size in (3, 4):
        trials = 0
        for bits in product((0, 1), repeat=size):
            if size == 4 and (bits[0] == bits[1] or bits[1] == bits[2]):
                continue
            switches = tuple(x for b in bits for x in (b, 1-b, b))
            sites = [i for i, x in enumerate(switches)
                     if switches[i-1] != x == switches[(i+1) % len(switches)]]
            if size == 3:
                assert sites
            else:
                assert sites == ([8, 11] if bits[2] == bits[3] else [])
            trials += 1
        assert trials == (8 if size == 3 else 4)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    check()
    further_join()
    chair()
    print("12 old and 24 extended preparations checked. Two collisions, both separated by one contact.")
