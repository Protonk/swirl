"""Replay Fable's visit with the moves from After you.

Run python3 reports/fable-06/boxes.py from the Swirl root.
"""

from collections import Counter
from functools import reduce
from itertools import islice, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl.after_you import join, move, replies, write


RIGHT = (3, 5)
LEFT = (5, 3)
CHAIR = join(move(RIGHT), RIGHT)


def box(right, left):
    return reduce(join, [RIGHT] * right + [LEFT] * left, CHAIR)


def with_blank():
    return join(box(1, 1), reduce(join, [(1, 1)] * 4))


def ballots():
    """The investigator knows the counts and checks the promised readings."""
    for right, left in product(range(31), repeat=2):
        start = box(right, left)
        first, second = islice(replies(start), 2)
        n = right + left
        assert first == 8 * n + 21
        assert second - first - (3 * n + 10) == max(2 * right, 2 * left + 1)
        a, b = write("...", start)
        assert a - b == (first if right > left else -first)

    twice = [write("..", box(r, 3 - r)) for r in range(4)]
    for r in reversed(range(4)):
        print(r, "right", box(r, 3 - r), "after two", twice[r], "after three", move(twice[r]))

    for a, b, expected in [
        ([twice[2]] * 2, [twice[0]], (161, 181)),
        ([twice[2]] * 8, [twice[0]] * 7, (857, 859)),
        ([twice[2]] * 9, [twice[0]] * 8, (973, 972)),
        ([twice[1]] * 24, [twice[3]] * 23, (2691, 2690)),
        ([twice[1]] * 25, [twice[3]] * 24, (2805, 2805)),
    ]:
        result = reduce(join, a + b)
        assert result == expected
        print(len(a), "against", len(b), result, "says", list(islice(replies(result), 2)))


def catch(slip, stock):
    """One replacement spends a matching stationary pair in the same action."""
    moved = move(slip)
    word = max(moved)
    if word in stock:
        stock.remove(word)
        moved = join(moved, (word, word))
    return moved, word


def roads():
    for right, target in enumerate([71, 69, 68, 70]):
        slip = box(right, 3 - right)
        stock = {68, 69, 70, 71, 249}
        heard = []
        for _ in range(2):
            slip, word = catch(slip, stock)
            heard.append(word)
        assert heard == [45, target]
        assert list(islice(replies(slip), 2)) == [45 + 3 * target, 45 + 5 * target]
        slip, third = catch(slip, stock)
        assert (249 not in stock) == (right == 2)
        fourth = next(replies(slip))
        assert fourth > max(stock)
        if right == 2:
            assert fourth == 883
        print(right, "right", heard + [third, fourth], "remaining", sorted(stock))


def sit(slip, tables):
    """Fable's alternative to catch. A table is empty (None) or holds a slip."""
    moved = move(slip)
    word = max(moved)
    if word not in tables:
        return moved
    if tables[word] is None:
        tables[word] = moved
        return None
    together = join(join(tables.pop(word), moved), (word, word))
    a, b = together
    if a != b:
        return together
    assert a not in tables  # One table per address in these trials.
    tables[a] = None
    return None


def orders(movers, tables, limit):
    """Try every order. Omit tails past the last possible meeting in each trial."""
    done = True
    for i, slip in enumerate(movers):
        if sum(slip) > limit:
            continue
        done = False
        rest = movers[:i] + movers[i + 1:]
        waiting = tables.copy()
        result = sit(slip, waiting)
        if result is not None:
            rest.append(result)
        yield from orders(rest, waiting, limit)
    if done:
        yield movers, tables


def meetings():
    genuine = box(2, 1)
    blank = with_blank()
    assert genuine == blank[::-1] == (22, 23)
    assert join(move(genuine), move(blank)) == (68, 68)
    assert join(move(genuine), move(genuine)) == (90, 46)

    for vote in (genuine, blank):
        for live, tables in orders([vote, genuine], {45: None}, 45):
            if vote == genuine:
                assert live == [(135, 91)] and not tables
            else:
                assert not live and tables == {113: None}

        helper = join(RIGHT, (109, 109))
        for live, tables in orders([vote, genuine, helper], {45: None, 226: None}, 226):
            if vote == genuine:
                assert live == [(587, 566)] and not tables
            else:
                assert not live and tables == {113: None, 226: (226, 114)}

    caller = join(move(RIGHT), (50, 50))
    counts = Counter()
    for live, tables in orders([genuine, blank, caller, caller], {45: None}, 113):
        if 113 not in tables:
            assert live == [(229, 339)]
            counts["both seated"] += 1
        else:
            assert live == [(58, 113)] * (2 if tables[113] is None else 1)
            counts["both early" if tables[113] is None else "one early"] += 1
    assert counts == {"both seated": 4, "both early": 12, "one early": 8}
    print("At the new table for 113", dict(counts))


def two_answers():
    genuine = box(2, 1)
    helpers = [join(move(RIGHT), (n, n)) for n in (165, 175)]
    for vote, remaining, result in [
        (genuine, {343: (173, 343)}, (909, 954)),
        (with_blank(), {363: (183, 363)}, (744, 1029)),
    ]:
        movers = [vote, box(3, 0)] + helpers
        tables = {45: None, 343: None, 363: None}
        count = 0
        for live, waiting in orders(movers, tables, 363):
            assert live == [result] and waiting == remaining
            count += 1
        assert count == 60
        print(vote, count, "orders all leave", result, "to say", next(replies(result)))


if __name__ == "__main__":
    ballots()
    roads()
    meetings()
    two_answers()
