"""What can a succession of meetings do? Run python3 -m swirl.meetings."""

import argparse
from functools import lru_cache
from typing import NamedTuple, Tuple

from .after_you import join, move, replies, write
from .dido import read_meeting, read_456
from .tables import arrive, sit

RIGHT = (3, 5)
LEFT = (5, 3)
START = {"R": RIGHT, "L": LEFT}


def endings(right, left):
    """All possible (address, free result) pairs at the first unequal meeting.

    The referee stops instead at exhaustion if necessary, with the waiting table
    and no result. At each state try every distinct slip that can move. No
    weights on the orders and no drawing conclusions from a player's silence.
    """
    if any(type(n) is not int or n < 0 for n in (right, left)):
        raise ValueError("give two nonnegative counts")

    @lru_cache(None)
    def visit(free, address, waiting):
        if not free:
            return {(address, None)}
        ends = set()
        for i, slip in enumerate(free):
            if i and free[i-1] == slip:
                continue
            tables = {address: waiting}
            result = sit(slip, tables)
            if not tables:
                ends.add((address, result))
                continue
            rest = list(free)
            rest.pop(i)
            if result:
                rest.append(result)
            (e, first), = tables.items()
            ends.update(visit(tuple(sorted(rest)), e, first))
        return ends

    ends = visit((RIGHT,)*right + (LEFT,)*left, 8, None)
    visit.cache_clear()
    return ends


def _fibonacci(last):
    f = [0, 1]
    for _ in range(2, last+1):
        f.append(f[-1] + f[-2])
    return f


def crossing(i, j):
    """The single word shared by exits after i and j opposite pairs."""
    if any(type(n) is not int or n < 0 for n in (i, j)) or i == j:
        raise ValueError("choose two different nonnegative depths")
    n, m = 6 + 2*i, 6 + 2*j
    f = _fibonacci(n + m - 2)
    return 2*f[-1] + f[n]*f[m]


class Receiver(NamedTuple):
    """One helper per inlet and one at the ear. Each says its address first."""
    inlets: Tuple[Tuple[int, int], ...]
    ear: Tuple[int, int]

    def lay(self):
        tables = {}
        for slip in (*self.inlets, self.ear):
            e = sum(slip)
            if e in tables:
                raise ValueError("the helpers need distinct tables")
            tables[e] = None
            sit(slip, tables)
        return tables


def at_456():
    """A spare copy of the first exit, prepared five moves into its journey."""
    same = join(join(move(RIGHT), move(RIGHT)), join(RIGHT, LEFT))
    return Receiver((), write(".....", same))


def receiver(limit):
    """Wire all exits with at most limit opposite pairs to a single ear.

    K is odd. Each x sits in the same gap between ordinary Fibonacci words.
    See notes/MEETINGS-READER.md for the material and separation calculations.
    """
    if type(limit) is not int or limit < 0:
        raise ValueError("give a nonnegative bound on the number of opposite pairs")
    k = 2*limit + 9
    f = _fibonacci(k)
    c = 16*f[k] + f[k-2]
    inlets = []
    for n in range(6, k-2, 2):
        x = 2*f[k] + f[n]*f[k-n+2]
        y = 2*f[k-1] + f[n]*f[k-n+1]
        h = c - 4*x - y
        inlets.append((x-h, h))
    # Pad a right opening (even) or a moved left opening (odd) with ones.
    base = move(LEFT) if c % 2 else RIGHT
    pad = (c - sum(base)) // 2
    return Receiver(tuple(inlets), join(base, (pad, pad)))


def play(order, device, *, trace=False):
    """One legal order with helpers first. Return only the ear's first reply.

    Send the chosen travellers one at a time to the current table. Once a pair
    leaves together, follow that slip. Unused travellers can only say Fibonacci
    numbers, so their moves commute with the receiver. They need never stop.
    """
    if not order or set(order) - set(START):
        raise ValueError("give the arrivals as a word of R and L")
    tables = device.lay()
    tables[8] = None
    ear = sum(device.ear)
    for hand in order:
        slip = START[hand]
        while slip:
            e = sum(slip)
            first = tables.get(e)
            before = move(slip) if trace and first else None
            slip = sit(slip, tables)
            if first and trace:
                result = slip or f"a table at {2*e + min(first)}"
                print(f"  At {e}, {first} meets {before} and leaves {result}.")
            if first and e == ear:
                return next(replies(slip)) if slip else None
            if slip and e > ear:
                raise ValueError("the reply passed the ear, check the bound")
    return None


def show_meetings():
    print("\nA table at eight")
    for order in ("RRRL", "RLRR"):
        reply = play(order, at_456())
        print(f"  {order}   at 456 I hear {reply}   opposite pairs {read_456(reply)}")
    device = receiver(2)
    print("  One ear at", sum(device.ear))
    for order in ("RRRRLL", "LLRRRR", "RLRRRL", "RLRLRR"):
        reply = play(order, device)
        depth, side = read_meeting(device, reply)
        print(f"  {order}   {reply}   {depth} opposite, then {side}")
    print("  Split the tie at 8")
    tables = {8: None}
    arrive(RIGHT, tables, split=True)
    print("  Free slips", arrive(LEFT, tables, split=True), "table", tuple(tables))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", nargs="?", help="order of arrival, e.g. RLRLRR")
    parser.add_argument("--orders", action="store_true", help="explore every move order through 12")
    args = parser.parse_args()
    if args.orders:
        for count in range(6):
            ends = endings(count+2, count)
            print(2*count+2, "travellers", sorted({sum(slip) for _, slip in ends}))
    elif args.order is not None:
        order = args.order.upper()
        if not order or set(order) - set(START):
            parser.error("use R and L")
        small = len(order) == 4 and order.count("R") == 3
        try:
            device = at_456() if small else receiver(max(0, len(order)//2 - 1))
            reply = play(order, device, trace=True)
        except ValueError as error:
            parser.error(str(error))
        if reply is None:
            print("The referee sees no free traveller. The reader receives nothing.")
        elif small:
            verdict = "opposite" if read_456(reply) else "alike"
            print(f"I hear {reply}. The first pair were {verdict}.")
        else:
            depth, side = read_meeting(device, reply)
            pairs = "one opposite pair" if depth == 1 else f"{depth} opposite pairs"
            print(f"I hear {reply}. I count {pairs}, then {side}.")
    else:
        show_meetings()


if __name__ == "__main__":
    main()
