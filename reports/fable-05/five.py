"""Test the last suggestions of both visitors on the post, without random draws.

Run python3 reports/fable-05/five.py from the Swirl root.
"""

from itertools import product
from math import gcd, prod

from return_map import PERIOD, PORTS, Pond, label, paths, table
from growth.house import reports
from growth.turn import current


def trace(mapping, start, steps):
    place, wind, flips = start, 0, 0
    for _ in range(steps):
        place, w, f, _ = mapping[place]
        wind += w
        flips += f
    return place, wind, flips


def call(p):
    """Find the signal from entrance histories. Return its address for the audit."""
    period, records = reports(p)
    signals = []
    for h, visits in enumerate(records):
        for j, (last, _, t) in enumerate(visits):
            if last == 3:
                continue
            doors = (visits[k % len(visits)][0] for k in range(j-12, j+1))
            word = ''.join('X' if d == 3 else 'S' if d == last else 'O' for d in doors)
            if word == 'OXXXXXXXSOSOS':
                signals.append((t, h*PORTS+last-1))
    (t, slot), = signals
    for _ in range(t):
        p.step()
    return period, t, slot


def circuit(crossed):
    p = Pond(crossed)
    period, t, slot = call(p)
    assert (period, t, 1+slot//PORTS) == (PERIOD, 76 if crossed else 330, 4 if crossed else 7)
    marks = label(p)
    a, b = marks.mail[slot], marks.ink[slot]
    m = paths(p, period)
    assert trace(m, a, 1)[2] == 13
    assert trace(m, a, 2) == (b, 0, 24)
    assert len({trace(m, b, k)[0] for k in range(10)}) == 10
    assert trace(m, b, 10) == (b, 2 if crossed else -2, 133)
    print('Through' if crossed else 'Back', 'incoming to door in two', trace(m, a, 2),
          'door to door in ten', trace(m, b, 10))
    return t, slot


def alternate(crossed, t, slot, n):
    """Label every mark at a signal. Read back the sources of all later comparisons."""
    p = Pond(crossed, n)
    for _ in range(t):
        p.step()
    g = label(p)
    a, b = g.mail[slot], g.ink[slot]
    m = paths(p, PERIOD)
    previous = {dest: src*(-1)**flips for src, (dest, _, flips, _) in m.items()}

    def back(i):
        return previous[abs(i)] * (1 if i > 0 else -1)

    # Keep only the parity of five comparisons. Evaluate symbolically in the
    # opening signs. Two copies of a name cancel, irrespective of its setting.
    u, v = a, b
    names, sign = set(), 1
    for _ in range(5):
        for mark in (u, v):
            names.symmetric_difference_update([abs(mark)])
            sign *= 1 if mark > 0 else -1
        u, v = back(back(u)), back(back(v))
    w = 2 if crossed else -2
    remote = g.ink[slot+((-w) % n)*7*PORTS]
    assert sign == -1 and names == ({b} ^ {remote})

    if n in (1, 2):
        # Sample every signal. Independently enumerate all settings on its path.
        pairs = []
        u, v = a, b
        for _ in range(10):
            pairs.append((u, v))
            u, v = back(u), back(v)
        names = sorted({abs(i) for pair in pairs for i in pair})
        assert len(names) == 10 and (u, v) == (-a, -b)
        words = set()
        for values in product((1, -1), repeat=10):
            value = dict(zip(names, values))
            value.update(zip((-i for i in names), (-s for s in values)))
            words.add(tuple(value[x]*value[y] for x, y in pairs))
        assert len({w[:8] for w in words}) == len(words) == 256
        assert all(prod(w[::2]) == prod(w[1::2]) == -1 for w in words)

    h = n // gcd(n, 2)
    sources = []
    first = b
    for _ in range(5*h):
        sources.append(b)
        b = back(back(b))
        assert b == a
        a = back(back(a))
    # Each successive mark can be assigned independently until the final one.
    assert len(set(map(abs, sources))) == 5*h
    assert b == (-1)**h * first


def delivery(crossed, t, slot):
    """Locate the opposite mark in the actual mail. No period map in this test."""
    p = Pond(crossed, 4)
    for _ in range(t):
        p.step()
    g = label(p)
    opposite = slot+14*PORTS
    remote, here = g.ink[opposite], g.ink[slot]
    home = slot-slot % PORTS
    arrivals = []
    visits = 0
    for k in range(8*PERIOD+1):
        if any(g.mail[home:home+2]):
            visits += 1
        for door in (home, home+1):
            if abs(g.mail[door]) == remote:
                assert abs(g.mail[door+14*PORTS]) == here
                arrivals.append((k, visits, door == slot, g.mail[door] == remote))
        g.step()
    assert arrivals == [(2648, 933, False, True), (2668, 938, True, True),
                        (2688, 945, True, False)]
    print('Opposite mark (knock, visit, original door, original sign)', arrivals)


def neighbour():
    phases = (4, 1, 0, 0, 1, 0, 0)
    p = Pond(phases=phases)
    period, k, slot = call(p)
    assert (period, k, 1+slot//PORTS) == (224, 218, 7)
    film = []
    for _ in range(period):
        film.append(p.frame())
        p.step()
    assert current(film) == (0,)*7
    for n in (1, 4):
        p = Pond(False, n, phases=phases)
        for _ in range(k):
            p.step()
        g = label(p)
        m = paths(p, period)
        assert table(m) == sorted([(5, 0, 0, 0), (34, 0, 228, 228)]*n)
        for i in range(slot, PORTS*p.volume, 7*PORTS):
            dest, wind, flips = trace(m, g.mail[i], 5)
            assert dest == g.ink[i] and wind == 0 and flips % 2 == 1
        print(n, 'village(s), fifth shuttle advanced. All', 2**(2*n),
              'one-period openings disagree at the signal.')


if __name__ == '__main__':
    for launch in (False, True):
        time, door = circuit(launch)
        delivery(launch, time, door)
        for count in range(1, 13):
            alternate(launch, time, door, count)
        print('Remote comparison and first forced repetition checked on 1–12 villages.')
    neighbour()
