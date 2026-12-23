"""Annotate the existing moves and meetings for replay.

Stock positions identify occurrences. Each original has a single letter
in these enumerations. Only the investigator sees the combined letters.
"""
from itertools import combinations

from notes.complement.play import meet, ordinary


def actions(stock):
    for i, (a, s) in enumerate(stock):
        t = ordinary(s)
        if t is not None:
            yield stock[:i] + ((a, t),) + stock[i+1:], ("say", a, sum(s), t)
    for i, j in combinations(range(len(stock)), 2):
        a, s = stock[i]
        b, t = stock[j]
        try:
            u = meet(s, t)
        except ValueError:
            continue
        rest = tuple(item for k, item in enumerate(stock) if k not in (i, j))
        label = "".join(sorted(a + b))
        yield rest + ((label, u),), ("join", a, b, u)
