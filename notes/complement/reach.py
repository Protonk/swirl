"""Free the remaining stock after the third release; enumerate two calls.

Labels identify occurrences for the experimenter. The listener receives only
the pooled parity marks, without labels or a clock.
"""
from itertools import combinations
from typing import NamedTuple

from notes.complement.play import starts, visit, ordinary, meet


class History(NamedTuple):
    calls: tuple
    stock: tuple
    steps: tuple

    @property
    def met(self):
        return any("W" in label and "V" in label for label, _ in self.stock)

    @property
    def marks(self):
        return tuple(word % 2 for word in self.calls)


def initial(start):
    f = visit(start.stopped, 0)
    stock = [("W", f.successor), ("V", (3, 4))]
    if f.leftover is not None:
        stock.append(("S", f.leftover))
    return tuple(stock)


def histories(stock, calls=(), steps=(), until_meeting=False):
    """Stop at two calls, or instead at the first common descendant.
    Dead ends are included under both stopping conditions.
    """
    here = History(calls, stock, steps)
    if (here.met if until_meeting else len(calls) == 2):
        yield here
        return
    advanced = False
    for i, (label, s) in enumerate(stock):
        t = ordinary(s)
        if t is not None:
            advanced = True
            after = stock[:i] + ((label, t),) + stock[i+1:]
            yield from histories(after, calls + (sum(s),),
                                 steps + (("say", label, sum(s)),), until_meeting)
    for i, j in combinations(range(len(stock)), 2):
        a, s = stock[i]
        b, t = stock[j]
        try:
            joined = meet(s, t)
        except ValueError:
            continue
        advanced = True
        label = "".join(sorted(a+b))
        after = tuple(item for k, item in enumerate(stock) if k not in (i,j))
        yield from histories(after + ((label, joined),), calls,
                             steps + (("join", a, b),), until_meeting)
    if not advanced:
        yield here


def demonstrate():
    print("Prediction: fifth receipt alone need not imply W met V; 00010 does.")
    for start in starts():
        print("Initial stock", initial(start))
        for h in histories(initial(start)):
            print(h.calls, h.marks, "met" if h.met else "separate", h.steps)
        print("Prediction: before the first common descendant every call is odd.")
        for h in histories(initial(start), until_meeting=True):
            print(h.calls, "met" if h.met else "dead end", h.stock)


if __name__ == "__main__":
    demonstrate()
