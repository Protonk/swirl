"""Prediction before trial: both checked leaves of a closed exchange can
supply either vacancy together. Two from three can stop at equality.

Run python3 -m notes.together.pair. Only the bench counts and tracks origins.
"""

from collections import Counter
from functools import lru_cache
from itertools import count, product

from notes.underway.replay import crossed, deal, embark, play
from swirl import slips, underway as way


SHARE = way.paths(0, 0)["share"]


def release(end):
    """The two actual outputs of a checked crossing, or no release."""
    stock = way.CHECKED_CROSS.fire(end)
    if stock is not None:
        return stock["resident"], stock["leaving"]


def three():
    """Keep one delivery home and exchange the other two."""
    donor = embark((11, 23), (34, 3), (3, 37))
    return tuple(map(release, (way.run(deal()), *crossed(deal(), donor))))


def refill(resident, leaving):
    """The actual return feeds the next offer. Only the bench counts."""
    stock = dict(resident=resident, leaving=leaving)
    for n in count(1):
        stock = way.RETURN.fire(stock)
        if stock is None:
            return None
        if "seat" in stock:
            return n, stock


def alternatives(a, b):
    """Spend the join once per independent replay. Leave the other desk alone."""
    for here, other in ((a, b), (b, a)):
        stock = SHARE.fire(dict(a=here[1], b=other[1]))
        yield refill(here[0], stock["leaving"])


def openings(limit):
    """Both orders of every pair of distinct marks attainable in the box."""
    inputs = [(l, r) for l in range(1, limit) for r in range(1, limit-l+1) if l != r]
    for one, two in product(inputs, repeat=2):
        small, large = sorted((sum(one), sum(two)))
        if small == large:
            continue
        for visitor in ((large-small, large), (large, large-small)):
            end = play(embark(one, two, visitor), "first", "second", "meeting")
            erased = one[1], two[1], min(visitor)
            yield end["joint"], end["moving"], erased == (1, 1, 3)


def survey(limit=10):
    """Count ordered pairs with multiplicity. Pool only the joints."""
    stock = way.START.fire({"start": (7, 2)})
    stock.update(seed=(1, 2), lead=(1, 2), helper=(1, 2))

    @lru_cache(None)
    def check(joint, moving):
        return release(way.run(dict(stock, joint=joint, moving=moving)))

    inputs = Counter(openings(limit))
    counts = Counter()
    for (joint, moving, good), n in inputs.items():
        for (other, visitor, also), m in inputs.items():
            a, b = check(other, moving), check(joint, visitor)
            count = int(a is not None) + int(b is not None)
            counts[count] += n*m
            if count == 2:
                assert good and also and min(moving) == min(visitor)
                for trial in alternatives(a, b):
                    assert trial is not None
                    attempts, filled = trial
                    assert attempts <= 2
                    joined = slips.join(filled["resident"], filled["seat"])
                    assert slips.move(joined) is not None
    return sum(inputs.values()), dict(sorted(counts.items()))


def show_pair():
    a, b = map(release, crossed(deal(), deal(34, True)))
    print("Closed exchange:", a, b)
    print("One delivery:", SHARE.fire({"a": a[1]}))
    print("After arrival:", SHARE.fire(dict(a=a[1], b=b[1])))
    print("Separate trials:", *alternatives(a, b))
    a, b, c = three()
    print("Three meetings:", a, b, c)
    print("Before joining:", refill(*b))
    print("After joining:", SHARE.fire(dict(a=a[1], b=b[1])), *alternatives(a, b))
    print("Calls through 10. First hits, then ordered swaps by releases:", survey())


if __name__ == "__main__":
    show_pair()
