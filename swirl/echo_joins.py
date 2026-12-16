"""Reread one echo clock. Keep the switch, phase and pennies off Dido's tape."""

from fractions import Fraction
from itertools import islice
from math import exp, floor, log1p, log2
from random import Random
from typing import NamedTuple

from .dido import delayed_echo_score, echo_spread, extreme_joins, first_echo_gap, penny_bound
from .dido import shared_stride_range, sliding_count_variance, third_echo_score


class Join(NamedTuple):
    incoming: int
    outgoing: int
    reread: bool


def switch_chance(p, incoming_bit, penny):
    """The incoming reading is already committed. None selects independent switches."""
    if penny is None:
        return p
    return 2 * p if incoming_bit == penny else 0


def joins(steps, stride, p, rng, *, pennies=None, origin=None):
    """Yield both readings at cuts 0..steps, including the two unused sides.

    A penny is the retained rounding bit from the last reread in its slot.
    Each request uses fresh randomness, even when the answers agree.
    """
    if steps < 0 or stride <= 0 or not 0 <= p <= 1:
        raise ValueError("check the horizon, stride and switch probability")
    if pennies is not None and (pennies < 1 or p > Fraction(1, 2)):
        raise ValueError("the penny clock requires d >= 1 and p <= 1/2")
    if origin is None:
        origin = rng.random()
    if not 0 <= origin < 1:
        raise ValueError("the starting phase must lie in [0,1)")
    pocket = [rng.randrange(2) for _ in range(pennies or 0)]
    for j in range(steps + 1):
        position = origin + j * stride
        base = floor(position)
        u = position - base
        first = int(rng.random() < u)
        face = pocket[j % pennies] if pocket else None
        chance = switch_chance(p, first, face)
        again = chance == 1 or (chance > 0 and rng.random() < chance)
        second = int(rng.random() < u) if again else first
        if again and pocket:
            pocket[j % pennies] = second
        yield Join(base + first, base + second, again)


def receiver(history):
    """Dido can wait, but the clock must still execute every intervening join."""
    tape = reports(history)

    def read_after(skip):
        if skip < 0:
            raise ValueError("the clock can only advance")
        return next(islice(tape, skip, None))

    return read_after


def reports(history):
    """Issue the interval counts one at a time, before any loss in transmission."""
    cuts = iter(history)
    last = next(cuts)
    for cut in cuts:
        yield cut.incoming - last.outgoing
        last = cut


def deliver(counts, keep, rng):
    """A separate draw per envelope. Deliver no dates or gap lengths."""
    if not 0 < keep <= 1:
        raise ValueError("use a retention probability in (0,1]")
    for count in counts:
        if rng.random() < keep:
            yield count


def half_clock(length, *, pennies=None, seed=25):
    """The public tape in Penny For Your Thoughts? None runs the free clock."""
    return reports(joins(length, 1, .5, Random(seed), pennies=pennies, origin=.5))


def max_contrast_keep(pennies):
    """Retention maximizing the stationary mark deficit per delivered triple."""
    d = pennies
    if not isinstance(d, int) or d < 1:
        raise ValueError("the peak requires a positive penny count")
    if d == 1:
        return 1.0
    # The derivative has the sign of a decreasing function with one root here.
    low, high = 0.0, 2 / (d + 1)
    for _ in range(55):
        q = (low + high) / 2
        slope = 2 * (2 - (d + 1)*q) - exp(d * log1p(-q)) * (2 + (d - 1)*q)
        if slope > 0:
            low = q
        else:
            high = q
    return (low + high) / 2


def clock_return_probability(keep, pennies=None, *, length=None):
    """Chance the two outer slips share a scrap, ruling out a pair of zeros.

    Pool triples over the half-mark clock and independent delivery. Omit
    length for the stationary law. Supply a Fraction for exact arithmetic.
    A missing opportunity to form a triple gives None.
    """
    if not 0 <= keep <= 1:
        raise ValueError("keep must lie in [0,1]")
    if pennies is not None and (not isinstance(pennies, int) or pennies < 1):
        raise ValueError("use a positive penny count or None")
    if length is not None and (not isinstance(length, int) or length < 0):
        raise ValueError("use a nonnegative tape length")
    if not keep or (length is not None and length < 3):
        return None
    one = Fraction(1) if isinstance(keep, (int, Fraction)) else 1.0
    if pennies is None:
        return 0 * one
    d, lost = pennies, one - keep
    if length is None:
        # q^2 R'(1-q), for R(z) = z^d / (4 (1 - z^d/2)).
        return keep**2 * d * lost**(d-1) / (2 - lost**d)**2

    # There are length-k-1 placements with k interior slips. The common
    # factor keep^3 cancels. Only every d-th gap can return the same scrap.
    total = returns = 0
    power, same = one, one / 4
    for k in range(1, length - 1):
        weight = (length - k - 1) * k * power
        total += weight
        if k % d == 0:
            returns += weight * same
            same /= 2
        following = power * lost
        if not following or (lost < 1 and following == power):
            break
        power = following
    return returns / total


def clock_mark_rate(keep, pennies=None, *, length=None):
    """Pooled probability of a mark under the half-mark clock model."""
    same = clock_return_probability(keep, pennies, length=length)
    return None if same is None else (1 - same) / 16


def delayed_trial(stages, seed, pennies):
    length = sum(2**s * s*(s+5)//2 for s in range(1, stages+1))
    read = receiver(joins(length, log2(5/2), .5, Random(seed), pennies=pennies))
    return [delayed_echo_score(s, read) for s in range(1, stages+1)]


def show_echo_joins():
    print("\nF. Does the clock read again?")
    pencil = [Join(1, 1, False), Join(1, 2, True), Join(2, 2, False),
              Join(5, 5, False), Join(6, 6, False)]
    counts = list(reports(pencil))
    print("  counts:", counts, " shared stride range:", shared_stride_range(counts))
    print("  incoming minus outgoing at named joins:", extreme_joins(counts))
    print("  first equal-width witness:", first_echo_gap(counts))

    steps, limit, seed = 20000, 512, 25
    print(f"One tape per row, {steps} intervals each, RNG restarted at seed {seed}.")
    print(f"Find the first gap >= 4 through interval {limit}. A dash is a censored wait.")
    print("    p   pennies   end  width   totals    empirical variance at widths 1, 2, 4, 16, 64")
    for d in (None, 1, 3):
        rates = (0, 1/8, 1/4, 1/2, 1) if d is None else (1/2,)
        for p in rates:
            tape = list(reports(joins(steps, log2(5/2), p, Random(seed), pennies=d)))
            gap = first_echo_gap(tape[:limit])
            wait = (f"{gap.b+gap.width:>4} {gap.width:>6}   {gap.first:>3},{gap.second:<3}"
                    if gap else "   -      -         -")
            variances = [sliding_count_variance(tape, m) for m in (1, 2, 4, 16, 64)]
            print(f"{str(Fraction(p)):>5} {str(d or 'none'):>9}  {wait}   " +
                  "".join(f"{v:>8.4f}" for v in variances))
            if p == 1/2:
                spreads = [echo_spread(tape, m) for m in (1, 2, 3, 4, 8, 16, 64)]
                print("  spreads at widths 1, 2, 3, 4, 8, 16, 64:", spreads,
                      "  pennies required >=", penny_bound(max(spreads)))

    print(f"Two counts per pair, p=1/2, one continuing clock per row (seed {seed}).")
    print("  pennies     stage 8   stage 9  stage 10      limit")
    for d in (None, 1, 3):
        scores = delayed_trial(10, seed, d)
        print(f"{str(d or 'none'):>9}  " + "".join(f"{float(v):>10.5f}" for v in scores[-3:]) +
              f"{'1/12' if d else '0':>11}")

    print(f"Outside two of each three arrivals, p=1/2, 200000 intervals (seeds {seed}, {seed+1}).")
    print("  pennies    intact   half delivered, no dates")
    for d in (None, 1, 3):
        tape = list(reports(joins(200000, log2(5/2), .5, Random(seed), pennies=d)))
        thin = deliver(tape, .5, Random(seed+1))
        print(f"{str(d or 'none'):>9} {float(third_echo_score(tape)):>9.5f}"
              f"{float(third_echo_score(thin)):>12.5f}")


if __name__ == "__main__":
    show_echo_joins()
