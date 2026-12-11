"""What Dido can compute from a public record."""

from fractions import Fraction
from itertools import accumulate
from math import cos, radians, sin
from statistics import pvariance
from typing import NamedTuple, Optional, Tuple


def squared_red_error(flashes):
    """Read one change bit per card, including the comparison entering card 1."""
    relative_sign = 1  # choose a label for the unseen predecessor
    sign_sum = 0
    for changed in flashes:
        if changed not in (0, 1):
            raise ValueError("a flash report must be a bit")
        if changed:
            relative_sign = -relative_sign
        sign_sum += relative_sign
    return Fraction(sign_sum**2, 4)


def squared_errors_from_total(length, total, offset=None):
    """All possible answers in the paired model. Card 0 is the predecessor.

    Pairs start at indices congruent to offset mod 2. An impossible record
    has an empty answer set.
    """
    if length < 0 or offset not in (None, 0, 1):
        raise ValueError("expected a nonnegative length and a binary offset")
    answers = set()
    for phase in ((0, 1) if offset is None else (offset,)):
        forced_flashes = (length + 1 - phase) // 2
        if forced_flashes <= total <= length:
            if length % 2:
                answers.add(Fraction(1, 4))
            else:
                answers.add(Fraction(total % 2 if phase == 0 else 0))
    return answers


def estimate_stride(interval_counts):
    """Return the number of reported events per interval on the return clock."""
    if not interval_counts:
        raise ValueError("at least one return interval is needed")
    return Fraction(sum(interval_counts), len(interval_counts))


def sliding_count_variance(interval_counts, width):
    """Empirical variance over all width-interval windows on this tape."""
    if not 1 <= width <= len(interval_counts):
        raise ValueError("window must fit the record")
    prefix = list(accumulate(interval_counts, initial=0))
    return pvariance(prefix[j + width] - prefix[j] for j in range(len(prefix) - width))


class FlockSetup(NamedTuple):
    """Public recipe for the initial coordinates in notebook D (metres)."""
    layout: str = "closed"
    alice_distance: float = 8.0
    gate_distance: Optional[float] = None


Point = Tuple[float, float, float]


class BirdRecord(NamedTuple):
    """One frame interval starting at release. The clock reads model steps."""
    setup: FlockSetup
    sign: int
    start: Point
    finish: Point
    steps: Fraction


def signed_travel(record):
    """Displacement along the imposed turn, in metres."""
    return record.sign * (record.finish[2] - record.start[2])


def heading_counts(record):
    """Decode (straight moves, tilted moves) on a legal noiseless base-release record."""
    if record.setup not in (FlockSetup(), FlockSetup("open")) or not 0 <= record.steps <= 1:
        raise ValueError("the two-heading decoder is certified only through the first base step")
    angle = radians(2)
    tilted = round(signed_travel(record) / (0.2 * sin(angle)))
    forward_distance = record.finish[0] - record.start[0]
    straight = round(forward_distance / 0.2 - tilted * cos(angle))
    return straight, tilted


def excludes_seven(record):
    """Certificates from a release frame. False means this test gives no exclusion."""
    if not 0 < record.steps <= 1:
        return False
    if record.setup.layout == "closed" and 8 <= record.setup.alice_distance <= 16:
        return signed_travel(record) > 0
    if record.setup == FlockSetup("open"):
        straight, tilted = heading_counts(record)
        return tilted > 0 and straight + tilted == 9 * record.steps
    return False
