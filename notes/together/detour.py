"""What happens when a traveller makes one unreported addition?

Prediction. Five or six steps against 83 should work for one free hand.
I expect two independent choices to cost more than a shared allowance.
Only the builder searches lengths. The travellers keep the same wiring.
"""

from .replay import equal_marks, share


FIXED = ((0, 0),)
FIRST = FIXED + ((1, 0),)
EITHER = FIRST + ((0, 1),)
BOTH = EITHER + ((1, 1),)


def safe(i, j, choices):
    return all(next(equal_marks(i+u, j+v), None) is None for u, v in choices)


def minimum(choices, limit):
    """All least pairs through the given total, modulo available symmetry."""
    symmetric = ((1, 0) in choices) == ((0, 1) in choices)
    for total in range(limit+1):
        last = total//2 if symmetric else total
        best = [(i, total-i) for i in range(last+1)
                if safe(i, total-i, choices)]
        if best:
            return best
    return []


def show_detour():
    for choices in (FIXED, FIRST, EITHER, BOTH):
        print("Optional additions", choices, "least roads", minimum(choices, 1173))
    a, b = (993, 498), (89, 46)
    for i, j in ((5, 11), (6, 11), (34, 41), (35, 41)):
        print("  actual lengths", (i, j), "joined paper", share(a, b, i, j))


if __name__ == "__main__":
    show_detour()
