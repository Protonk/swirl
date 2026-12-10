"""Hidden card histories for finite windows of the stationary line."""

from collections import Counter
from fractions import Fraction
from itertools import product


def paired_windows(length):
    """Yield (offset, predecessor + window, probability) with exact weights."""
    if length < 0:
        raise ValueError("window length must be nonnegative")
    for offset in (0, 1):
        # For offset 1, site 0 is the second card of the leftmost pair.
        pairs_needed = (offset + length + 2) // 2
        weight = Fraction(1, 2 * 2**pairs_needed)
        for pairs in product(("RB", "BR"), repeat=pairs_needed):
            cards = "".join(pairs)[offset:offset + length + 1]
            yield offset, cards, weight


def fair_windows(length):
    if length < 0:
        raise ValueError("window length must be nonnegative")
    weight = Fraction(1, 2**(length + 1))
    for cards in product("RB", repeat=length + 1):
        yield None, "".join(cards), weight


def changes(cards):
    return tuple(int(left != right) for left, right in zip(cards, cards[1:]))


def count_laws(histories):
    reds, flashes = Counter(), Counter()
    for _, cards, weight in histories:
        reds[cards[1:].count("R")] += weight
        flashes[sum(changes(cards))] += weight
    return reds, flashes


def first_total_collision(max_length):
    """Search in length order. Keep the offset for the investigator's reveal."""
    for length in range(1, max_length + 1):
        seen = {}
        for offset, cards, _ in paired_windows(length):
            total = sum(changes(cards))
            loss = (Fraction(cards[1:].count("R")) - Fraction(length, 2))**2
            if total in seen and seen[total][2] != loss:
                return length, total, (seen[total], (offset, cards, loss))
            seen[total] = (offset, cards, loss)
    return None
