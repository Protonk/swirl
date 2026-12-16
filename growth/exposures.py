"""Which end of a six-knock reading belongs to the bell? Run from the root."""

from collections import Counter, deque
from typing import NamedTuple

from swirl.dido import exposure_penny
from .packets import packet_blocks
from .room import Room, opened
from .tapes import record, relative, strip

WIDTH = 6
PERIOD = 4
STARTS = 516                   # 129 appointments each, at every phase
LENGTH = STARTS + WIDTH - 1
NEAR = (-24, 3, 0)


class Receipt(NamedTuple):
    date: int                 # delivered before the knock of this number
    observer: str
    bit: int


def windows(tape):
    """Instrument. Only completed exposures produce a comparison."""
    recent = deque()
    total = 0
    for bit in tape:
        if bit not in (0, 1):
            raise ValueError("expected one bit of occupancy per knock")
        recent.append(bit)
        total += bit
        if len(recent) == WIDTH:
            yield int(2*total >= WIDTH)
            total -= recent.popleft()


def listen(tape, phase, delay=0):
    """Alice closes at the bell. Dido opens there, or delay knocks later."""
    if any(not isinstance(n, int) or not 0 <= n < PERIOD for n in (phase, delay)):
        raise ValueError("phase and delay must be whole knocks from 0 through 3")
    for start, bit in enumerate(windows(tape)):
        end = start + WIDTH
        if (end - phase) % PERIOD == 0:
            yield Receipt(end, "Alice", bit)
        if (start - phase - delay) % PERIOD == 0:
            yield Receipt(end, "Dido", bit)


def fresh(blocks):
    """The return proof supplies all future zeros in the two local strips."""
    return {xyz: frozenset(relative(row))
            for side, start in ((-1, -234), (1, 650))
            for xyz, row in strip(blocks[side], start).items()}


def controls(addresses):
    """Replay only as far as needed. Require actual follow-up on the controls."""
    post = opened(4, 4, 80)
    nearby = record(Room(post, track_first=False), 409 + LENGTH - 1, only={NEAR})[NEAR]
    assert min(nearby) == 409
    held = record(Room(post, "held", track_first=False), 4653 + LENGTH - 1, only=addresses)
    assert max(min(held[p]) for p in addresses) == 4653
    return frozenset(relative(nearby)), {p: frozenset(relative(held[p])) for p in addresses}


def tape(hits):
    return (t in hits for t in range(LENGTH))


def census(rows, delay=0):
    """Score the penny and the separate, more expensive count on all phases."""
    words = Counter()
    flashes = missed = wrong = 0
    for hits in rows.values():
        actual = sum(windows(tape(hits)))
        for phase in range(PERIOD):
            reports = list(listen(tape(hits), phase, delay))
            lit = Counter(r.observer for r in reports if r.bit)
            n = sum(lit.values())
            words[int(bool(lit["Alice"])), int(bool(lit["Dido"]))] += 1
            flashes += n
            answer = exposure_penny((r.bit for r in reports), complete=True)
            missed += answer != bool(actual)
            wrong += 2*n != actual
    return words, flashes, missed, wrong


def show_exposures():
    rows = fresh(packet_blocks()[1])
    near, held = controls(rows)
    print("\nOne bell. Four knocks between appointments, six in a reading.")
    print("  Rule, Dido's delay, 00/01/10/11, flashes, missed trials, wrong counts")
    for name, group in (("local", rows), ("held", held)):
        for d in range(PERIOD):
            words, flashes, missed, wrong = census(group, d)
            print(" ", name, d, [words[a, b] for a in (0, 1) for b in (0, 1)],
                  flashes, missed, wrong)
    for p in ((650, 0, 3), (654, 0, 3), NEAR):
        hits = near if p == NEAR else rows[p]
        print(" ", p, "qualifying starts", [i for i, v in enumerate(windows(tape(hits))) if v])
        for phase in range(PERIOD):
            print("   ", phase, [(r.date, r.observer) for r in listen(tape(hits), phase) if r.bit])


if __name__ == "__main__":
    show_exposures()
