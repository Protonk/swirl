"""There and Back Again non-random number generator. See reports/tabanrng/."""

from argparse import ArgumentParser
from collections import Counter, deque
from decimal import Decimal
from fractions import Fraction
from itertools import groupby, islice, takewhile
from math import log10
from random import Random

from .dido import hear_answers


def _bounds(bits):
    """Strictly enclose log2(3/2) in units of 2**-bits, using integer arithmetic."""
    unit = 1 << bits

    def half_log(r):
        # atanh(1/r) = sum of 1/(j*r**j) for odd j. Each floor costs
        # less than one unit. From the first omitted power the tail costs <2.
        power, j, total = unit // r, 1, 0
        while power:
            total += power // j
            power //= r*r
            j += 2
        return total, total + j//2 + 2

    a, b = half_log(5)  # half of ln(3/2)
    c, d = half_log(3)  # half of ln 2
    return a*unit // d, b*unit // c + 1


def answers():
    """Eve's carries at informative ticks only. Refine precision on demand."""
    a, b, c, d = 0, 1, 1, 1
    bits = 32
    while True:
        lo, hi = _bounds(bits)
        # Compare the stride to (a+c)/(b+d) by updating the two signed
        # distances from the lower bound. A straddled cut earns no bit yet.
        left, right = b*lo - (a << bits), (c << bits) - d*lo
        while True:
            if left >= right:
                a, b = a+c, b+d
                left -= right
                yield 1
            elif right-left >= (b+d)*(hi-lo):
                c, d = a+c, b+d
                right -= left
                yield 0
            else:
                break
        bits *= 2


def appointments(word):
    """Attach the disclosure dates to a stream of decisions in order."""
    b = d = 1
    for bit in word:
        q = b+d
        if bit == 1:
            b = q
        elif bit == 0:
            d = q
        else:
            raise ValueError("an answer must be a bit")
        yield q, bit


def witness(word, *, through=None):
    """An interior rational stride. Optionally stop once all floors through N agree."""
    a, b, c, d = 0, 1, 1, 1
    source = iter(word)
    while through is None or b+d <= through:
        try:
            bit = next(source)
        except StopIteration:
            if through is not None:
                raise ValueError("more answers needed to settle the requested ticks") from None
            break
        if bit == 1:
            a, b = a+c, b+d
        elif bit == 0:
            c, d = a+c, b+d
        else:
            raise ValueError("an answer must be a bit")
    return Fraction(a+c, b+d)


def read_witness(rate):
    """Read the decisions back from one exact stride by subtractive division."""
    if not 0 < rate < 1:
        raise ValueError("use a stride strictly between zero and one")
    x, y = rate.numerator, rate.denominator - rate.numerator
    while True:
        if x >= y:  # equality belongs to the right child
            x -= y
            yield 1
        else:
            y -= x
            yield 0


def ticks(count, *, word=None, bins=1):
    """Yield (carry, arrival bin) on equal log arcs. Tick one starts at phase zero."""
    if not isinstance(count, int) or count < 0 or not isinstance(bins, int) or bins < 1:
        raise ValueError("use a nonnegative count and positive integral bin count")
    # The floor at n*bins determines both the turn and the phase bin at n.
    rate = witness(answers() if word is None else word, through=count*bins)
    p, q = rate.numerator, rate.denominator
    phase = 0
    for _ in range(count):
        carry, phase = divmod(phase + p, q)
        yield carry, phase*bins // q


def dial_dates(one, other, bins, stop):
    """First differing readings by stop, with an aligned and a half-sector dial.

    Both observers also get the original turn count. None means no separation
    on this window. Rotating the sectors does not move the turn counter.
    """
    if not isinstance(bins, int) or bins < 1 or not isinstance(stop, int) or stop < 1:
        raise ValueError("use a positive sector count and a positive final tick")

    def ratio(word):
        v = witness(word, through=2*bins*stop)
        return v.numerator*2*bins, v.denominator

    p, q = ratio(one)
    r, s = ratio(other)
    aligned = shifted = None
    for t in range(1, stop+1):
        u, v = t*p//q, t*r//s
        if u == v:
            continue
        # A boundary of one of the dials, or the original turn seam.
        if u//(2*bins) != v//(2*bins):
            return aligned or t, shifted or t
        if aligned is None and u//2 != v//2:
            aligned = t
        if shifted is None and ((u+1)//2) % bins != ((v+1)//2) % bins:
            shifted = t
        if aligned and shifted:
            break
    return aligned, shifted


def pairs(word, offset=0):
    """Count disjoint pairs of bytes, first bit most significant. Drop a short tail."""
    blocks = Counter()
    i = key = 0
    for bit in islice(word, offset, None):
        key = 2*key + bit
        i += 1
        if i == 16:
            blocks[key >> 8, key & 255] += 1
            key = i = 0
    return blocks


def trial(count=65536, seed=25):
    """Two controls and a second walk with the same observed physical past."""
    if count < 1:
        raise ValueError("read at least one bit")
    eve = bytes(islice(answers(), count))
    shuffled = bytearray(eve)
    Random(seed).shuffle(shuffled)
    rng = Random(seed)
    fresh = bytes(rng.getrandbits(1) for _ in range(count))
    shared = len(opening(eve, count))
    return {"eve": eve, "shuffle": bytes(shuffled), "seed": fresh,
            "shared": eve[:shared] + fresh[:count-shared]}


def opening(word, limit):
    """The informative questions answered through a fixed tick."""
    return list(takewhile(lambda row: row[0] <= limit, appointments(word)))


def show_tabanrng(count=65536, seed=25):
    print(f"\nTABANRNG   {count:,} bits per port   seed {seed}")
    print("                 cells         answers by cutoff    longest       final")
    print("            ticks  answers      sent    decoded         run  log10 tick")
    for name, word in trial(count, seed).items():
        physical = bytes(carry for carry, _ in ticks(count, word=word))
        if bytes(islice(read_witness(witness(word)), count)) != word:
            raise AssertionError("stride failed to reproduce its appointment tape")
        dated = opening(word, count)
        heard = {t for t, _ in dated}
        def knock(t):
            return t in heard if t <= count else None

        decoded = list(hear_answers(knock, word[0])) if dated else []
        if [(t, bit) for t, bit, _ in decoded] != dated[:len(decoded)]:
            raise AssertionError("Dido disagrees with the walk")
        (last, _), = deque(appointments(word), maxlen=1)
        longest = max(sum(1 for _ in run) for _, run in groupby(word))
        print(f"{name:9} {len(pairs(physical)):7} {len(pairs(word)):8} {len(dated):9}"
              f" {len(decoded):10} {longest:11} {log10(last):11.3f}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--port", choices=("summary", "tick", "answer", "phase", "date"),
                        default="summary", help="one value per line, phase bins numbered from 0")
    parser.add_argument("--count", type=int, default=65536)
    parser.add_argument("--bins", type=int, default=65536)
    parser.add_argument("--seed", type=int, default=25, help="summary controls only")
    args = parser.parse_args()
    if args.count < 1 or args.bins < 1:
        parser.error("count and bins must be positive")
    if args.port == "summary":
        show_tabanrng(args.count, args.seed)
    elif args.port == "answer":
        for bit in islice(answers(), args.count):
            print(bit)
    elif args.port == "date":
        for tick, _ in islice(appointments(answers()), args.count):
            print(Decimal(tick))
    else:
        for bit, bin_index in ticks(args.count, bins=args.bins if args.port == "phase" else 1):
            print(bin_index if args.port == "phase" else bit)


if __name__ == "__main__":
    main()
