"""Investigator's replays for onboarding/. Only timed reports go to redeal."""

from fractions import Fraction
from math import comb, prod

from cards import changes, fair_windows
from dido import redeal
from prime_history import factors


def coefficient(k, height):
    """BIDDER's even row. Take the signed difference at j=1."""
    if k < 1 or k % 2 == 0 or height < 1:
        raise ValueError("use a positive odd k and a positive height")
    exponents = factors(k).values()
    return sum(
        (-1)**(j - 1) * comb(height - 1, j - 1)
        * Fraction(prod(comb(j + e - 1, e) for e in exponents), j)
        for j in range(1, height + 1)
    )


def swap_positions(depth):
    """One-based positions of the changed bits for a stipulated first halt."""
    if depth < 1:
        raise ValueError("the first instruction runs at depth one")
    width = depth + 3
    start = (depth + 1) * 2**depth + 2
    # The two atoms differ only at the third bit from the right.
    first = start + width - 3
    return first, first + width


def closing_bit(piece, opening, arrivals):
    """Wait for two held arrivals on the lift. None means no pulse yet."""
    peg = opening + piece
    reached = True
    reports = iter(arrivals)
    for _ in range(2):
        held = next(reports, None)
        if held is None:
            return None
        reached &= held >= peg
        peg = held + piece
    return int(reached)


def show_counterfactuals():
    reports = (0, 1, 1, 1, 0, 1)
    deck = "".join(redeal(reports))
    print("Dido deals", deck, "and the next player hears", changes(deck))
    pasts = [word for _, word, _ in fair_windows(2) if changes(word) == (0, 1)]
    print("Two compatible pasts for 01", *pasts)

    print("\nBIDDER, columns aligned by height")
    reference = [coefficient(341, h) for h in range(1, 7)]
    for k in (341, 343, 763):
        row = [coefficient(k, h) for h in range(1, 7)]
        print(k, *row, "   difference", *(a - b for a, b in zip(row, reference)))

    print("\nFirst eight atoms", " | ".join(format(4*j + 2, "b") for j in range(8)))
    early, late = swap_positions(1)
    delta = Fraction(1, 2**early) - Fraction(1, 2**late)
    print("First-step exchange at", early, "and", late, "gives sum", 1 - delta)

    print("\nPayments, closing bit, first machine (no pulse before the second arrival)")
    for first in (13, 14, 15):
        bit = closing_bit(14, 4, (4 + first, 32))
        print(first, 28 - first, bit, ("builder", "verifier")[bit])


if __name__ == "__main__":
    show_counterfactuals()
