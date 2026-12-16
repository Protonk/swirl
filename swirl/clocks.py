"""The investigator's walks, clock readings, and rounding laws."""

from collections import Counter
from fractions import Fraction
from math import exp, expm1, floor, log


def dial_lap(start, credits):
    reports = []
    hand = start
    for credit in credits:
        ticks, hand = divmod(hand + credit, 12)
        reports.append((ticks, hand == 0))
    return tuple(reports)


def walk(steps):
    """Yield the exact arrival and the halving bit of each multiplication."""
    position = Fraction(1)
    for _ in range(steps):
        position *= Fraction(3, 2)
        halved = position >= 2
        if halved:
            position /= 2
        yield position, int(halved)


def bent(phase):
    if phase <= Fraction(2, 3):
        return phase
    if phase <= Fraction(3, 4):
        return 2 * phase - Fraction(2, 3)
    return (2 * phase + 1) / 3


def payment(opening, closing, turns):
    return closing - opening + turns


def rounded(value, rng):
    lower = floor(value)
    return lower + int(rng.random() < value - lower)


def shared_counts(steps, stride, rng):
    origin = rng.random()
    previous = rounded(origin, rng)
    for j in range(1, steps + 1):
        current = rounded(origin + j * stride, rng)
        yield current - previous
        previous = current


def independent_counts(steps, stride, rng):
    for _ in range(steps):
        origin = rng.random()
        left = rounded(origin, rng)
        right = rounded(origin + stride, rng)
        yield right - left


def rounded_span_law(span):
    """Integrate the law of round(x + span) - round(x) at distinct boundaries.

    x is uniform. Conditional probabilities are quadratic between floor
    changes. Simpson integration on each piece is exact for rational span.
    """
    span = Fraction(span)
    split = 1 - (span % 1)
    cuts = sorted({Fraction(0), split, Fraction(1)})
    law = Counter()
    for lo, hi in zip(cuts, cuts[1:]):
        mid = (lo + hi) / 2
        right_floor = floor(mid + span)
        for x, weight in ((lo, 1), (mid, 4), (hi, 1)):
            # At a cut evaluate this piece's polynomial by its one-sided limit.
            p = x + span - right_floor
            area = (hi - lo) * weight / 6
            for left, p_left in ((0, 1 - x), (1, x)):
                for right, p_right in ((right_floor, 1 - p), (right_floor + 1, p)):
                    law[right - left] += area * p_left * p_right
    return +law


def disk_ratio(radius, layers):
    """V(R - k log 2) / V(R), computed without large hyperbolic cosines."""
    depth = layers * log(2)
    if layers < 0 or radius <= 0 or depth > radius:
        raise ValueError("both disk radii must exist and the outer area must be positive")
    return exp(-depth) * (expm1(depth - radius) / expm1(-radius))**2
