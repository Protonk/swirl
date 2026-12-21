"""Replay the relief's timing change and audit the examiner's contact prices."""

from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from reports.flight.board.check import price
from swirl.after_you import join, move


def tomorrow():
    later = (10, 18)
    for original in ((2, 5), (5, 2)):
        assembly = join((3, 3), original)
        early = move(assembly)
        late = move(early)
        assert [sum(p) for p in (assembly, early, late)] == [13, 21, 34]
        assert [abs(a-b) for a, b in (assembly, early, late)] == [3, 5, 8]
        assert move(join(early, later)) is not None
        assert (move(join(late, later)) is None) == (original == (5, 2))


def totals(gaps):
    return [abs(sum(d*s for d, s in zip(gaps, row)))
            for row in product((-1, 1), repeat=len(gaps))]


@lru_cache(None)
def motion(gaps):
    """Turn 19. Each component can still be reversed in one piece."""
    if not gaps or 0 not in totals(gaps):
        return 0

    def compare(i, j):
        rest = gaps[:i] + gaps[i+1:j] + gaps[j+1:]
        a, b = gaps[i], gaps[j]
        return 1 + max(motion(tuple(sorted(rest + ((d,) if d else ()))))
                       for d in (a+b, b-a))

    return min(compare(i, j) for i, j in combinations(range(len(gaps)), 2))


def audit(n):
    # The independent search keeps every original sign vector and can ask
    # any pair of original workers on each branch, even one already asked.
    signs = list(product((-1, 1), repeat=n))
    contacts = [{i for i, row in enumerate(signs) if row[a] == row[b]}
                for a, b in combinations(range(n), 2)]
    count = 0
    for gaps in combinations_with_replacement(range(1, 5), n):
        answers = totals(gaps)
        assert price(list(map(bool, answers)), contacts) == motion(gaps), gaps
        assert price(answers, contacts) == n-1, gaps
        count += 1
    return count


if __name__ == "__main__":
    tomorrow()
    assert motion((1, 2, 3, 4)) == 3 and motion((1, 1, 2, 2)) == 2
    print("One move and two moves against (10,18) checked in both orientations.")
    print(sum(audit(n) for n in range(1, 6)), "gap lists checked against every adaptive choice.")
