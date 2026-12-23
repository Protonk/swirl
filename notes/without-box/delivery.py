"""Delivery: can a word certify the construction of its receptacle?

Prediction: all first contacts eventually allow 36, but 59 may prevent use
of a prejoined table. Separately available arms can bypass the table.
"""
from typing import NamedTuple

from notes.complement.play import meet, ordinary
from .stock import actions

ORIGINALS = (("X", (6, 7)), ("Y", (4, 3)), ("Z", (6, 10)))
ARMS = (("A", (21, 35)), ("B", (35, 21)))


class Run(NamedTuple):
    stock: tuple
    steps: tuple

    @property
    def words(self):
        return tuple(step[2] for step in self.steps if step[0] == "say")


def runs(stock, target=None, steps=()):
    """Maximal runs, cut immediately after target word when supplied."""
    if target is not None and steps and steps[-1][0] == "say" and steps[-1][2] == target:
        yield Run(stock, steps)
        return
    choices = list(actions(stock))
    if not choices:
        yield Run(stock, steps)
    for after, step in choices:
        yield from runs(after, target, steps+(step,))


def serve(guest, arms):
    """The traveller controls both arms until their join is made."""
    table = meet(*arms)
    if table[0] != table[1]:
        raise ValueError("No table")
    paid = meet(table, guest)
    next_slip = ordinary(paid)
    if next_slip is None:
        raise ValueError("No first call")
    out = ordinary(next_slip)
    if out is None:
        raise ValueError("No second call")
    return (sum(paid), sum(next_slip)), out


def relay(guest, orders):
    for arms in orders:
        calls, guest = serve(guest, arms)
        yield calls, guest


def demonstrate():
    print("Prediction: the result of spending a table can take another.")
    orders = [((21, 35), (35, 21)), ((3, 313), (313, 3))]
    print("Two separate supplies", list(relay((36, 56), orders)))
    for r in runs(ORIGINALS):
        print("Original", r)
    table = ("AB", meet(ARMS[0][1], ARMS[1][1]))
    for r in runs(ORIGINALS + (table,), 204):
        print("Prejoined", r)
    open_runs = list(runs(ORIGINALS+ARMS, 204))
    hits = [r for r in open_runs if 204 in r.words]
    bypass = [r for r in hits if not any(s[-1] == (56,56) for s in r.steps)]
    print("Open maximal or first-204 prefixes", len(open_runs), "hits", len(hits),
          "without 56 table", len(bypass))
    for label in sorted({r.steps[-1][1] for r in bypass}):
        candidates = [r for r in bypass if r.steps[-1][1] == label]
        witness = min(candidates, key=lambda r: len(r.steps))
        print("Bypass", len(candidates), witness)
        print("Next", list(runs(witness.stock)))


if __name__ == "__main__":
    demonstrate()
