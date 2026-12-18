"""The mail, its passengers, and the two occasions to turn a bit over.

Run python3 reports/fable-05/return_map.py from the Swirl root.
"""

from collections import Counter
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from growth.guests import Guests, locations
from growth.post import PORTS, advance, trading_pairs
from growth.turn import PERIOD, Pond


def same_mail(p, post):
    return p.routes == post.routes and list(map(bool, p.letters)) == list(map(bool, post.mail))


def label(p):
    post = Guests(p)
    for j, (bits, i) in enumerate(locations(p, post), 1):
        bits[i] = j
    return post


def paths(p, period):
    """For each opening bit record destination, signed turns, deposits and withdrawals."""
    post = label(p)
    wind, deposit, take = Counter(), Counter(), Counter()
    r = p.volume-1
    landing = {phase: i for i, (road, phase) in p.place.items() if road == r}
    for _ in range(period):
        for pair in trading_pairs(post.routes, post.mail, post.volume):
            for i in pair:
                deposit[abs(post.mail[i])] += 1
                take[abs(post.ink[i])] += 1
        post.step()
        for phase, direction in ((p.times[r], 1), (0, -1)):
            bit = post.mail[landing[phase]]
            if bit:
                wind[abs(bit)] += direction
    assert same_mail(p, post)
    result = {}
    for j, (bits, i) in enumerate(locations(p, post), 1):
        a = abs(bits[i])
        assert bits[i] == a*(-1)**deposit[a]
        result[a] = j, wind[a], deposit[a], take[a]
    return result


def circuits(mapping):
    work = set(mapping)
    while work:
        path = []
        first = j = min(work)
        while j in work:
            work.remove(j)
            path.append(j)
            j = mapping[j][0]
        assert first == j
        yield path


def table(mapping):
    return sorted((len(w),) + tuple(sum(mapping[j][k] for j in w) for k in (1, 2, 3))
                  for w in circuits(mapping))


def change_rule(p, period, take):
    """Independently send the actual signs, turning them over on the chosen side."""
    post = label(p)
    net = [0]*p.volume
    for k in range(period):
        assert k == 0 or not same_mail(p, post)
        for i, (r, phase) in p.place.items():
            if post.mail[i]:
                net[r] += int(phase == p.times[r]) - int(phase == 0)
        if take:
            post._swap()
            for pair in trading_pairs(post.routes, post.mail, post.volume):
                for i in pair:
                    post.mail[i] *= -1
            post.mail, _ = advance(post.routes, post.mail, post.volume)
        else:
            post.step()
    assert same_mail(p, post) and net == [-1]*p.volume
    source = {j: bits[i] for j, (bits, i) in enumerate(locations(p, post), 1)}
    odd = []
    while source:
        j = next(iter(source))
        length, sign = 0, 1
        while j in source:
            j = source.pop(j)
            length += 1
            if j < 0:
                sign *= -1
                j = -j
        if sign == -1:
            odd.append(length)
    return sorted(odd)


def five(n):
    return Pond(True, n, times=(2, 3, 2, 2, 2), phases=(0, 0, 0, 1, 3))


def check():
    ordinary = table(paths(Pond(), PERIOD))
    assert ordinary == [(3, 1, 36, 38), (3, 1, 38, 36), (10, -2, 133, 133),
                        (10, -2, 133, 133), (13, 3, 160, 160)]
    assert table(paths(Pond(True), PERIOD)) == sorted((l, -w, a, b) for l, w, a, b in ordinary)
    print("Seven houses (length, turns, leaving, taking)", ordinary)
    for faces, first in ((2, 4), (3, 9), (4, 8), (5, 5)):
        def fits(n):
            return all(d*(n//gcd(n, w)) % faces == 0 for _, w, d, _ in ordinary)
        assert next(n for n in range(1, first+1) if fits(n)) == first
        print(faces, "faces. First compatible circumference", first)
    small = table(paths(five(1), 337))
    assert small == [(1, -1, 4, 4), (2, 1, 16, 23), (4, -1, 32, 25),
                     (10, 0, 80, 91), (10, 0, 84, 73)]
    print("Five houses (length, turns, leaving, taking)", small)
    for n in range(1, 5):
        assert change_rule(five(n), 337, take=False) == []
        expected = ([2*n, 4*n] if n % 2 else []) + [10]*(2*n)
        assert change_rule(five(n), 337, take=True) == sorted(expected)


if __name__ == '__main__':
    check()
