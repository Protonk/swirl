"""The Intercalary Letter. From the Swirl root run python3 -m growth.intercalary."""

from fractions import Fraction as Q
from itertools import islice
from math import fsum, radians, sin

from .returns import DIDO, MOVED, visitors


# Gauss, Werke III, p. 325. Magnitudes in hundredths of an arcsecond
# at 10, 20, ..., 170 degrees. The minus sign belongs to this half.
JUNO = (1383830, 2750147, 4080879, 5356806, 6556921, 7657702,
        8632292, 9449585, 10073236, 10460813, 10563368, 10326210,
        9692277, 8610270, 7050079, 5026052, 2621833)


def juno_grid(size):
    """Mean angle in degrees, signed correction in arcseconds, zero once."""
    full = (0, *(-a for a in JUNO), 0, *reversed(JUNO))
    if size not in (6, 12, 18, 36):
        raise ValueError("choose a subgrid of the printed table")
    return {10*i: full[i]/100 for i in range(0, 36, 36//size)}


def odd_fit(grid):
    """Fit the first n/2 - 1 sines using only the supplied uniform grid."""
    n = len(grid)
    return tuple(2/n * fsum(y * sin(radians(k*x)) for x, y in grid.items())
                 for k in range(1, n//2))


def corrected(coefs, x):
    """Corrected angle in arcseconds at mean angle x in degrees."""
    return 3600*x + fsum(c * sin(radians(k*x)) for k, c in enumerate(coefs, 1))


def cuts(horizon):
    """Reunions strictly inside the door interval, through call horizon + 1.

    Return the visit and reduced denominator exponent, in time order.
    No rounding in the admission test. The endpoints cannot be ties.
    """
    if horizon < 0:
        raise ValueError("negative visit count")
    p = 1
    for n in range(1, horizon + 2):
        p *= 3
        k = p.bit_length() - 1
        if (DIDO.numerator << k) < DIDO.denominator*p and (
                MOVED.denominator*p < (MOVED.numerator << k)):
            yield n, k


def almanac(horizon):
    """Public boundaries and one printed row per interval, in address order."""
    interior = sorted(Q(3**n, 1 << k) for n, k in cuts(horizon))
    edges = [DIDO, *interior, MOVED]
    rows = [bytes(islice(visitors((lo + hi)/2), horizon + 1))
            for lo, hi in zip(edges, edges[1:])]
    return interior, rows


def prices(horizons):
    """One pass. Report only the sizes, without printing the public almanac."""
    reached = list(cuts(max(horizons)))
    for h in horizons:
        depths = [k for n, k in reached if n <= h + 1]
        count = len(depths)
        yield h, count + 1, count.bit_length(), max(depths, default=0)


def main():
    print("Juno at 110 degrees. Degrees, minutes, seconds")
    for n in (12, 18, 36):
        grid = juno_grid(n)
        if n < 36:
            assert 110 not in grid and 250 not in grid
            value = corrected(odd_fit(grid), 110)
        else:
            value = 110*3600 + grid[110]
        d, rest = divmod(value, 3600)
        m, s = divmod(rest, 60)
        print(f"{n:2}   {d:.0f} {m:.0f} {s:.3f}")

    print("Calls 595 to 600")
    for z in (DIDO, MOVED):
        print(z, ''.join('E' if e else 'C' for e in islice(visitors(z), 594, 600)))
    print("Through visit | rows | ticket bits | binary places of label")
    for row in prices([596, 597, 1000, 10000, 100000]):
        print(*row)


if __name__ == "__main__":
    main()
