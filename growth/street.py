"""Fable's finite street. The only preparation choices here are the starting exits.

The public bell at an interior corner expects two callers every fourth knock.
All readings are taken before departure. The two ends have only one seat each.
"""

from random import Random

from growth.post import PORTS, Post, index
from growth.room import Room

LEFT, RIGHT = -10, 330
SEED = 20261216
ABSENT = (-1, 5)


def switches(changes=None, *, seed=SEED):
    """One bit per interior corner. A one crosses the two initial exits."""
    rng = Random(seed)
    phase = {j: rng.randrange(2) for j in range(LEFT + 1, RIGHT)}
    for j in (-1, 0, 5, 6):
        phase[j] = 1
    if changes:
        for j, bit in changes.items():
            if j not in phase or bit not in (0, 1):
                raise ValueError("an interior corner and a bit are required")
            phase[j] = bit
    return phase


def entrance(j, port):
    """At (j,j,0) in Room's recentered coordinates. Port 2 comes from j-1."""
    x = j + 2
    return (x // 4, x // 4, 0), PORTS * index(4, x, x, 2) + port


def street(phase):
    """Open the ordinary post. After release only Room.step moves the mail."""
    right = max(phase) + 1
    if right < RIGHT or phase.keys() != set(range(LEFT + 1, right)):
        raise ValueError("give every interior switch of the street")
    r = Room(Post(4, equal=True), track_first=False)
    r.mail = {s - LEFT + 1: entrance(s + s % 2, 2 * (s % 2))
              for s in range(LEFT, right) if s not in ABSENT}
    for j, crossed in phase.items():
        if crossed:
            a, b = entrance(j, 2), entrance(j, 0)
            r.edits[a], r.edits[b] = r.base[b[1]], r.base[a[1]]
    return r


def vacancies(phase):
    """Yield (knock, two missing squares) at the diagonal, every two knocks.

    A full street always has one letter per square, alternating ends. Each
    interior corner would exchange exits on every visit. A missing caller
    cancels that exchange, once even when both callers are missing. Between
    visits a letter crosses an unshared side corner. No letter can switch there.
    """
    bits = phase.copy()
    a, b = ABSENT
    n = 0
    while True:
        yield 2 * n, (a, b)
        i, j = a + (a + n) % 2, b + (b + n) % 2
        # Each active interior corner has had n//2 earlier appointments.
        # Correct that common clock for missed exchanges in bits.
        if i != j:
            if i in bits and (bits[i] + n // 2) % 2:
                a = 2 * i - 1 - a
            if j in bits and (bits[j] + n // 2) % 2:
                b = 2 * j - 1 - b
        if i in bits:
            bits[i] ^= 1
        if j != i and j in bits:
            bits[j] ^= 1
        n += 1


def shortages(phase, site, stop):
    """Investigator's (knock, count) on short appointments through stop inclusive."""
    if site not in phase:
        raise ValueError("choose an interior corner")
    for t, empty in vacancies(phase):
        if t > stop:
            break
        if (t - 2 * site) % 4 == 0:
            count = 2 - (site - 1 in empty) - (site in empty)
            if count < 2:
                yield t, count
