"""Landfall's continued actions, with two ways to perform the same join."""

from dataclasses import dataclass, field
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from typing import NamedTuple


class Receipt(NamedTuple):
    cost: int
    value: Q


@dataclass(frozen=True)
class Action:
    """Keep an affine action in the machine. Only the receipt is printed."""
    receipt: Receipt
    _span: Q = field(repr=False)


EMPTY = Action(Receipt(0, Q(0)), Q(1))


def digit(a):
    if type(a) is not int or a < 1:
        raise ValueError("a division takes a positive integer number of squares")
    return Action(Receipt(a, Q(2, 1 << a)), Q(-1, 1 << a))


def join(left, right):
    """Append right to left's history, with no replay and no test of either sign."""
    s, v = left.receipt
    t, w = right.receipt
    return Action(Receipt(s+t, v + left._span*w), left._span * right._span)


def program(*counts, combine=join):
    result = EMPTY
    for a in counts:
        result = combine(result, digit(a))
    return result


def load_fourier(checkout):
    """Read the finite Fourier operations from a local Toromi checkout."""
    path = Path(checkout) / "experiments" / "fourier.py"
    spec = spec_from_file_location("toromi_fourier", path)
    fourier = module_from_spec(spec)
    spec.loader.exec_module(fourier)
    return fourier


def toromi_join(checkout):
    """Use a local Toromi checkout for every join. No installed dependency."""
    fourier = load_fourier(checkout)
    c, pair = fourier.C, fourier.real_pair

    def combine(left, right):
        s, v = left.receipt
        t, w = right.receipt
        u = {}
        u.update(pair((1, 0, 0), (c(), c(2*w), c())))
        u.update(pair((3, 0, 0), (c(), c(2*right._span), c())))
        u.update(pair((0, 1, 0), (c(), c(), c(0, -left._span/2))))
        u.update(pair((1, 1, 0), (c(), c(), c(v/2))))
        # Full unforced derivative, including all other output keys.
        rates = fourier.rhs(u)
        value = -rates.get((1, 1, 0), fourier.ZERO)[2].re
        span = -rates.get((3, 1, 0), fourier.ZERO)[2].re
        return Action(Receipt(s+t, value), span)

    return combine
