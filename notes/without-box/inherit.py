"""A destructive local contact can reuse the inherited receptacle.

Prediction: draining its old marks does not authenticate a later zero.
Keeping the ordinary successor in the existing holder until local contact
does. No balanced arithmetic table can be made from either released stock.

The reader has an inherited full box, access to its discard lever and the
local holder where a released worker can make an ordinary move. The contact
takes a mark and releases the actual successor. Reports on the ordinary
mailbox can be delayed or copied, but cannot operate this physical contact.
This last condition is an additional permission, tested below.
"""
from itertools import combinations

from notes.complement.play import ordinary, meet, starts
from notes.complement.reach import initial


class OldChannel:
    """Experiment-side pending traffic survives draining the local box."""
    def __init__(self, pending):
        self.pending = iter(pending)

    def deliver(self):
        return next(self.pending)


class Box:
    def __init__(self, old_contents):
        self.contents = old_contents
        self.pending = None

    def discard(self):
        """One mechanical emptying, including unknown old contents."""
        if self.pending is not None:
            raise ValueError("Return the successor before discarding")
        self.contents = ()

    def lodge(self, slip):
        """Take a live physical slip; the caller relinquishes it on success."""
        if self.contents or self.pending is not None:
            raise ValueError("Receptacle occupied")
        successor = ordinary(slip)
        if successor is None:
            raise ValueError("No ordinary call")
        self.pending = successor
        self.contents = (sum(slip) % 2,)

    def contact(self):
        """Consume the one actual receipt, return its held successor."""
        if self.pending is None:
            raise ValueError("No physical receipt")
        bit, = self.contents
        successor = self.pending
        self.contents = ()
        self.pending = None
        return bit, successor


def cuts(stock):
    """All arithmetic prefixes up to dead ends; labels used only in scoring.

    Each join decreases stock size. Between joins each slip walks at most
    three times before a hold: sorted nonzero residues 11 and 22 pass
    through unequal residues 12 or 21, then a zero, then the hold.
    """
    yield stock
    for i, (label, s) in enumerate(stock):
        t = ordinary(s)
        if t is not None:
            yield from cuts(stock[:i] + ((label, t),) + stock[i+1:])
    for i, j in combinations(range(len(stock)), 2):
        a, s = stock[i]
        b, t = stock[j]
        try:
            u = meet(s, t)
        except ValueError:
            continue
        rest = tuple(item for k, item in enumerate(stock) if k not in (i,j))
        yield from cuts(rest + ((a+b, u),))


def pay_and_read(box, slip):
    box.lodge(slip)
    return box.contact()


def early_visitor():
    """Use both spares around the visitor; the working slip is untouched."""
    box = Box((0, 0, 0))
    box.discard()
    s = meet((3, 4), (5, 3))
    words = []
    for _ in range(2):
        words.append(sum(s))
        _, s = pay_and_read(box, s)
    s = meet(s, (3, 5))
    for _ in range(3):
        words.append(sum(s))
        _, s = pay_and_read(box, s)
    assert ordinary(s) is None
    return tuple(words), s


def demonstration():
    box = Box((0, 0, 0))
    old = OldChannel((0,))
    box.discard()
    # A pending old mark survives the drain; it arrives on the mailbox.
    delayed = (old.deliver(),)
    direct, repaired = [initial(s) for s in starts()]
    w, v = direct[0][1], direct[1][1]
    first, w = pay_and_read(box, w)
    second, w = pay_and_read(box, meet(w, v))
    third, w = pay_and_read(box, w)
    print("Local direct contacts:", first, second, third, "successor", w)
    w, v = repaired[0][1], repaired[1][1]
    first, w = pay_and_read(box, meet(w, v))
    second, w = pay_and_read(box, w)
    print("Local repaired contacts:", first, second, "successor", w,
          "next ordinary", ordinary(w))
    print("An emptied mailbox still accepts replay", delayed,
          "before any arithmetic action.")
    print("Early visitor alone", early_visitor())
    for start in starts():
        all_cuts = list(cuts(initial(start)))
        tables = [s for cut in all_cuts for _, s in cut if s[0] == s[1]]
        print("Arithmetic prefixes", len(all_cuts), "equal tables", tables)


if __name__ == "__main__":
    demonstration()
