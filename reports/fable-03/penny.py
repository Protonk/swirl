"""Finite checks for the six surviving pennies of the chalkboard visit."""

from collections import defaultdict
from itertools import product
from pathlib import Path
from statistics import median
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from growth.lens.faces import opening, trades
from growth.post import PORTS


# Give the first letter one at launch and every other letter zero.
# Follow the entire circuit of the first letter and these extra circles in detail.
WATCH = {
    519: (181,), 992: (253,), 1363: (80,), 1403: (8,),
    328: (343, 245, 250, 252, 258, 338),
    796: (111, 138),
}


class UncertainArrival(ValueError):
    """A lone caller could meet an outsider."""


def odd_pair(post):
    """The sole two-letter opening circle, if its two gaps are odd."""
    a, b = post.switch
    c = next(c for c in post.circuits() if a in c)
    occupied = [i for i, s in enumerate(c) if post.letters[s]]
    if b in c and len(occupied) == 2 and (occupied[1] - occupied[0]) % 2:
        return tuple(post.letters[c[i]] for i in occupied)


def propose(post, circles, watched):
    """Guess regular circles from twelve frozen knocks. No conclusion rests on this guess."""
    due = defaultdict(list)
    for k, c in enumerate(circles):
        for j, s in enumerate(c):
            if post.letters[s]:
                for t in range(12):
                    desk = c[(j + t) % len(c)] // PORTS
                    if desk < post.volume:
                        due[desk, t].append(k)
    loose = set()
    while True:
        open_dates = {(v, t % 2) for (v, t), ks in due.items() if loose.intersection(ks)}
        before = len(loose)
        for (v, t), ks in due.items():
            here = [k for k in ks if k not in loose]
            lone = len(here) == 1 and (v, t % 2) in open_dates
            mixed = len(here) == 2 and (not watched.isdisjoint(here)
                                        or len(circles[here[0]]) != len(circles[here[1]]))
            if lone or mixed:
                loose.update(k for k in here if k not in watched)
        if len(loose) == before:
            return loose


def verify(seed, watch, *, any_phase=False):
    """Check the proposal from the opening alone, including every choice left to outsiders."""
    p = opening(seed, -1)
    circles = list(p.circuits())
    wanted = set(watch)
    if watch[0] not in (odd_pair(p) or ()):
        raise ValueError("the exceptional reading needs one of the odd pair")
    watched = {k for k, c in enumerate(circles) if any(p.letters[s] in wanted for s in c)}
    loose = propose(p, circles, watched)
    due = [defaultdict(list) for _ in range(12)]
    outsiders = set()
    paint = {}
    for k, c in enumerate(circles):
        guests = [j for j, s in enumerate(c) if p.letters[s]]
        if k not in watched and (len(guests) != 1 or len(c) not in (4, 6)):
            raise ValueError("unexpected opening outside the watched group")
        start = guests[0]
        for j, s in enumerate(c):
            phase = (j - start) % len(c)
            paint[s] = (phase + (p.letters[c[start]] == watch[0])) % 2
            if p.letters[s] and paint[s] != (p.letters[s] == watch[0]):
                raise ValueError("inconsistent opening pennies")
            v = s // PORTS
            if v >= p.volume or k in watched:
                continue
            if k in loose:
                outsiders.add((v, phase % 2))
                if any_phase:
                    outsiders.add((v, 1 - phase % 2))
            else:
                for t in range(phase, 12, len(c)):
                    due[t][v].append(len(c))
    if any(paint[i] == paint[j] for i, j in enumerate(p.routes)):
        raise ValueError("the opening map fails")

    slots = sorted(s for k in watched for s in circles[k])
    initial = (0, tuple(p.routes[s] for s in slots), tuple(s for s in slots if p.letters[s]))
    pending = [initial]
    seen = {initial}
    forks = 0
    while pending:
        t, exits, places = pending.pop()
        roads = dict(zip(slots, exits))
        calls = defaultdict(list)
        for i in places:
            if i // PORTS < p.volume:
                calls[i // PORTS].append(i)
        options = []
        for v in calls.keys() | due[t].keys():
            arriving = calls.get(v, ())
            regular = due[t].get(v, ())
            n = len(arriving) + len(regular)
            possible = (v, t % 2) in outsiders
            if n >= 3:
                continue
            if n == 1:
                if possible:
                    raise UncertainArrival(f"a stranger might trade with the lone caller at desk {v}")
            elif len(regular) == 2 and regular[0] == regular[1]:
                continue
            elif len(arriving) == 2:
                a, b = arriving
                if paint[a] != paint[b]:
                    raise ValueError("a possible exchange spoils the penny")
                options.append((None, (a, b)) if possible else ((a, b),))
            else:
                raise ValueError("a possible exchange spoils the partition or timetable")
        # Everybody departs before any pair exchanges exits.
        following = tuple(roads[i] for i in places)
        forks += any(len(choices) == 2 for choices in options)
        for switches in product(*options):
            after = roads.copy()
            for pair in switches:
                if pair is not None:
                    a, b = pair
                    after[a], after[b] = after[b], after[a]
            state = ((t + 1) % 12, tuple(after[s] for s in slots), following)
            if state not in seen:
                seen.add(state)
                pending.append(state)
    if not forks and state != initial:
        raise ValueError("expected a return to the initial state")
    return len(circles) - len(loose) - len(watched), len(seen), forks


def two_roads():
    """Two real choices at one of 796's uncertain meetings, with the same paint."""
    p = opening(796, -1)
    circles = list(p.circuits())
    watched = {k for k, c in enumerate(circles) if any(p.letters[i] in WATCH[796] for i in c)}
    loose = propose(p, circles, watched)
    assert p.letters[187] == 41 and any(187 in circles[k] for k in loose)
    assert p.routes[p.routes[187]] == 1572 and not p.letters[1572]
    for moved, stop in [(False, 922), (True, 575)]:
        p = opening(796, -1)
        if moved:
            p.letters[187], p.letters[1572] = 0, 41
        for _ in range(3):
            p.step()
        company = sorted(filter(bool, p.letters[22 * PORTS:23 * PORTS]))
        assert company == ([133, 138] if moved else [41, 133, 138])
        assert (p.letters[528], p.letters[548]) == (133, 138)
        p.step()
        assert p.letters[528] == 111
        p.step()
        assert p.letters[stop] == 111
        print("At desk 22 on knock 3", company, "and letter 111 reaches", stop, "on knock 5")


def first_link(p, pair):
    """The first chain of traders joining the two odd letters. Bound from Fable's run."""
    a, b = pair
    parties = {x: {x} for x in p.letters if x}
    for t in range(1818):
        for i, j in trades(p):
            left, right = parties[p.letters[i]], parties[p.letters[j]]
            if left is not right:
                if len(left) < len(right):
                    left, right = right, left
                left.update(right)
                for x in right:
                    parties[x] = left
        p.step()
        if parties[a] is parties[b]:
            return t, all(len(c) % 2 == 0 for c in p.circuits())
    raise ValueError("no witness within the survey bound")


def survey():
    results = []
    for seed in range(1500):
        p = opening(seed, -1)
        pair = odd_pair(p)
        if pair and seed not in WATCH:
            results.append(first_link(p, pair))
    dates = [t for t, _ in results]
    assert (len(dates), min(dates), median(dates), max(dates)) == (952, 9, 67, 1817)
    assert sum(even for _, even in results) == 622
    print("Losses", len(dates), "first, median and last trade",
          min(dates), median(dates), max(dates))
    print("All circuits even on the next map", sum(even for _, even in results))


if __name__ == "__main__":
    print("Seed, regular circles, reachable states, states with a choice")
    for seed, watch in WATCH.items():
        print(seed, *verify(seed, watch))
    free = verify(796, WATCH[796], any_phase=True)
    assert free == (204, 144, 36)
    print("796 with strangers allowed either parity", free)
    try:
        verify(328, WATCH[328], any_phase=True)
    except UncertainArrival:
        print("328 with strangers allowed either parity is undecided by this check")
    else:
        raise AssertionError("revisit the limit on the strangers in 328")
    two_roads()
    if "--survey" in sys.argv:
        survey()
