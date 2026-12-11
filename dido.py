"""What Dido can compute from a public record."""

from fractions import Fraction
from itertools import accumulate
from math import cos, gcd, inf, isqrt, radians, sin
from statistics import pvariance
from typing import NamedTuple, Optional, Tuple


def _relative_window(flashes):
    """Count the cards and sum their signs with a red reference at site 0."""
    relative_sign = 1  # choose a label for the unseen predecessor
    length = sign_sum = 0
    for changed in flashes:
        if changed not in (0, 1):
            raise ValueError("a flash report must be a bit")
        if changed:
            relative_sign = -relative_sign
        length += 1
        sign_sum += relative_sign
    return length, sign_sum


def squared_red_error(flashes):
    """Read one change bit per card, including the comparison entering card 1."""
    _, sign_sum = _relative_window(flashes)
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


def red_counts(flashes, predecessor=None):
    """Exact support on a legal ordered tape of either deal, optionally with card 0."""
    if predecessor not in (None, "R", "B"):
        raise ValueError("the reference card must be R or B")
    length, balance = _relative_window(flashes)
    k = (length + balance) // 2
    if predecessor == "R":
        return {k}
    if predecessor == "B":
        return {length - k}
    return {k, length - k}


def red_counts_from_total(length, total, deal, offset=None):
    """Possible red counts after discarding the order of the entry flashes."""
    if deal == "paired":
        counts = set()
        for square in squared_errors_from_total(length, total, offset):
            imbalance = isqrt(int(4 * square))
            counts.update(((length - imbalance) // 2, (length + imbalance) // 2))
        return counts
    if deal != "independent" or offset is not None or length < 0:
        raise ValueError("specify an independent deal or a paired deal with optional offset")
    if not 0 <= total <= length:
        return set()
    if length == 0:
        return {0}
    counts = set()
    for internal_changes in (total, total - 1):  # the entry comparison may have flashed
        if 0 <= internal_changes < length:
            if internal_changes == 0:
                counts.update((0, length))
            else:
                fewer_runs = (internal_changes + 1) // 2
                counts.update(range(fewer_runs, length - fewer_runs + 1))
    return counts


def _least_divisor(n):
    """Smallest divisor greater than one, for a public candidate n >= 2."""
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return d
    return n


def prime_power_base(n):
    """Return p if the public candidate is p**e for e >= 1."""
    if n < 2:
        return None
    p = _least_divisor(n)
    while n % p == 0:
        n //= p
    return p if n == 1 else None


def valuation(n, p):
    """Exponent on a public nonnegative candidate. Every p**e divides zero."""
    if n < 0 or p < 2 or _least_divisor(p) != p:
        raise ValueError("expected a nonnegative integer and a prime")
    if n == 0:
        return inf
    exponent = 0
    while n % p == 0:
        exponent += 1
        n //= p
    return exponent


def card_arithmetic(counts, modulus, prime):
    """A singleton answer set settles that question on the supplied public support."""
    if modulus < 1:
        raise ValueError("use a positive divisor for divisibility and coprimality")
    counts = set(counts)
    return {
        "divisible": {n % modulus == 0 for n in counts},
        "valuation": {valuation(n, prime) for n in counts},
        "coprime": {gcd(n, modulus) == 1 for n in counts},
        "prime": {n >= 2 and _least_divisor(n) == n for n in counts},
        "prime_power": {prime_power_base(n) is not None for n in counts},
    }


class DialFilm(NamedTuple):
    """Calibrated pair orders, public strokes (None for a free choice), end-tick lamps."""
    orders: Tuple[int, ...]
    strokes: Tuple[Optional[int], ...]
    lamps: Tuple[Tuple[bool, ...], ...]


def final_lamp_reading(frames, *, latch_ab):
    """Read the stream once, keeping the last frame and, if armed, AB on tick 1."""
    last = saved = None
    for tick, frame in enumerate(frames, 1):
        if latch_ab and tick == 1:
            saved = frame[0]
        last = frame
    if last is None:
        raise ValueError("the late reading requires at least one frame")
    return last, saved


def _lcm(a, b):
    return a // gcd(a, b) * b


class ProductAnswers(NamedTuple):
    """All possible products at one cut of a legal film, by divisibility tests."""
    fixed_product: int
    required: int  # least possible product of free instructions by the cut
    fixed_only: bool
    dark_tests: Tuple[Tuple[int, int], ...]  # (unmet order, required free product at its block)

    @property
    def common_divisor(self):
        return self.fixed_product * self.required

    def allows(self, n):
        if n < 1 or n % self.common_divisor:
            return False
        if self.fixed_only:
            return n == self.common_divisor
        free_product = n // self.fixed_product
        return all(_lcm(free_product, later_required) % order != 0
                   for order, later_required in self.dark_tests)

    def valuations(self, p):
        """Inclusive minimum and maximum on the film. None means no upper bound."""
        low = valuation(self.common_divisor, p)
        if self.fixed_only:
            return low, low
        # Beyond every lamp's exponent, further p's cannot change any test.
        depth = max((valuation(order, p) for order, _ in self.dark_tests), default=0)
        candidate = self.common_divisor
        for extra in range(1, depth + 1):
            candidate *= p
            if not self.allows(candidate):
                return low, low + extra - 1
        return low, None

    def power_exponents(self, p):
        """Exactly which positive exponents e permit the candidate p**e."""
        low, high = self.valuations(p)
        if p**low != self.common_divisor or high == 0:
            return None
        return max(1, low), high


def product_answers(film, cut=None):
    """Decode N at cut 0..T using all T frames. Free instructions are positive integers."""
    if cut is None:
        cut = len(film.strokes)
    if len(film.lamps) != len(film.strokes) or not 0 <= cut <= len(film.strokes):
        raise ValueError("one lamp frame per stroke and a cut in the film are required")
    if any(order < 1 for order in film.orders):
        raise ValueError("comparison orders must be positive")
    fixed = cut_fixed = 1
    cut_block = 0
    required, dark = [1], [set()]
    for tick, (stroke, frame) in enumerate(zip(film.strokes, film.lamps), 1):
        if stroke is None:
            required.append(required[-1])
            dark.append(set())
        elif stroke >= 1:
            fixed *= stroke
        else:
            raise ValueError("a printed multiplier must be positive")
        if len(frame) != len(film.orders):
            raise ValueError("each frame needs one bit per comparison")
        for order, lit in zip(film.orders, frame):
            if lit not in (False, True):
                raise ValueError("lamp readings must be bits")
            reduced = order // gcd(order, fixed)
            if lit:
                required[-1] = _lcm(required[-1], reduced)
            else:
                dark[-1].add(reduced)
        if tick == cut:
            cut_fixed, cut_block = fixed, len(required) - 1
    if required[0] != 1 or any(minimum % order == 0
                               for minimum, unlit in zip(required, dark) for order in unlit):
        raise ValueError("no instruction history produces these lamp readings")
    tests = {(order, required[b]) for b in range(cut_block, len(required)) for order in dark[b]}
    return ProductAnswers(cut_fixed, required[cut_block], cut_block == 0, tuple(sorted(tests)))
