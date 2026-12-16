"""Repeat Fable's six histogram disguises and controls. No search or optimisation."""

from fractions import Fraction
from math import log2
from pathlib import Path
from random import Random
from statistics import mean, pstdev
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl.dido import third_echo_score
from swirl.echo_joins import joins, reports


STRIDE = log2(5 / 2)
STEPS = 1_000_000
SEEDS = (25, 27, 29, 31)


def histogram(t):
    """Uniform starting phase, 1 < t < 2. See the derivation in README.md."""
    low, high = (2 - t)**3 / 6, (t - 1)**3 / 6
    two = t - 1 + low - 2*high
    return low, 1 - low - two - high, two, high


def disguise(target):
    # Check the histogram exactly at the machine's rational approximation to rho.
    source = histogram(Fraction(STRIDE))
    desired = histogram(target)
    ratios = [b/a for a, b in zip(source, desired)]
    scale = 1 / max(ratios)
    keep = [scale*r for r in ratios]
    retained = [a*q for a, q in zip(source, keep)]
    assert min(keep) > 0 and max(keep) == 1
    assert sum(retained) == scale
    assert tuple(w/scale for w in retained) == desired
    return tuple(map(float, keep))


def replay(p, pennies, posts):
    scores = {name: [] for name in posts}
    for seed in SEEDS:
        tape = list(reports(joins(STEPS, STRIDE, p, Random(seed), pennies=pennies)))
        for name, rates in posts.items():
            # Reuse the same post draws across rules, one per original slip.
            draw = Random(seed + 1).random
            arrivals = (c for c in tape if draw() < rates[c])
            scores[name].append(float(third_echo_score(arrivals)))
    for name, values in scores.items():
        print(f"{name:18} {mean(values):+.5f}  {pstdev(values):.5f}")


if __name__ == "__main__":
    controls = {"honest half": (0.5,)*4, "lose every zero": (0, 1, 1, 1)}
    posts = controls.copy()
    for tenth in (11, 12, 14, 15, 16, 18):
        posts[f"target {tenth/10:.1f}"] = disguise(Fraction(tenth, 10))
    for p in (0, 0.5):
        print(f"No pennies, p={p}    mean      sd")
        replay(p, None, posts)
    print("Three pennies, p=0.5 (controls only)")
    replay(0.5, 3, controls)
