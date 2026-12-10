"""What Dido can compute from a public record."""

from fractions import Fraction
from itertools import accumulate
from statistics import pvariance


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
