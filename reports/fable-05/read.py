"""Test Fable's rule for a junction that reads the two deposits.

Run with python3 reports/fable-05/read.py. No draws and no waiting cutoff.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from growth.guests import Guests, locations
from growth.post import PORTS, advance, trading_pairs
from growth.turn import Pond
from house import Signs


def first_conflict(crossed, want):
    """Keep the seven-house mail unchanged and impose the visitor's tests."""
    p = Pond(crossed)
    g = Guests(p)
    for label, (bits, i) in enumerate(locations(p, g), 1):
        bits[i] = label
    checks = Signs()
    for t in range(53):
        for a, b in trading_pairs(g.routes, g.mail, g.volume):
            if not checks.match(g.mail[a], want*g.mail[b]):
                return t
        g.step()


def step(g, reverse=False):
    """Take the old roads. Only matching deposits permit the exchange."""
    if not reverse:
        g._swap()
    pairs = tuple(trading_pairs(g.routes, g.mail, g.volume, reverse))
    deals = [(a, b) for a, b in pairs if g.ink[a] == g.ink[b]]
    if not reverse:
        g.mail, _ = advance(g.routes, g.mail, g.volume, frozen=True)
    for a, b in deals:
        g.routes[a], g.routes[b] = g.routes[b], g.routes[a]
        g.ink[a], g.ink[b] = -g.ink[a], -g.ink[b]
    if reverse:
        g.mail, _ = advance(g.routes, g.mail, g.volume, reverse=True, frozen=True)
        g._swap()
    return len(pairs), len(deals)


def run(change=None):
    p = Pond(True, times=(1,)*3, phases=(0,)*3)
    g = Guests(p)
    stops = sorted(p.place)
    for i, s in enumerate(stops):
        g.ink[s] = (-1, -1, -1, 1, 1, 1)[i] * (-1 if change == i else 1)
        g.mail[s] = (0, 1, 0, 1, 0, -1)[i]

    def state():
        return tuple((g.mail[s], g.ink[s], g.routes[s]) for s in stops)

    initial = state()
    history, net, trade, pairs = [], [0]*3, 0, 0
    seen = set()
    walk = 0
    while True:
        old = state()
        assert old not in seen
        seen.add(old)
        for i, (road, phase) in p.place.items():
            if g.mail[i]:
                net[road] += 1 if phase == 1 else -1
                # Count actual signed departures independently of the road census.
                walk += 1 if g.routes[i] % PORTS == 0 else -1
        a, b = step(g)
        pairs += a
        trade += b
        history.append((old, a, b))
        if state() == initial:
            break
    assert sum(net) == walk and len(set(net)) == 1
    for old, a, b in reversed(history):
        assert step(g, True) == (a, b)
        assert state() == old
    return len(history), net[0], pairs, trade


if __name__ == '__main__':
    for crossed, expected in ((False, (38, 38)), (True, (34, 52))):
        actual = tuple(first_conflict(crossed, want) for want in (1, -1))
        assert actual == expected
        print('Through' if crossed else 'Back', 'first impossible trade (agree, differ)', actual)
    for place, expected in ((None, (17, 3)), (4, (684, -12)), (5, (684, 12))):
        result = run(place)
        assert result[:2] == expected and 0 < result[3] < result[2]
        print('Altered door', place, '(return, current per road, meetings, trades)', result)
