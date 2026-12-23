"""Replay the complement and recovery orders with actual stock occurrences."""
from importlib import import_module
from itertools import product
from typing import NamedTuple, Optional

from notes.appointment.three import held

spare = import_module("notes.return-post.spare")
OFFERS = spare.OFFERS
ordinary = spare.ordinary
meet = spare.meet


class Visit(NamedTuple):
    words: tuple
    successor: tuple
    spent: tuple
    leftover: Optional[tuple]


def starts():
    return (spare.trial(spare.RIGHT, spare.LEFT),
            spare.trial(spare.LEFT, spare.LEFT))


def visit(s, first, until_hold=False):
    stock = list(OFFERS)
    paid = stock.pop(first)
    spent = [paid]
    s = meet(s, paid)
    if held(s):
        paid = stock.pop()
        spent.append(paid)
        s = meet(s, paid)
    words = []
    while True:
        successor = ordinary(s)
        if successor is None:
            assert held(s)
            break
        words.append(sum(s))
        s = successor
        if not until_hold:
            break
    assert words
    return Visit(tuple(words), s, tuple(spent), stock[0] if stock else None)


def opportunities(s, first):
    """Check both contacts without spending either in this counterfactual."""
    visitor = ((3, 4), (4, 3))[first]
    try:
        paid = meet(s, visitor)
    except ValueError:
        paid = None
    return ordinary(s) is not None, paid is not None


def fourth(s, first):
    """Visitor stays fixed by first order and sees only released successor."""
    visitor = ((3, 4), (4, 3))[first]
    successor = ordinary(s)
    if successor is not None:
        return "ordinary", sum(s), successor
    paid = meet(s, visitor)
    successor = ordinary(paid)
    assert successor is not None
    return "visitor", sum(paid), successor


def repeated(s, first, n):
    visits = []
    for _ in range(n):
        result = visit(s, first, until_hold=True)
        visits.append(result)
        s = result.successor
    return visits


def delayed(s, first):
    """Try the same fixed visitor just after the next ordinary word."""
    t = ordinary(s)
    if t is None:
        return None
    assert held(t)
    u = meet(t, ((3, 4), (4, 3))[first])
    v = ordinary(u)
    return sum(u), v


def standing(s, visitor):
    """Walk while possible; use the one visitor at the first hold."""
    words = []
    while True:
        successor = ordinary(s)
        if successor is not None:
            words.append(sum(s))
            s = successor
        elif visitor is not None:
            s = meet(s, visitor)
            visitor = None
        else:
            assert held(s)
            return tuple(words), s


def demonstrate():
    print("Prediction before test: delaying the same visitor until the direct")
    print("fourth word will buy an even fifth word. The repaired branch needs")
    print("the visitor immediately to obtain its odd fourth word.")
    print("Second prediction: one standing visitor instruction buys an even fifth")
    print("on both branches; the next hold may expose a different word count.")
    for i, first in product(range(2), repeat=2):
        t = starts()[i]
        assert t.marks == (0, 0)
        f = visit(t.stopped, first)
        g = fourth(f.successor, first)
        print("Start", t.stopped, "words", t.calls, "first", OFFERS[first])
        print("  third", f, "ordinary / visitor possible", opportunities(f.successor, first))
        print("  release", g, "four fresh anonymous marks",
              t.marks + tuple(w % 2 for w in (*f.words, g[1])))
        print("  delayed visitor", delayed(f.successor, first))
        for outsider in (((3, 4), (4, 3))[first],
                         ((4, 3), (3, 4))[first],
                         OFFERS[first], OFFERS[1-first]):
            words, final = standing(f.successor, outsider)
            marks = t.marks + tuple(w % 2 for w in (*f.words, *words))
            print("  standing visitor", outsider, "words", words,
                  "marks", marks, "next hold", final)
        visits = repeated(t.stopped, first, 4)
        print("  fresh packets:")
        for v in visits:
            print("   ", v)
        print("  calls per visit", [len(v.words) for v in visits],
              "spent per visit", [len(v.spent) for v in visits])
    print("Residues: start (0,1) in sorted order; direct spare gives (2,1),")
    print("then (1,0), (0,1): two calls. Wrong spare leaves hold,")
    print("second gives (2,0), then (0,2): one call. Same first next")
    print("is now direct: (2,2), (2,1), (1,0), (0,1): three calls.")


if __name__ == "__main__":
    demonstrate()
