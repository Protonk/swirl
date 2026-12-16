"""The referee keeps the dates. Give Dido only the elapsed knocks and one reply."""

from collections import Counter, defaultdict
from itertools import combinations
from typing import NamedTuple

from swirl.dido import EntranceClock, next_delays
from ..packets import START
from ..post import PORTS
from ..room import Room, opened


PERIOD = 52
CALIBRATE = START + 2*PERIOD
TRIAL = START + 4*PERIOD
LEADER, RIDER = 359, 277


class Report(NamedTuple):
    knock: int
    address: tuple
    delay: int
    other: bool
    decided: int
    direct: bool

    def public(self):
        return self.delay, self.other


def checkpoint():
    """Take the existing side-four deal to the cut in growth.packets."""
    room = Room(opened(4, 4, 80), track_first=False)
    for _ in range(START):
        room.step()
    return room


def entrances(room):
    """Group occupied inputs of real junctions, omitting private waits."""
    gates = defaultdict(dict)
    for seal, (sheet, slot) in room.mail.items():
        if slot < PORTS * room.n**3:
            gates[sheet, slot//PORTS][slot] = seal
    return gates


def direct(room, town, slot):
    """Inspect just this exit, before departure. Does it skip the private wait?"""
    return room.edits.get((town, slot), room.base[slot]) < PORTS * room.n**3


class Readers:
    """One local clock per entrance visited by 359. External, passive observers."""

    def __init__(self):
        self.clocks = defaultdict(dict)

    def observe(self, room):
        now = room.time
        result = None
        for gate, arrivals in entrances(room).items():
            if gate not in self.clocks and LEADER not in arrivals.values():
                continue
            clocks = self.clocks[gate]
            # Close all pending questions before starting a new one.
            for slot, clock in clocks.items():
                clock.hear(now, slot in arrivals)
            for slot, seal in arrivals.items():
                if seal == LEADER:
                    clocks[slot] = EntranceClock(now)
                if seal == RIDER and slot in clocks:
                    clock = clocks[slot]
                    result = Report(now, (gate[0], slot), now-clock.start,
                                    clock.other, clock.decided, direct(room, gate[0], slot))
        return result


def run(room, stop, start=CALIBRATE):
    """Read before departure, stopping just before the named knock."""
    readers = Readers()
    reports = []
    while room.time < stop:
        report = readers.observe(room)
        if report is not None and report.knock >= start:
            reports.append(report)
        room.step()
    return reports


def period(reports, start):
    return [r for r in reports if start <= r.knock < start+PERIOD]


def table(reports):
    return tuple(r.public() for r in period(reports, CALIBRATE))


def census(tape, width):
    """How many distinct records of the given width can the traveller hear?"""
    delays = tuple(d for d, _ in tape)
    if not 1 <= width <= len(tape):
        raise ValueError("window outside one period")
    return Counter((delays+delays)[i:i+width] for i in range(len(tape)))


def formations(room):
    """Find constant nonzero displacements in the right packet, including waits.

    Its named period up to translation is 104 knocks. Test every intervening
    position in doubled coordinates. Check a time translation separately.
    """
    if room.time != START:
        raise ValueError("start at the packet checkpoint")
    group = sorted(k for k, (town, _) in room.mail.items() if town[0] >= 128)

    def location(address):
        sheet, slot = address
        return tuple(2*room.n*x+y for x, y in zip(sheet, room.xyz[slot]))

    def sub(a, b):
        return tuple(x-y for x, y in zip(a, b))

    # Two hands must have the same displacement from their respective starts.
    origins = {k: location(room.mail[k]) for k in group}
    paths = defaultdict(list)
    film = []

    def record():
        film.append({k: room.mail[k] for k in group})
        room.step()

    for _ in range(2*PERIOD+1):
        record()
    for k in group:
        moves = tuple(sub(location(frame[k]), origins[k]) for frame in film)
        paths[moves].append(k)

    pairs = {}
    for kin in paths.values():
        for a, b in combinations(kin, 2):
            if origins[a] < origins[b]:
                a, b = b, a
            dx, dy, dz = sub(origins[a], origins[b])
            # Each member of the packet travels 8 cells per 52 knocks on
            # average. A fixed delay, if one exists, has to give this offset.
            assert dx > 0 and dy == dz == 0 and dx*PERIOD % 16 == 0
            lag = dx*PERIOD//16
            while len(film) < 2*PERIOD+lag:
                record()
            matched = sum(film[t][a] == film[t+lag][b] for t in range(2*PERIOD))
            pairs[a, b] = dx//2, lag, matched
    return pairs


def show_lens():
    reports = run(checkpoint(), TRIAL+2*PERIOD)
    tape = table(reports)
    print("\nTwo letters alongside. Ride 277 and ask when 359 came through.")
    print("  distinct windows of length 1 to 10:",
          *(len(census(tape, n)) for n in range(1, 11)))
    print("  wake   ninth   first later arrival   recorded at   next delay")
    trial = [r for r in reports if r.knock >= TRIAL]
    for i in range(len(tape)):
        word = [r.delay for r in trial[i:i+9]]
        if len(next_delays(tape, word)) > 1:
            last = trial[i+8]
            answer, = next_delays(tape, word, last.other)
            assert answer == trial[i+9].delay
            text = "elsewhere" if last.other else "same input"
            print(f"  {trial[i].knock}   {last.knock}    {text:20} {last.decided:5}         {answer:4}")
