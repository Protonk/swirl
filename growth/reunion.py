"""Reunite the readers at the bell. Run python3 -m growth.reunion."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product

from swirl.dido import TURN_GATE, tell_friend, turn_penny
from . import gibbs
from .exposures import LENGTH, PERIOD, STARTS, WIDTH, fresh, listen, tape, windows
from .packets import packet_blocks
from .room import Room, opened
from .tapes import junctions

STOP = 8192
MODES = ("apart", "carry", "restamp", "together")
DIALS = (STARTS, STARTS+1)
BITS = range(5, 17)


def deliveries(hits, phase, mode):
    """Delivery, date offered to the gate, observer and bit. Flush the last bit."""
    if mode not in MODES:
        raise ValueError("unknown arrangement")
    for r in listen(tape(hits), phase, 2 if mode == "together" else 0):
        wait = 2 if mode in ("carry", "restamp") and r.observer == "Dido" else 0
        yield r.date+wait, r.date+(wait if mode == "restamp" else 0), r.observer, r.bit


def trials(rows, phase, mode="apart"):
    """One pair of positive date lists per junction, plus the referee's truth."""
    for row in rows.values():
        a, d = [], []
        for _, date, observer, bit in deliveries(row, phase, mode):
            if bit:
                (a if observer == "Alice" else d).append(date)
        yield tuple(a), tuple(d), any(windows(tape(row)))


def scores(rows, mode, gate=TURN_GATE):
    errors = []
    for phase in range(PERIOD):
        errors.append(sum(turn_penny(a+d, gate=gate) != target
                          for a, d, target in trials(rows, phase, mode)))
    return errors


def gates(rows):
    """Exhaust every shared, periodic flip/leave rule through twelve places."""
    traces = {(tuple(sorted(a+d)), target)
              for phase in range(PERIOD) for a, d, target in trials(rows, phase)}
    for size in range(1, 13):
        yield [g for g in product((False, True), repeat=size)
               if all(turn_penny(dates, gate=g) == target for dates, target in traces)]


def messages(pairs, sender, shared=False):
    """Price a fixed one-way word. Build and exercise its inverse on every tape."""
    choices = defaultdict(set)
    for a, d, truth in pairs:
        key = ((a, d)[1-sender], truth if shared else None)
        choices[key].add((a, d)[sender])
    width = (max(map(len, choices.values()))-1).bit_length()
    for possible in choices.values():
        code = {}
        for dates in possible:
            word = tell_friend(dates, second=width == 2, shared=shared)
            assert len(word) == width
            assert code.setdefault(word, dates) == dates
    return width


def observe(stop=STOP):
    """Independent replay. Store only occupied knocks in each first exposure run."""
    room = Room(opened(4, 4, 80), track_first=False)
    first, rows = {}, defaultdict(list)
    for t in range(stop+1):
        if t:
            room.step()
        for xyz in junctions(room):
            origin = first.setdefault(xyz, t)
            if origin+LENGTH-1 <= stop and t-origin < LENGTH:
                rows[xyz].append(t-origin)
    return rows


def qualifying(hits):
    """Every qualifying interval covers three consecutive occupied knocks."""
    good = set()
    for i in range(2, len(hits)):
        good.update(range(max(0, hits[i]-WIDTH+1), min(STARTS, hits[i-2]+1)))
    return sorted(good)


def reports(rows, mode="apart", exchange=False):
    """Phase zero. Positive starts only, each recovered by subtracting six."""
    if mode not in MODES or (exchange and mode != "apart"):
        raise ValueError("exchange the original tapes only")
    result, groups = {}, defaultdict(list)
    for xyz, hits in sorted(rows.items()):
        good = qualifying(hits)
        a = tuple(s for s in good if (s+WIDTH) % PERIOD == 0)
        d = tuple(s for s in good if s % PERIOD == 0)
        if mode == "restamp":
            d = tuple(s+2 for s in d)
        if mode == "together":
            d = a
        result[xyz] = a, d
        groups[len(d)].append(xyz)
    if exchange:
        for group in groups.values():
            tapes = [result[p][1] for p in group]
            for i, p in enumerate(group):
                result[p] = result[p][0], tapes[(i+len(group)//2) % len(group)]
    return result


def eligible(pair, mode, patience):
    a, d = pair
    return abs(a - d - (2 if mode == "carry" else 0)) <= patience


def dispatched(pair, mode):
    """The junction emits a point as soon as the later bit reaches it."""
    a, d = pair
    return max(a, d + (2 if mode == "carry" else 0)) + WIDTH


def pairs(records, mode="apart", patience=STARTS):
    """Match by junction and rank, never by proximity or the identity of a letter."""
    return Counter(key for a, d in records.values() for key in zip(a, d)
                   if eligible(key, mode, patience))


@lru_cache(None)
def rim(dial):
    if dial not in DIALS:
        raise ValueError("use the full calendar, with at most one extra place")
    angle = gibbs.divide(gibbs.times(gibbs.pi, 2), dial)
    step = gibbs.trig(0, angle), gibbs.trig(1, angle)
    points = [(gibbs.one, gibbs.zero)]
    for i in range(1, STARTS):
        c, s = gibbs.product(points[-1], step)
        # At ±1/6 turn the ordinate is exactly -1/2. Two such
        # endpoints give a tie on every odd scale. Round toward +infinity.
        if 6*i in (dial, 5*dial):
            c = gibbs.divide(gibbs.one, 2)
        points.append((c, s))
    return points


def pixel(pair, dial, bits):
    """Certify both rounded coordinates of the chord midpoint, north at zero."""
    if bits not in BITS:
        raise ValueError("use 5 through 16 bits on each axis")
    a, d = pair
    ca, sa = rim(dial)[a]
    cd, sd = rim(dial)[d]
    scale = (1 << (bits-1))-1

    def rounded(interval):
        # The interval encloses twice the coordinate in units of 1/D.
        lo, hi = ((x*scale+gibbs.D)//(2*gibbs.D) for x in interval)
        assert lo == hi, (pair, dial, bits)
        return lo

    return rounded(gibbs.add(sa, sd)), rounded(gibbs.sub(gibbs.zero, gibbs.add(ca, cd)))


def calendar(mode="apart", patience=STARTS):
    """All legal ordered pairs before learning anything about the actual mail."""
    a = range(2, STARTS, PERIOD)
    possible = zip(a, a) if mode == "together" else product(
        a, a if mode == "restamp" else range(0, STARTS, PERIOD))
    return (key for key in possible if eligible(key, mode, patience))


def audit(counts, dial, bits, mode="apart", patience=STARTS, timed=False):
    """Read one pixel at a time. A local index can disambiguate its dates."""
    cells = {key: (pixel(key, dial, bits), dispatched(key, mode) if timed else None)
             for key in calendar(mode, patience)}
    sizes = Counter(cells.values())
    occupied = Counter()
    for key, n in counts.items():
        occupied[cells[key]] += n
    single = sum(n for cell, n in occupied.items() if sizes[cell] == 1)
    repair = sum(n*(sizes[cell]-1).bit_length() for cell, n in occupied.items())
    return len({p for p, t in occupied}), single, sum(x == 1 for x in sizes.values()), repair


def show_reunion():
    rows = fresh(packet_blocks()[1])
    print("\nMeet at the bell. Errors by phase on the two strips.")
    for mode in MODES:
        print(" ", mode, scores(rows, mode))
    print("  Number of gates at periods 1 through 12", list(map(len, gates(rows))))
    for f in range(PERIOD):
        test = list(trials(rows, f))
        print("  Phase", f, "bits from Alice and Dido, alone / with verdict",
              [[messages(test, i, share) for i in (0, 1)] for share in (False, True)])
    sky = observe()
    print("  Completed junctions", len(sky), "through", STOP)
    for mode in (*MODES, "exchange"):
        records = reports(sky, exchange=True) if mode == "exchange" else reports(sky, mode)
        counts = pairs(records)
        print(" ", mode, "pairs, distinct, inside half radius, centre",
              sum(counts.values()), len(counts),
              sum(n for (a, d), n in counts.items() if 172 < abs(a-d) < 344),
              sum(n for (a, d), n in counts.items() if abs(a-d) == 258))
        if mode in ("apart", "carry"):
            print("    pairs within 0, 2, 258, 260 knocks",
                  [sum(pairs(records, mode, w).values()) for w in (0, 2, 258, 260)])
    counts = pairs(reports(sky))
    for mode in ("apart", "carry"):
        print("  With a clock at the receiver", mode, audit(counts, 516, 12, mode, timed=True))
    print("  Dial, bits per axis, occupied cells, readable reports, readable calendar, repair bits")
    for dial in DIALS:
        for bits in BITS:
            print(" ", dial, bits, *audit(counts, dial, bits))


if __name__ == "__main__":
    show_reunion()
