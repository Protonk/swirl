"""Prediction. Local delivery order can change which operation is next
without changing the papers left behind. The two ends of one earlier
meeting should prepare the later one even when its large mark varies.

Only this bench chooses inputs, counts orders and compares histories.
"""

from collections import Counter
from functools import lru_cache
from itertools import product

from swirl import slips, underway as way
from . import controls


def embark(one, two, visitor):
    """The same traveller has already moved when we supply the other six."""
    stock = way.START.fire({"start": (7, 2)})
    stock.update(one=one, two=two, visitor=visitor,
                 seed=(1, 2), lead=(1, 2), helper=(1, 2))
    return stock


def deal(k=34, reverse=False):
    """A matching deal for replay. The independent census below also keeps misses."""
    s = (k, 3) if reverse else (3, k)
    return embark((k-4, 1), (k-1, 1), s)


def play(stock, *names):
    for name in names:
        stock = way.STATIONS[name].fire(stock)
        if stock is None:
            raise ValueError(f"No inputs for {name}")
    return stock


def outcomes(stock):
    """Every enabled order to exhaustion. Return counts per final stock."""
    @lru_cache(maxsize=None)
    def walk(items):
        here = dict(items)
        counts = Counter()
        for station in way.STATIONS.values():
            after = station.fire(here)
            if after is not None:
                counts.update(walk(tuple(sorted(after.items()))))
        return counts or Counter({items: 1})
    return walk(tuple(sorted(stock.items())))


def supply(limit=12):
    """No placement chosen to match. Keep all offers, including misses."""
    census = Counter()
    for m, n in product(range(2, limit+1), repeat=2):
        for k in range(4, limit+2):
            for visitor in ((3, k), (k, 3)):
                before = embark((m, 1), (n, 1), visitor)
                rest = way.run(before)
                matched = {m+1, n+1} == {k-3, k}
                assert ("joined" in rest) == matched
                if matched:
                    assert way.CROSS_AGAIN.fire(rest) is not None
                    census["both"] += 1
                else:
                    assert len(rest) == 7 and "passed" in rest
                    census["waiting"] += 1
    return census


def crossed(first, second):
    """Actually exchange the two joint papers, leaving both workers in place."""
    prepare = ("first", "second", "meeting")
    a, b = play(first, *prepare), play(second, *prepare)
    a["joint"], b["joint"] = b["joint"], a["joint"]
    return way.run(a), way.run(b)


def imitation():
    """Erased 6, 4 and 1. Both meetings work. The visitor still leaves with 147."""
    return embark((28, 6), (4, 31), (1, 35))


def reflections(rest):
    return tuple(slips.image(max(rest[key]), min(rest[key])) for key in ("joined", "leaving"))


def show_underway():
    controls.check()
    print("Could a traveller already under way keep either appointment?")
    for rev in (False, True):
        opening = deal(reverse=rev)
        results = outcomes(opening)
        assert len(results) == 1
        rest = way.run(opening)
        full = way.run(opening, way.WITH_RETURN)
        print("  incoming", opening["visitor"], "orders", sum(results.values()),
              "survivors", rest, "reflections", reflections(rest),
              "after returning", full)
    print("  independent arrivals", dict(supply()))
    print("  keep the 31, change the erased entry",
          way.run(embark((29, 2), (33, 1), (3, 34))))
    print("  exchange the joint papers between 76 and 78", crossed(deal(), deal(35, True)))
    other = way.run(imitation())
    print("  another 147", other, "reflections", reflections(other))
    mixed, _ = crossed(deal(), imitation())
    print("  after crossing the two identical joints", mixed, "reflections", reflections(mixed))


if __name__ == "__main__":
    show_underway()
