"""Three successive deliveries when the post discards exactly the zeros.

See reports/fable-01/post.md for the nine-slip bound and the error at log2(5/2).
All integrations and probability checks below use rational arithmetic.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import floor, prod

from .clocks import rounded_span_law
from .dido import bet_on_pennies
from .echo_joins import switch_chance


def log_bounds(z):
    """Enclose log((1+z)/(1-z)) by its first 24 terms and a geometric tail."""
    lower = 2 * sum(z**j / j for j in range(1, 49, 2))
    return lower, lower + 2*z**49 / (49*(1-z*z))


def stride_bounds():
    a, b = log_bounds(Q(1, 9))   # log(5/4)
    c, d = log_bounds(Q(1, 3))   # log(2)
    return 1 + a/d, 1 + b/c


STRIDE = Q("1.32192809488736234787")
EPSILON = Q(1, 10**20)
MASS_ERROR = 324 * EPSILON  # after conditioning on a delivery
SCORE_ERROR = 27 * MASS_ERROR


def integration_rule():
    """Integrate the 20 Lagrange basis polynomials on the open grid i/21."""
    for i in range(1, 21):
        poly = [1]
        scale = 1
        for j in range(1, 21):
            if i == j:
                continue
            # Multiply by (21*x - j)/(i - j), low degrees first.
            poly = [21*a - j*b for a, b in zip([0]+poly, poly+[0])]
            scale *= i-j
        weight = sum(Q(c, k+1) for k, c in enumerate(poly)) / scale
        yield Q(i, 21), weight


def cut_law(u, p, face):
    """Incoming and outgoing bits, with the match and reread draws summed out."""
    for x, mass in enumerate((1-u, u)):
        q = switch_chance(p, x, face)
        for y, fresh in enumerate((1-u, u)):
            chance = mass * ((1-q)*(x == y) + q*fresh)
            if chance:
                yield x, y, chance


def triple_mass(origin, stride, p, pennies):
    """Unnormalised law at this phase. Discard paths with a zero first slip."""
    origin = Q(origin)
    # B_0 is independent of the pocket after cut zero (Notebook F).
    active = {(bit, pocket, ()): mass / 2**pennies
              for bit, mass in enumerate((1-origin, origin))
              for pocket in product((0, 1), repeat=pennies)}
    done = Counter()
    for j in range(1, 10):
        position = origin + j*stride
        base = floor(position)
        options = {face: tuple(cut_law(position-base, p, face))
                   for face in ((0, 1) if pennies else (None,))}
        following = Counter()
        for (previous, pocket, word), mass in active.items():
            face = pocket[0] if pocket else None
            for x, y, chance in options[face]:
                c = base + x - previous
                if j == 1 and c == 0:
                    continue
                record = word + (c,) if c else word
                if len(record) == 3:
                    done[record] += mass*chance
                    continue
                # On a change the new bit was written on the matching penny.
                new_face = y if x != y else face
                after = pocket[1:] + (new_face,) if pocket else ()
                following[base+y, after, record] += mass*chance
        active = following
        if not active:
            break
    assert not active
    return done


def arrivals(stride, p, pennies=0):
    """Uniform launch, conditional on the first slip being delivered."""
    stride, p = Q(stride), Q(p)
    if not Q(5, 4) < stride < Q(4, 3):
        raise ValueError("expected stride between 5/4 and 4/3")
    if pennies < 0 or not 0 <= p <= (Q(1, 2) if pennies else 1):
        raise ValueError("invalid pocket or reread rate")
    edges = sorted({Q(0), Q(1)} | {(-j*stride) % 1 for j in range(1, 10)})
    grid = list(integration_rule())
    law = Counter()
    for left, right in zip(edges, edges[1:]):
        for node, weight in grid:
            phase = left + (right-left)*node
            area = (right-left)*weight
            for word, mass in triple_mass(phase, stride, p, pennies).items():
                law[word] += area*mass
    kept = 1 - rounded_span_law(stride)[0]
    assert sum(law.values()) == kept
    assert all(mass > 0 for mass in law.values())
    return Counter({word: mass/kept for word, mass in law.items()})


def score(law):
    left = sum(a*w for (a, b, c), w in law.items())
    right = sum(c*w for (a, b, c), w in law.items())
    return left*right - sum(a*c*w for (a, b, c), w in law.items())


def pair_11(law):
    return sum(w for (a, b, c), w in law.items() if a == b == 1)


def lost_word(stride):
    """Probability of raw 10001 on the independent half-reread clock."""
    r = stride - 1
    width = 1 - 3*r
    total = 0
    for node, weight in integration_rule():
        u = width*node
        phases = [u + j*r for j in range(4)]
        total += weight * (u+1-r) * (2-u-4*r) * prod(v*(1-v)/2 for v in phases)
    return width * total


def check_bet(free, pocket):
    """Check the sign of every cell at the true stride. Return the TV distance."""
    distance = 0
    for a, b, c in product((1, 2, 3), repeat=3):
        gap = pocket[a, b, c] - free[a, b, c]
        assert abs(gap) - 2*MASS_ERROR > Q(6, 10**10)
        assert bet_on_pennies(a, c) == (gap > 0)
        distance += abs(gap)/2
    return distance


def decimal(value, error, places=14):
    """Print digits only when the full rational enclosure rounds the same way."""
    scale = 10**places
    lo, hi = (round(scale*x) for x in (value-error, value+error))
    assert 0 <= lo == hi
    return f"{lo//scale}.{lo%scale:0{places}d}"


def given_threes(free, pocket, middle=None):
    """Chance of the independent clock given 3_3 or a specified reveal."""
    choices = (1, 2, 3) if middle is None else (middle,)
    a, b = (sum(law[3, j, 3] for j in choices) for law in (free, pocket))
    # The conditional probability increases with a and decreases with b.
    return decimal(a/(a+b), MASS_ERROR/(a+b), 7)


def main():
    low, high = stride_bounds()
    assert STRIDE < low < high < STRIDE + EPSILON
    shared = arrivals(STRIDE, 0)
    free = arrivals(STRIDE, Q(1, 2))
    pocket = arrivals(STRIDE, Q(1, 2), 3)
    print("Clock            score             P(11)             P(333)")
    for name, law in (("shared", shared), ("independent", free), ("three pennies", pocket)):
        print(f"{name:15}", decimal(score(law), SCORE_ERROR),
              decimal(pair_11(law), MASS_ERROR),
              decimal(law[3, 3, 3], MASS_ERROR, 15), sep="  ")
    gap = pair_11(free) - pair_11(pocket)
    assert gap * (1-rounded_span_law(STRIDE)[0]) == lost_word(STRIDE)
    distance = check_bet(free, pocket)
    print("P(11) difference     ", decimal(gap, 2*MASS_ERROR, 15))
    print("Score difference     ", decimal(score(pocket)-score(free), 2*SCORE_ERROR))
    print("Triple TV distance   ", decimal(distance, 2*MASS_ERROR))
    print("Even-odds win chance ", decimal((1+distance)/2, MASS_ERROR))
    print("P(independent | 3_3)", given_threes(free, pocket))
    for middle in (1, 2, 3):
        print(f"P(independent | 3{middle}3)", given_threes(free, pocket, middle))


if __name__ == "__main__":
    main()
