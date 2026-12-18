"""Junction observations and an independent check of two infinite families of tapes."""

from collections import Counter, defaultdict

from swirl.dido import arrival_marks, hear_doors, hear_trade, silence_endings, silences
from .packets import START, packet_blocks
from .post import PORTS
from .room import Room, opened


def junctions(room):
    """One mailbox per physical junction. A delay between junctions is silent."""
    now = defaultdict(list)
    for tag, (sheet, i) in room.mail.items():
        if i < PORTS * room.n**3:
            xyz = tuple(room.n*c + a//2 - room.n//2 for c, a in zip(sheet, room.xyz[i]))
            now[xyz].append(tag)
    return {xyz: tuple(sorted(tags)) for xyz, tags in now.items()}


def record(room, stop, *, only=None):
    """Keep nonzero knocks at the requested junctions, from opening through stop."""
    if room.time or stop < 0:
        raise ValueError("record from opening through a nonnegative knock")
    histories = defaultdict(dict)
    for t in range(stop+1):
        if t:
            room.step()
        for xyz, seals in junctions(room).items():
            if only is None or xyz in only:
                histories[xyz][t] = seals
    return dict(histories)


def report(history, stop):
    """Deliver the binary channel and, separately, the authorized closing seals."""
    tape = (t in history for t in range(stop+1))
    names = (history.get(t, ()) for t in range(stop+1))
    return silences(tape), list(silence_endings(names))


def census(histories, stop):
    """Small independent referee. Hand Dido the full tapes including initial zeros."""
    closed, ages = Counter(), Counter()
    ones = several = 0
    for history in histories.values():
        record, endings = report(history, stop)
        closed.update(record.closed)
        if record.age:
            ages[record.age] += 1
        ones += len(history)
        several += sum(len(seals) > 1 for _, _, seals in endings)
    return dict(t=stop, sites=len(histories), ones=ones, closed=sum(closed.values()),
                open=sum(ages.values()), zeros=sum(k*n for k, n in closed.items()),
                ages=sum(k*n for k, n in ages.items()), max=max(closed, default=0),
                longest=max(ages, default=0), several=several)


def strip(block, start, *, doors=False):
    """All visits for all time in one fresh strip of a travelling packet.

    Each event in the reference block has exactly one translate in the strip.
    Check the prehistory, direction and gaps to the middle in packet_blocks().
    A town translates with its entrance indices intact. Seals can change.
    """
    d = block.shift
    if (d > 0 and start < 650) or (d < 0 and start > -234):
        raise ValueError("use an untouched strip beyond the checkpoint")
    rows = defaultdict(lambda: defaultdict(list))
    for dt, (x, y, z), tag, port in block.visits:
        target = start + (x - start) % abs(d)
        copies = (target - x) // d
        assert copies >= 0 and x + copies*d == target
        # The only exchanges in the return permutation are disjoint pairs.
        assert block.permutation[block.permutation[tag]] == tag
        seal = block.permutation[tag] if copies % 2 else tag
        rows[target, y, z][START + dt + copies*block.period].append(port if doors else seal)
    return {xyz: {t: tuple(sorted(names)) for t, names in sorted(row.items())}
            for xyz, row in rows.items()}


def relative(row):
    origin = min(row)
    return {t-origin: seals for t, seals in row.items()}


def witnesses(blocks):
    """Two finite alphabets of entire binary histories, on local clocks."""
    return {side: [frozenset(relative(row)) for row in strip(blocks[side], x).values()]
            for side, x in ((-1, -234), (1, 650))}


def answers(rows, times):
    return Counter("".join("1" if t in row else "0" for t in times) for row in rows)


def untimed(row):
    """Three instruments on the same calls. Only the investigator gets a total."""
    calls = row.values()
    trade = hear_trade(calls) is not None
    counter = hear_trade(calls, register=True) is not None
    return trade, counter, hear_doors(arrival_marks(calls))


def door_counts(block, start):
    rows = strip(block, start, doors=True)
    trade, counter, answers = zip(*(untimed(row) for row in rows.values()))
    return sum(trade), sum(counter), dict(Counter(answers))


def strip_counts(block, start):
    first = strip(block, start)
    second = strip(block, start + block.shift)
    changed = different = multi = occupied = 0
    hist = Counter()
    for (x, y, z), row in first.items():
        other = second[x+block.shift, y, z]
        assert min(other) == min(row) + block.period
        a, b = relative(row), relative(other)
        assert a.keys() == b.keys()
        occupied += len(a)
        changed += a != b
        observed, endings = report(a, max(a))
        hist.update(observed.closed)
        for t, _, tags in endings:
            different += tags != b[t]
            multi += len(tags) > 1
    return dict(sites=len(first), ones=occupied, closed=sum(hist.values()), max=max(hist),
                even=sum(n for k, n in hist.items() if k%2 == 0),
                changed=changed, endings=different, several=multi)


def show_tapes():
    print("\nA star of silences. One bit per junction per knock, open at 80.")
    post = opened(4, 4, 80)
    for rule in ("local", "held"):
        rows = record(Room(post, rule, track_first=False), 96)
        print(" ", rule, census(rows, 96))
        print("  Through knock 5 at (-1,-3,-2)", report(rows[-1, -3, -2], 5))
    _, blocks = packet_blocks()
    tapes = witnesses(blocks)
    for side, start in ((-1, -234), (1, 650)):
        print("  Fresh strip starting at", start, strip_counts(blocks[side], start))
        print("   No clock. Trades alone, with counter, then door marks:",
              door_counts(blocks[side], start))
        for times in ((7, 8, 22), (8, 26), (86, 156)):
            print("   ", times, dict(answers(tapes[side], times)))


if __name__ == "__main__":
    show_tapes()
