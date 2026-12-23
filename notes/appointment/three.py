"""No starting table. Stop the census at the first sole remaining slip."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl import slips

OPENING = ((8, 5), (5, 8), (5, 25))


def held(s):
    return s[0] != s[1] and 0 < min(s) and min(s) % 3 == 0


def fits(table, guest):
    return (table[0] == table[1] == max(guest) and held(guest)
            and slips.admissible(table[0], min(guest)))


def actions(stock, guard):
    """Take one move or one join. No actor consults the rest of the stock."""
    for i, s in enumerate(stock):
        if not held(s):
            t = slips.move(s)
            if t is not None:
                yield stock[:i] + (t,) + stock[i+1:], None
    for i, j in combinations(range(len(stock)), 2):
        s, t = stock[i], stock[j]
        out = slips.join(s, t)
        quiet = out[0] == out[1]
        if ((held(s) and held(t) and (quiet or not guard))
                or fits(s, t) or fits(t, s)):
            rest = stock[:i] + stock[i+1:j] + stock[j+1:]
            yield rest + (out,), out[0] if quiet else None


def census(opening=OPENING, guard=True):
    """Count the orders of actual uses. Preserve the table only for scoring."""
    @lru_cache(None)
    def visit(stock, table):
        paths = Counter()
        if len(stock) > 1:
            for after, made in actions(stock, guard):
                paths.update(visit(tuple(sorted(after)), table if made is None else made))
        if not paths:
            paths[table, stock] = 1
        return paths

    return visit(tuple(sorted(opening)), None)


if __name__ == '__main__':
    print('Only balanced pairs', census())
    print('Turn one over', census((OPENING[0][::-1],) + OPENING[1:]))
    print('Accept any pair', census(guard=False))
