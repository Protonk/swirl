"""The fifth short appointment. Run python3 -m growth.chronology [--check]."""

from argparse import ArgumentParser
from itertools import combinations, product
from typing import NamedTuple

from swirl.dido import street_age
from .street import LEFT, RIGHT, entrance, shortages, street, switches, vacancies

SITE = 240
HIDDEN = (98, 99, 100, 101)
HORIZON = 16428  # knocks after waking, inclusive
STOP = 18000     # referee's launch clock


class Trial(NamedTuple):
    setting: str
    waking: int
    calls: bytes


def openings():
    for bits in product((0, 1), repeat=len(HIDDEN)):
        yield ''.join(map(str, bits)), switches(dict(zip(HIDDEN, bits)))


def watch(phase, setting, horizon=HORIZON):
    """Start a new strip at the fifth shortage. Keep every due count."""
    short = iter(shortages(phase, SITE, STOP))
    for _ in range(5):
        waking, first = next(short)
    if waking + horizon > STOP:
        raise ValueError("the referee's run is too short")
    strip = bytearray([2]) * (horizon // 4 + 1)
    strip[0] = first
    for t, count in short:
        if t > waking + horizon:
            break
        strip[(t - waking) // 4] = count
    return Trial(setting, waking, bytes(strip))


def appointments(calls):
    """Elapsed knocks at the 11th and 47th lone visitors, including waking."""
    dates = [4*i for i, count in enumerate(calls) if count == 1]
    return dates[10], dates[46]


def last_separation(rows):
    """First deadline that separates every pair with different dates."""
    def first(a, b):
        for i, (x, y) in enumerate(zip(a.calls, b.calls)):
            if x != y:
                return 4*i
        raise ValueError("different ages still agree at the end of the strips")

    return max((first(a, b), a.setting, b.setting) for a, b in combinations(rows, 2)
               if a.waking != b.waking)


def extend(phase, end):
    """Replace the last corner by the start of a road with no further delays."""
    if end <= RIGHT:
        raise ValueError("extend the street to the right")
    further = phase.copy()
    for j in range(RIGHT, end):
        further[j] = 1 ^ (((j - 6) // 2) % 2)
    return further


def check_two_dates():
    """The original wager. Cover every seal. Leave the early and late films intact."""
    a, b = (street(switches({100: bit})) for bit in (0, 1))
    for t in range(1417):
        if t == 700:
            for _ in range(8):
                b.step()
        same = set(a.mail.values()) == set(b.mail.values())
        if t <= 516 or t >= 700:
            assert same
        if t == 517:
            assert not same
        if t == 1416:
            assert (a.time, b.time) == (1416, 1424)
            # Compare effective exits. A stored exchange may have been undone.
            different = {p for p in a.edits.keys() | b.edits.keys()
                         if a.edits.get(p, a.base[p[1]]) != b.edits.get(p, b.base[p[1]])}
            assert different == {entrance(96, 0), entrance(96, 2)}
        a.step()
        b.step()


def check_room(phase, stop):
    """Compare all occupied entrances, even off the diagonal, at every knock.

    At odd times each square is one step short of its next diagonal
    appointment. Use the missing squares at that appointment for both checks.
    """
    room = street(phase)
    end = max(phase) + 1
    # Ports 1 and 3 are off-diagonal. Take those addresses from the actual
    # single-square forwarding table, including the town change at a seam.
    def next_slot(address):
        town, i = address
        j = room.base[i]
        return room.destination(town, i, j), j

    ring = {}
    for s in range(LEFT, end):
        a, b = entrance(s, 0), entrance(s+1, 2)
        ring[s] = (a, next_slot(a), b, next_slot(b))
    full = [{cycle[(2*s + t) % 4] for s, cycle in ring.items()} for t in range(4)]
    for t, (a, b) in vacancies(phase):
        while room.time <= min(t, stop):
            k = room.time % 4
            missing = {ring[s][(2*s + k) % 4] for s in (a, b)}
            if set(room.mail.values()) != full[k] - missing:
                raise AssertionError(f"wrong occupied entrances at knock {room.time}")
            if room.time == stop:
                return
            room.step()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="also play every letter in Room")
    args = parser.parse_args()
    rows = []
    print("98..101   waking   local 11th   local 47th   Dido")
    for setting, phase in openings():
        row = watch(phase, setting)
        rows.append(row)
        answer = street_age(row.calls)
        assert answer == row.waking and 0 not in row.calls
        early, late = appointments(row.calls)
        print(f"  {setting}     {row.waking}        {early}        {late}   {answer}", flush=True)
        if args.check:
            check_room(phase, STOP)
            check_room(extend(phase, 360), row.waking + 504)
    deadline, a, b = last_separation(rows)
    print(f"All dates distinguishable at +{deadline}. Last pair: {a} and {b}.")
    print(len({r.calls for r in rows}), "different strips,", len({r.waking for r in rows}), "ages")
    if args.check:
        check_two_dates()
        print("Same occupied entrances at 0..516 and 700..1416 versus 708..1424.")
        print("Room agrees at every knock through", STOP, "and through +504 on the extensions.")


if __name__ == "__main__":
    main()
