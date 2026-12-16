"""One clock at two doors. Run with python3 -m growth.returns."""

import argparse
from fractions import Fraction as Q
from itertools import islice

from swirl.dido import DoorKeeper
from .return_flow import EMPTY, Action, digit, join, program, toromi_join

ALICE, DIDO, MOVED = Q(5, 4), Q(7, 4), Q(1751, 1000)


def visitors(door):
    """Merge two lists of local visits by integer comparison. True means Eve."""
    power, n, eve_count = 1, 0, 0
    while True:
        power *= 3
        n += 1
        left = door.numerator << (n + eve_count)
        right = power * door.denominator
        if left == right:
            raise ValueError("a meeting at a door needs a tie rule")
        eve = left < right
        eve_count += eve
        yield eve


def appointments(door=DIDO):
    """Each keeper gets one visit between consecutive reunions."""
    if not (ALICE < door < 2 and (door/ALICE)**2 < 2 and door**2 > 2):
        raise ValueError("the three log lengths must form a strict triangle")
    return zip(visitors(ALICE), visitors(door))


def last_digit(receipt):
    """Least significant base-sixteen digit at the paid precision."""
    scaled = receipt.value * (1 << receipt.cost)
    if scaled.denominator != 1 or receipt.cost % 4:
        raise ValueError("expected a whole number of four-square exchanges")
    return scaled.numerator % 16


class Ledger:
    """The exact register at reunion. Start with Alice on the left."""

    def __init__(self, combine=join):
        self.combine = combine
        self.register = EMPTY
        self.dido_first = False

    def meet(self, alice, dido):
        # Only the two visitors and the old order enter. Each job stops at 1/2.
        def job(eve):
            return digit(2) if eve else self.combine(digit(1), digit(1))

        a, d = job(alice), job(dido)
        block = self.combine(d, a) if self.dido_first else self.combine(a, d)
        self.register = self.combine(self.register, block)
        code = last_digit(self.register.receipt)
        if code not in (6, 10):
            raise ArithmeticError("unexpected final digit")
        self.dido_first = code == 10
        return self.register.receipt

    def rebuild(self):
        """Control. Keep the printed slip and install its increasing partner."""
        slip = self.register.receipt
        self.register = Action(slip, Q(1, 1 << slip.cost))

    def try_tail(self, *counts):
        """A separate trial on the same returned action. Leave play alone."""
        return self.combine(self.register, program(*counts, combine=self.combine)).receipt


def pennies(pairs):
    """Run the post without the ledger. Deliver the same old bit at both doors."""
    a, d = DoorKeeper(False), DoorKeeper(True)
    dido_first = False
    for alice, dido in pairs:
        left, a_report = a.visit(alice, dido_first)
        right, d_report = d.visit(dido, dido_first)
        dido_first = left == right
        yield dido_first, a_report, d_report


def trace(door=DIDO, combine=join, rebuild_at=None):
    """Compare two separate machines. The pennies receive no numbers."""
    ledger = Ledger(combine)
    post = pennies(appointments(door))
    for n, pair in enumerate(appointments(door), 1):
        receipt = ledger.meet(*pair)
        if n == rebuild_at:
            ledger.rebuild()
        reply, _, _ = next(post)
        yield receipt, ledger.dido_first, reply


def change(old, new):
    """Use the previous receipt's last place as the unit."""
    return (new.value - old.value) * (1 << old.cost)


def show_returns(combine=join):
    print("\nTwo doors, one clock")
    heads = (digit(2), program(1, 1, combine=combine))
    pair = [combine(heads[0], h) for h in heads]
    print("  At the first join:", *(p.receipt.value for p in pair))
    print("  Append the same 2:", *(combine(p, heads[0]).receipt.value for p in pair))
    worlds = [trace(y, combine) for y in (DIDO, MOVED)]
    first_value = first_order = None
    previous = EMPTY.receipt
    for n, (x, y) in enumerate(islice(zip(*worlds), 600), 1):
        if x[1] != x[2] or y[1] != y[2]:
            raise ArithmeticError("penny post disagrees with ledger")
        if x[0] != y[0] and first_value is None:
            first_value = n
            print(f"  First unequal receipts at {n}. From the common stop,",
                  change(previous, x[0]), "and", change(previous, y[0]), f"in units of 2^-{previous.cost}.")
        if x[1] != y[1] and first_order is None:
            first_order = n+1
        previous = x[0]
    print(f"  First unequal orders at {first_order}. Both penny posts agree with all 600 orders they issued.")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--toromi", help="use experiments/fourier.py from this Toromi checkout")
    cli.add_argument("--door", type=Q, help="Dido's label, e.g. 1751/1000")
    cli.add_argument("--meetings", type=int, help="trace one world for this many meetings")
    cli.add_argument("--last", type=int, help="number of final rows to print")
    cli.add_argument("--rebuild-at", type=int, help="replace the register once, keeping the receipt")
    args = cli.parse_args()
    try:
        combine = toromi_join(args.toromi) if args.toromi else join
    except OSError as error:
        cli.error(str(error))
    if all(a is None for a in (args.meetings, args.door, args.last, args.rebuild_at)):
        show_returns(combine)
        return
    door = args.door if args.door is not None else DIDO
    count = args.meetings if args.meetings is not None else 12
    last = args.last if args.last is not None else 12
    if count < 1 or last < 1 or (args.rebuild_at is not None and not 1 <= args.rebuild_at <= count):
        cli.error("use positive counts and a rebuild within the run")
    print("Changes in units of the previous last place. Orders apply to the next meeting.")
    print("meeting   change   hex   ledger   pennies")
    old = EMPTY.receipt
    names = ("Alice", "Dido")
    try:
        rows = trace(door, combine, args.rebuild_at)
        for n, (slip, order, reply) in enumerate(islice(rows, count), 1):
            if n > count - last:
                print(f"{n:7} {str(change(old, slip)):>8} {last_digit(slip):5X}"
                      f" {names[order]:>8} {names[reply]:>9}")
            old = slip
    except ValueError as error:
        cli.error(str(error))


if __name__ == "__main__":
    main()
