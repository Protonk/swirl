"""Checks from the chalkboard. Run with Python 3 and the standard library.

An arc on a shear circle is divided by c = sqrt(3)/2. The reference
circle reads (q_start - q_end)/2. A word begins at frequency 2.
"""

from fractions import Fraction as Q
from math import isqrt
from itertools import combinations, product

START, MIDDLE, END = (Q(j, 64) for j in (3, 2, 1))


def arc(word, start, end):
    total = (start - end) / 2
    for i, eps in enumerate(word, 1):
        n = 2**i
        total += eps * (start**(n*n) - end**(n*n)) / (2**n * n*n)
    return total


def distances():
    """Two-term version of the hand example. Compare F/c by squaring."""
    bits = 360
    den = 1 << bits
    floor = isqrt(3 << (2 * bits - 2))
    c = Q(floor, den), Q(floor + 1, den)

    def root(eps, speed):
        lo, hi = 0, den//4
        while hi - lo > 1:
            j = (hi + lo)//2
            u = Q(j, den)
            if 3*(u/2 + eps*u**4/4)**2 < 4*speed**2:
                lo = j
            else:
                hi = j
        return Q(lo, den), Q(hi, den)

    def distance(eps, start):
        u, v = root(eps, start), root(eps, start/2)
        return (c[0]*arc((eps,), u[0], v[1]),
                c[1]*arc((eps,), u[1], v[0]))

    for start, printed in [(Q(1,32), "0.00000825906868848028"),
                           (Q(1,64), "0.000000516191372269091")]:
        longer, shorter = distance(-1, start), distance(1, start)
        unit = Q(1, 10**len(printed.split(".")[1]))
        least, most = longer[0]-shorter[1], longer[1]-shorter[0]
        assert Q(printed)-unit/2 < least <= most < Q(printed)+unit/2
    print("Both differences enclosed with 360 binary fractional places.")


def tracks():
    # The relative position of the leading edges moves 2*d cells.
    # Count disagreements on a literal circle of two half-black tracks.
    size = 64

    def black(i):
        return {(i + j) % size for j in range(size // 2)}

    b = [len(black(i) ^ black(0)) for i in range(size)]

    def record(start, arc, offset):
        return tuple(b[(start + turn + paint) % size]
                     for turn in (0, 2 * arc) for paint in (0, offset))

    good = tried = 0
    for offset in range(size):
        clearance = min(offset % 32, 32 - offset % 32)
        for step in range(1, 9):
            worst = 4 * step
            for start in range(size):
                a, b0, c, d = record(start, step, offset)
                change = max(abs(c - a), abs(d - b0))
                worst = min(worst, change)
                good += change == 4 * step
                tried += 1
            # Strictly interior corners require an extra integer cell
            # on both sides. Try half-cell starting phases too.
            assert (worst == 4 * step) == (clearance >= 2 * step - 1)
            half = [(b[i] + b[(i + 1) % size]) // 2 for i in range(size)]
            least = min(max(abs(half[(start + paint + 2*step) % size]
                                - half[(start + paint) % size])
                            for paint in (0, offset))
                        for start in range(size))
            assert (min(least, worst) == 4 * step) == (clearance >= 2 * step)
    # Two short arcs giving the same first two readings on one track
    # are still tied when the extra semicircle is the complement.
    assert record(-12, 8, 32) == record(-12, 4, 32)
    left = [record(t, 8, 16) for t in range(size)]
    right = [record(t, 4, 16) for t in range(size)]
    best = min(max(abs(i - j) for i, j in zip(x, y))
               for x in left for y in right)
    assert best == 8
    print(tried, "placements and strokes.", good, "read correctly.",
          "Quarter-turn separation for 8 versus 4 cells:", best)


def middle_reading():
    half = (START - MIDDLE) / 2
    for e in (-1, 1):
        def strokes(q):
            return arc((e,), START, q), arc((e,), q, END)

        first, last = strokes(MIDDLE)
        assert first - last == e * Q(25, 2**27)
        offset = e * half / 65536
        first, last = strokes(MIDDLE + 2 * offset)
        assert e * (first - last) < 0
        assert e * (first / (half - offset) - last / (half + offset)) > 0
        for k in range(1, 1024):
            q = START - (START - END) * Q(k, 1024)
            first, last = strokes(q)
            assert e * (first / (START - q) - last / (q - END)) > 0
    print("The false middle reverses both signs. 1,023 matched middles per sign checked.")


def scaled_arc(word, start, end, b, scale):
    """Integer numerator at denominator 2**scale, q coordinates in 2**(-b)."""
    total = (start - end) << (scale - b - 1)
    for i, eps in enumerate(word, 1):
        n = 2**i
        shift = scale - b*n*n - n - 2*i
        total += (eps * (start**(n*n) - end**(n*n))) << shift
    return total


def match(alpha, beta, bits=384):
    """At fixed total X match total Y by translating beta's q interval.

    Use monotonicity in the opening, proved in the note. Return a rational
    bracket containing an exact match. No tolerance counts as equality.
    """
    target = arc(alpha, START, END)
    n = 2**len(beta)
    scale = bits*n*n + n + 2*len(beta)
    goal = int(target * (1 << scale))
    assert Q(goal, 1 << scale) == target
    span = int((START - END) * (1 << bits))
    opening = int(START * (1 << bits))
    step = 1 << (bits - 8)

    def error(j):
        return beta[0] * (scaled_arc(beta, j, j - span, bits, scale) - goal)

    lo, hi = opening - step, opening + step
    assert error(lo) < 0 < error(hi)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if error(mid) < 0:
            lo = mid
        else:
            hi = mid
    lo, hi = Q(lo, 1 << bits), Q(hi, 1 << bits)
    for i in (1, 2, 3, 4):
        part = (START - END)*i/4
        value = arc(alpha, START, START - part)
        left = beta[0] * (arc(beta, lo, lo - part) - value)
        right = beta[0] * (arc(beta, hi, hi - part) - value)
        if i == 4:
            assert left <= 0 <= right
        else:
            assert left * right > 0
    return lo, hi


def check_date():
    """Four occasions. Vary the opening, the signs and the corner.

    Measure phases in units 2c and colour readings in units 4c.
    The relative trip is shorter than pi, hence at most one fold.
    """
    tests = accepted = 0
    for size in range(4):
        for word in product((-1, 1), repeat=size):
            for j in range(1, 17):
                opening = Q(j,16)
                for u, v in combinations((1,2,3,4,5,6), 2):
                    x = [opening * Q(i,16) for i in (0,u,v,7)]
                    y = [arc(word, opening, opening-2*z) for z in x]
                    corners = [Q(0), y[-1]]
                    corners += [(y[i]+y[i+1])/2 for i in range(3)]
                    for corner in corners:
                        lengths = [abs(p-corner) for p in y]
                        count = 0
                        for i in range(3):
                            slope = abs(lengths[i+1]-lengths[i])/(x[i+1]-x[i])
                            count += 12*abs(slope-1) < (Q(1,2)-2*x[i])**3
                        if opening <= Q(1,4):
                            assert count >= 2
                        if count >= 2 and word:
                            assert opening < Q(1,2)
                        tests += 1
                        accepted += count >= 2
    print("Date test:", tests, "records,", accepted, "certified.")


def endpoints():
    tails = [word for size in range(3) for word in product((-1, 1), repeat=size)]
    pairs = 0
    for e in (-1, 1):
        for a, b in combinations(tails, 2):
            match((e,) + a, (e,) + b)
            pairs += 1
    print(pairs, "pairs through frequency 8. Endpoints matched, quarters and middle separated.")


if __name__ == "__main__":
    distances()
    tracks()
    middle_reading()
    check_date()
    endpoints()
