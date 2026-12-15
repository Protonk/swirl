"""One launch comparison from Toromi's CollectiveTrial. No flow during play."""

from fractions import Fraction as Q


def signed_interval(sigma):
    """Outward bounds using 4/5 < sqrt(2/3) < 5/6, at the proved horizon."""
    if sigma not in (-1, 1):
        raise ValueError("the third cosine has sign +1 or -1")
    h = Q(1, 2**18)
    small, large = Q(4, 5)*h - 38*h*h, Q(5, 6)*h + 38*h*h
    return (small, large) if sigma < 0 else (-large, -small)


def crossed(sigma):
    lo, hi = signed_interval(sigma)
    if lo <= 0 <= hi:
        raise ValueError("the probe has not resolved this switch")
    return lo > 0


if __name__ == "__main__":
    for sign in (1, -1):
        print(sign, *signed_interval(sign), "crossed" if crossed(sign) else "straight")
