"""Leave a bit for the next caller. Run python3 -m growth.guests."""

from collections import Counter
from math import gcd
from typing import NamedTuple

from .post import advance, trading_pairs
from .turn import PERIOD, Pond


class Guests:
    """A bit at each stop and one per letter. Zero means no letter.

    The signs carry the bits. The referee can give them distinct magnitudes
    to follow them. The rule only tests occupancy and reverses signs.
    """

    def __init__(self, post):
        self.routes = post.routes.copy()
        self.volume = post.volume
        self.frozen = getattr(post, 'frozen', False)
        self.mail = [int(bool(a)) for a in post.letters]
        self.ink = [1] * len(self.routes)

    def _swap(self):
        for i, bit in enumerate(self.mail):
            if bit:
                self.mail[i], self.ink[i] = self.ink[i], bit

    def _turn(self):
        if not self.frozen:
            for a, b in trading_pairs(self.routes, self.mail, self.volume):
                self.ink[a] *= -1
                self.ink[b] *= -1

    def step(self, reverse=False):
        if not reverse:
            self._swap()
            self._turn()
        self.mail, count = advance(self.routes, self.mail, self.volume, reverse, self.frozen)
        if reverse:
            self._turn()
            self._swap()
        return count


# The referee reads one complete return of the anonymous pond.
class Circuit(NamedTuple):
    path: tuple       # (opening location number, sign applied on its next move)
    turns: int        # signed crossings of the closing road
    sign: int

    def copies(self, count):
        """Repeat the village. A circuit visits the next copy by its net turns."""
        if count < 1:
            raise ValueError('give the pond at least one village')
        many = gcd(count, self.turns)
        laps = count // many
        return many, len(self.path)*laps, self.sign**laps


def locations(pond, post):
    """Only the stops in use on the pond. Exclude the inert padding ports."""
    for i in sorted(pond.place):
        yield post.ink, i
        if post.mail[i]:
            yield post.mail, i


def circuits(crossed=False, copies=1):
    pond = Pond(crossed, copies)
    post = Guests(pond)
    for label, (bits, i) in enumerate(locations(pond, post), 1):
        bits[i] = label
    # Charge a crossing when a bit lands at the far or near end of the last road.
    r = pond.volume-1
    at = {phase: i for i, (road, phase) in pond.place.items() if road == r}
    turns = Counter()
    for _ in range(PERIOD):
        post.step()
        turns[abs(post.mail[at[pond.times[r]]])] += 1
        turns[abs(post.mail[at[0]])] -= 1
    assert post.routes == pond.routes
    assert list(map(bool, post.mail)) == list(map(bool, pond.letters))
    to = {}
    for dest, (bits, i) in enumerate(locations(pond, post), 1):
        to[abs(bits[i])] = dest, (1 if bits[i] > 0 else -1)
    assert set(to) == set(range(1, len(to)+1))
    while to:
        j = next(iter(to))
        path = []
        sign, winding = 1, 0
        while j in to:
            k, factor = to.pop(j)
            path.append((j, factor))
            winding += turns[j]
            sign *= factor
            j = k
        assert j == path[0][0]
        yield Circuit(tuple(path), winding, sign)


def best_opening(crossed=False, copies=1):
    """Satisfy every step of each circuit except possibly the closing one."""
    pond = Pond(crossed, copies)
    post = Guests(pond)
    places = list(locations(pond, post))
    for cycle in circuits(crossed, copies):
        bit = 1
        for j, factor in cycle.path:
            bits, i = places[j-1]
            bits[i] = bit
            bit *= factor
    return post


def show_guests():
    print("\nA bit for the next caller")
    rows = list(circuits())
    print("  Circuits (periods, turns, sign):", dict(Counter(
        (len(c.path), c.turns, c.sign) for c in rows)))
    for n in range(1, 5):
        misses = sum(m for m, _, s in (c.copies(n) for c in rows) if s < 0)
        print("  Villages", n, "fewest bits differing on return", misses)


if __name__ == "__main__":
    show_guests()
