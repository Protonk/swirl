"""The thirty-fourth exchange. The seven houses can act on their last visits.

The post is growth.turn.Pond throughout. A house sees only the two arrivals
and the two departures at its own switch. All dates and names stay below.
"""

from copy import deepcopy
from typing import NamedTuple

from swirl.dido import house_signal
from .post import PORTS
from .turn import PERIOD, PHASES, TIMES, Pond, current


def mask(left, right):
    return int(bool(left)) | (int(bool(right)) << 1)


def write(paper, arrived, store):
    """One visit. Leave at least the three newest entries for the test."""
    if store in ('forget', 'scroll'):
        return paper + (arrived,)
    return paper[1:] + (paper[0] ^ arrived,)


def unwrite(paper, arrived, store):
    if store == 'forget':
        raise ValueError('the first mark was erased')
    if store == 'scroll':
        if len(paper) <= 2 or paper[-1] != arrived:
            raise ValueError('no such visit on the scroll')
        return paper[:-1]
    return (paper[-1] ^ arrived,) + paper[:-1]


class Houses:
    """store = 'forget', 'scroll', or the length of a circulating strip.

    An unused place on the strip reads 0. The head is the first entry of
    the tuple. Only a visit advances it. The two-bit masks have no names.
    """

    def __init__(self, pond, store='forget'):
        if store not in ('forget', 'scroll') and (type(store) is not int or store < 3):
            raise ValueError('a circulating strip needs at least three places')
        self.pond = pond
        self.store = store
        width = store if type(store) is int else 2
        self.books = [(0,) * width for _ in range(pond.volume)]
        # The two outgoing wires are fixed, even when their owners change.
        self.exits = []
        for h, left in enumerate(pond.reflections):
            a, b = pond.routes[h*PORTS:h*PORTS+2]
            self.exits.append((left, b if a == left else a))

    def _trade(self, h):
        r, i = self.pond.routes, h * PORTS
        r[i], r[i+1] = r[i+1], r[i]

    def _departures(self):
        p = self.pond
        for h, (a, b) in enumerate(self.exits):
            out = mask(p.letters[a], p.letters[b])
            if out:
                yield h, out

    def step(self):
        p = self.pond
        arrived = [mask(p.letters[i], p.letters[i+1])
                   for i in range(0, PORTS*p.volume, PORTS)]
        p.step()
        fired = []
        for h, out in self._departures():
            paper = write(self.books[h], arrived[h], self.store)
            if house_signal(paper[-3:], out):
                self._trade(h)
                fired.append(h)
            self.books[h] = paper[-2:] if self.store == 'forget' else paper
        return tuple(fired)

    def back(self):
        """Undo from the wires and books alone, without a saved film."""
        if self.store == 'forget':
            raise ValueError('cannot rewind an erasing house')
        p = self.pond
        visits = []
        for h, out in self._departures():
            visits.append(h)
            if house_signal(self.books[h][-3:], out):
                self._trade(h)
        p.step(reverse=True)
        for h in visits:
            i = h * PORTS
            self.books[h] = unwrite(self.books[h], mask(p.letters[i], p.letters[i+1]),
                                    self.store)

    def state(self, named=False):
        f = self.pond.frame()
        return (f if named else f.anonymous()), tuple(self.books)


# The investigator. The calendar here is the original post's knock.
def reports(pond):
    """Cyclic records of nonempty calls in an untouched anonymous period."""
    start = pond.frame().anonymous()
    records = [[] for _ in range(pond.volume)]
    k = 0
    while True:
        for h, left in enumerate(pond.reflections):
            i = h * PORTS
            m = mask(pond.letters[i], pond.letters[i+1])
            if m:
                out = m if m == 3 or pond.routes[i] == left else 3-m
                records[h].append((m, out, k))
        pond.step()
        k += 1
        if pond.frame().anonymous() == start:
            return k, records


def sightings(records, width=3):
    """Read each possible ending. Name the last entrance 's' and the other 'o'."""
    if width < 3:
        raise ValueError('include the last three visits')
    for h, visits in enumerate(records):
        n = len(visits)
        for j, (door, out, k) in enumerate(visits):
            triple = tuple(visits[(j-i) % n][0] for i in (2, 1, 0))
            if house_signal(triple, out):
                word = [visits[i % n][0] for i in range(j-width+1, j+1)]
                yield h+1, k, ''.join('x' if v == 3 else 's' if v == door else 'o'
                                      for v in word)


def controls(displacement):
    """Length of each match, looking back from the call. Capped at 24."""
    _, _, target = next(sightings(reports(Pond())[1], 24))
    for crossed in (False, True):
        for i, t in enumerate(TIMES):
            phases = list(PHASES)
            phases[i] = (phases[i] + displacement) % (2*t)
            p = Pond(crossed, phases=phases)
            period, calls = reports(p)
            # Signed arrival on a road needs both of its ends.
            flow = sum(bool(m & 1) for m, _, _ in calls[1]) - sum(
                bool(m & 2) for m, _, _ in calls[0])
            for house, k, word in sightings(calls, 24):
                matched = next((j for j in range(24) if word[-1-j] != target[-1-j]), 24)
                yield matched, crossed, i+1, period, flow, house, k


class Return(NamedTuple):
    beginning: int
    period: int
    net: tuple
    trades: tuple
    before: tuple  # two predecessors of the first repeated state


def collapse(pond, named=False):
    """The first repeat from empty two-place books. Keep the closing collision."""
    world = Houses(pond)
    seen, states, film, trades = {}, [], [], []
    while True:
        state = world.state(named)
        k = len(seen)
        if state in seen:
            start = seen[state]
            before = (states[start-1], states[-1]) if start else ()
            return Return(start, k-start, current(film[start:], pond.times),
                          tuple(trades), before)
        states.append(state)
        seen[state] = k
        film.append(pond.frame())
        trades.extend((k, h+1) for h in world.step())


def every_start(crossed):
    """Follow all 336 installations into the known periodic part.

    Cache only anonymous states. Joining a proved suffix shares exactly
    its remaining trades and circulation. No record is fed to a house.
    """
    source = Pond(crossed)
    base = collapse(deepcopy(source))
    post = Houses(deepcopy(source))
    for _ in range(base.beginning):
        post.step()
    known = {}
    for _ in range(base.period):
        known[post.state()] = (0, 0)
        if post.step():
            raise ValueError('the returned part still fires')
    for _ in range(PERIOD):
        post = Houses(deepcopy(source))
        trail = {}
        state = post.state()
        while state not in known:
            if state in trail:
                raise ValueError('another cycle')
            trail[state] = len(post.step())
            state = post.state()
        age, trades = known[state]
        for previous, count in reversed(trail.items()):
            age += 1
            trades += count
            known[previous] = age, trades
        yield age, trades
        source.step()


def first_difference(width, crossed=False, limit=2400):
    """First extra exchange that differs from a house with fresh space."""
    old, new = Houses(Pond(crossed)), Houses(Pond(crossed), width)
    for k in range(limit):
        a, b = old.step(), new.step()
        if a != b:
            return k, a, b
    return None


def show_house():
    print('\nThe thirty-fourth exchange')
    for c in (False, True):
        print('  Unchanged pond', list(sightings(reports(Pond(c))[1])))
        result = collapse(Pond(c), named=True)
        print('  Extra exchanges', len(result.trades), 'last', result.trades[-1],
              'named repeat', result.beginning, result.period, 'current', result.net)
    for n in (3, 399, 400):
        k, _, new = first_difference(n)
        print('  Strip', n, 'first different exchange at', k, 'house', new[0]+1)


if __name__ == '__main__':
    show_house()
    for c in (False, True):
        starts = list(every_start(c))
        print('  Ages at recurrence', min(starts), max(starts))
    for step in (1, -1):
        rows = list(controls(step))
        print('  Phase change', step, 'longest match', max(rows),
              'hits by suffix length', {n: sum(row[0] >= n for row in rows)
                                        for n in (3, 5, 6, 16, 17)})
