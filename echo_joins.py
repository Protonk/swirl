"""Reread one echo clock. Keep the switch, phase and pennies off Dido's tape."""

from fractions import Fraction
from itertools import islice
from math import floor, log2
from random import Random
from typing import NamedTuple

from dido import delayed_echo_score, echo_spread, extreme_joins, first_echo_gap, penny_bound
from dido import shared_stride_range, sliding_count_variance, third_echo_score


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
