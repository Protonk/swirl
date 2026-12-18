"""One village four times, four villages once. No counting in the house.

Run python3 reports/fable-05/wave.py from the Swirl root.
"""

from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from growth.guests import locations
from growth.house import mask
from growth.post import PORTS
from growth.turn import PERIOD, Pond
from house import Signs
from return_map import circuits, label, paths, same_mail


def family(crossed, n, periods):
    """Carry a distinct sign at each opening place through the full return.
    Identify the signs, then use seven variables to replay all openings at once.
    """
    p = Pond(crossed, n)
    g = label(p)
    for _ in range(PERIOD*periods):
        g.step()
    assert same_mail(p, g)
    eq = Signs()
    for j, (bits, slot) in enumerate(locations(p, g), 1):
        assert eq.match(j, bits[slot])
    assert 39*n-len(eq.links) == 7
    # Separate variable names in the two preparations.
    for j, (bits, slot) in enumerate(locations(p, g), 1):
        name, sign = eq.find(j)
        bits[slot] = sign*(name + (200 if n == 1 else 0))
    return p, g


def contents(p, g):
    return {(road, phase, b is g.mail): b[i]
            for b, i in locations(p, g) for road, phase in [p.place[i]]}


def assignments(values):
    keys = sorted(set(map(abs, values)))
    assert len(keys) == 7
    for faces in product((1, -1), repeat=7):
        free = dict(zip(keys, faces))
        yield tuple(free[abs(v)] * (1 if v > 0 else -1) for v in values)


def register(crossed):
    pond, single = family(crossed, 1, 4)
    cover, wave = family(crossed, 4, 1)
    mapping = paths(pond, PERIOD)
    keys = list(contents(pond, single))
    bits = contents(cover, wave)
    spatial = set(assignments([bits[r+7*v, p, m] for v in range(4) for r, p, m in keys]))
    assert len(spatial) == 128

    def push(x):
        out = [None]*39
        for j, (k, _, dropped, _) in mapping.items():
            out[k-1] = x[j-1]*(-1)**dropped
        return tuple(out)

    films = []
    for x in assignments(list(contents(pond, single).values())):
        frames = [x]
        for _ in range(4):
            frames.append(push(frames[-1]))
        assert [sum(a != b for a, b in zip(x, y)) for y in frames] == [0, 10, 20, 10, 0]
        films.append(frames[:4])

    for direction in (-1, 1):
        setting = [0]*39
        for path in circuits(mapping):
            if len(path) != 10:
                continue
            for j in path:
                k, m, _, _ = mapping[j]
                offset = (setting[j-1]+1-direction*m) % 4
                if k == path[0]:
                    assert offset == 0
                setting[k-1] = offset
        assembled = {tuple(film[(a+direction*v) % 4][q]
                           for v in range(4) for q, a in enumerate(setting))
                     for film in films}
        assert assembled == spatial
    adjacent = {sum(a != b for a, b in zip(row[:39], row[39:78])) for row in spatial}
    assert adjacent == {7, 9, 11, 13}
    print('All', len(spatial), 'openings made in either direction. Adjacent distances', sorted(adjacent))


def matching_roads(temporal, spatial, h):
    """Compare the same road, phase and kind of place at the same mail phase."""
    eq = Signs()
    for r in range(h, h+7):
        for (road, p, m), bit in temporal.items():
            if r % 7 == road and not eq.match(bit, spatial[r, p, m]):
                return r-h
    return 7


def cuts(crossed):
    p, t = family(crossed, 1, 4)
    q, s = family(crossed, 4, 1)
    widths = Counter()
    ends_only = Counter()
    calls = [[] for _ in range(q.volume)]
    for k in range(PERIOD):
        temporal, spatial = contents(p, t), contents(q, s)
        ends = {key: v for key, v in temporal.items() if key[1] in (0, p.times[key[0]])}
        for h in range(7):
            widths[matching_roads(temporal, spatial, h)] += 1
            ends_only[matching_roads(ends, spatial, h)] += 1
        for h, book in enumerate(calls):
            i = PORTS*h
            m = mask(s.mail[i], s.mail[i+1])
            if m:
                j = i+int(m == 2)
                u = j % (7*PORTS)
                book.append((m, k, s.mail[j], s.ink[j], t.mail[u], t.ink[u]))
        t.step()
        s.step()
    assert widths == {0: 488, 1: 1095, 2: 715, 3: 54}
    assert ends_only[7] == 295
    print('Longest possible match in whole roads, by cut', dict(sorted(widths.items())))
    print('Cuts admitting a match on all seven roads at their ends alone', ends_only[7])

    # Compare the currently arriving mark with the one under it, before swapping.
    # Repeat the call list cyclically for the opening suffix. The temporal signs
    # in the current call already range over every permitted temporal opening.
    prefixes = defaultdict(set)
    hits = []
    for h, book in enumerate(calls):
        for j, (m, k, a, b, c, d) in enumerate(book):
            if m == 3:
                continue
            word = ''.join('X' if v == 3 else 'S' if v == m else 'O'
                           for v, *_ in (book[j-12:j+1] if j >= 12 else book[j-12:]+book[:j+1]))
            for n in range(1, 14):
                prefixes[word[-n:]].add((a == b, a == -b, c == d, c == -d))
            if word == 'OXXXXXXXSOSOS':
                assert a == b and c == -d
                hits.append((h+1, k))
    assert hits == [(7*i+(4 if crossed else 7), 76 if crossed else 330) for i in range(4)]
    print('One call per village (house, knock)', hits)
    return prefixes


if __name__ == '__main__':
    all_words = defaultdict(set)
    for crossed in (False, True):
        register(crossed)
        for word, readings in cuts(crossed).items():
            all_words[word].update(readings)
    decisive = [w for w, r in all_words.items() if r in
                ({(True, False, False, True)}, {(False, True, True, False)})]
    assert decisive == ['OXXXXXXXSOSOS']
