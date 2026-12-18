"""One unforced shear for a prescribed list of actions. See ONE-FLOW.md.

All arithmetic here is rational. No time stepping. The interval argument
bounds the omitted terms of the flow on a whole range of exposures.
"""

from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as Q
from typing import NamedTuple

from swirl.dido import read_grid
from .return_flow import digit, load_fourier, program


class Readout(NamedTuple):
    order: int
    x: int
    y: int
    cost: int


class Shear(NamedTuple):
    middle: dict    # signed x frequencies of U
    vertical: dict  # (x,y) frequencies of V for y positive, add conjugates
    values: tuple
    spans: tuple
    references: tuple


def prepare(*jobs):
    """Simultaneous inputs. Place locations depend only on the number of jobs."""
    if not jobs:
        raise ValueError("give at least one job")
    radix = 2*len(jobs) + 3
    u, v = {}, {(0, 2): Q(1)}
    values, spans, references = [], [], []
    p = d = cost = 0
    references.append(Readout(0, 0, 2, 0))
    for i, job in enumerate(jobs):
        a, b = radix**(2*i), radix**(2*i+1)
        u[a] = u[-a] = job._span
        u[b] = u[-b] = Q(1)
        v[p-d, 1] = job.receipt.value
        cost += job.receipt.cost
        values.append(Readout(i, p, 1, cost))
        d += a
        p += b
        spans.append(Readout(i+1, d, 2, cost))
        references.append(Readout(i+1, p, 2, cost))
    return Shear(u, v, tuple(values), tuple(spans), tuple(references))


def targets(flow):
    return flow.values + flow.spans + flow.references


def coefficients(flow):
    """Shortest Fourier paths only. Divide out (-iy)^r at order r."""
    keys = targets(flow)
    layer, result = flow.vertical, {}
    for r in range(len(flow.values)+1):
        for key in keys:
            value = layer.get((key.x, key.y), Q(0))
            if key.order == r:
                result[key] = value
            if key.order > r and value:
                raise ArithmeticError("a shorter path reached the receiver")
        if r < len(flow.values):
            after = defaultdict(Q)
            for (x, y), v in layer.items():
                for s, u in flow.middle.items():
                    after[x+s, y] += v*u / (r+1)
            layer = after
    return result


def toromi_check(flow, checkout):
    """Compare every receiver through its first possible order with full jets."""
    f = load_fourier(checkout)
    modes = {}
    for s, u in flow.middle.items():
        modes[s, 0, 0] = f.C(), f.C(u), f.C()
    for (x, y), v in flow.vertical.items():
        modes.update(f.real_pair((x, y, 0), (f.C(), f.C(), f.C(v))))
    layers = [modes]
    expected = coefficients(flow)
    for r in range(len(flow.values)+1):
        if r:
            rhs = f.combine(f.laplacian(layers[-1]),
                            *(f.advection(layers[i], layers[r-1-i]) for i in range(r)))
            layers.append(f.scale(Q(1, r), rhs))
        for key, value in expected.items():
            if r > key.order:
                continue
            want = f.C(value if r == key.order else Q(0))
            for _ in range(r):
                want *= f.C(0, -key.y)
            got = layers[r].get((key.x, key.y, 0), f.ZERO)[2]
            if got != want:
                raise ArithmeticError((key, r, got, want))
    return tuple(map(len, layers))


def error_rate(flow):
    """Uniform error <= C*t after removing the leading power, for 4*B*t <= 1."""
    n = len(flow.values)
    b = max(1, sum(map(abs, flow.middle.values())))
    m = max(1, sum(map(abs, flow.vertical.values())))
    h = max(map(abs, flow.middle))
    k = max(abs(x) for x, _ in flow.vertical)
    loss = (k+n*h)**2 + 4 + n*h*h
    return m * b**n * (loss + 4*b)


def horizon(flow):
    return Q(1, 8 * (1 << flow.values[-1].cost)) / error_rate(flow)


# Both channels integrate at multiples 1/2, 1, 3/2 of a common unknown scale.
DATES = (Q(1, 2), Q(1), Q(3, 2))
NARROW = (1, 11, 1)
WIDE = (5, 1, 5)


def moment(weights, r):
    if len(weights) != len(DATES) or min(weights) < 0 or not sum(weights):
        raise ValueError("use three nonnegative weights of positive total")
    return sum(a**r * w for a, w in zip(DATES, weights)) / sum(weights)


def bounds(value, reference, error, ratio):
    """Scaled in-phase reading divided by its reference, both uncertain."""
    if reference <= error:
        raise ArithmeticError("reference could vanish")
    corners = [ratio * (value + i*error) / (reference + j*error)
               for i in (-1, 1) for j in (-1, 1)]
    return min(corners), max(corners)


def expose(flow, weights=NARROW, reference=NARROW):
    """Certify the printed values for every scale putting all dates in the window.

    Only the y=1 shutter changes. Both span and reference are on y=2.
    Return enclosures too, so a caller can inspect a refusal to print.
    """
    readings = coefficients(flow)
    error = horizon(flow)*error_rate(flow)
    for value, span in zip(flow.values, flow.spans):
        for key, shutter in ((value, weights), (span, reference)):
            ref = flow.references[key.order]
            ratio = moment(shutter, key.order) / moment(reference, key.order)
            lo, hi = bounds(readings[key], readings[ref], error, ratio)
            yield key, lo, hi, read_grid(lo, hi, key.cost)


def prints(flow, **kwargs):
    pairs = list(expose(flow, **kwargs))
    return tuple((str(v[3]), str(d[3])) for v, d in zip(pairs[::2], pairs[1::2]))


def show_flow(checkout=None):
    print("\nTwo doors in one shear")
    for job in (digit(2), program(1, 1)):
        flow = prepare(digit(2), job, digit(2))
        print("  Middle job", "(1,1)" if job._span > 0 else "(2)", "window ends at", horizon(flow))
        print("  Together (value, span)", prints(flow))
        skew = (WIDE, NARROW) if job._span > 0 else (NARROW, WIDE)
        print("  Same mean date, unequal weights", prints(flow, weights=skew[0], reference=skew[1]))
        if checkout:
            print("  Toromi modes by Taylor order", toromi_check(flow, checkout))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--toromi", type=str, help="path to Toromi for a full Fourier comparison")
    show_flow(parser.parse_args().toromi)
