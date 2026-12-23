"""The examiner's replay for the two questions. No route name reaches the hand."""
from itertools import product
from pathlib import Path
import sys
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from notes.appointment import three
from swirl import dido, slips

A, E = (21, 34), (30, 55)
OFFERS = (A, E, slips.join(A, E))
P, Q = A[::-1], E[::-1]
CHOICES = ('P', 'Q', 'PQ')


def high(s):
    return max(s) % 2 == 1


def low(s):
    return min(s) % 2 == 1


def unlike(s):
    return high(s) != low(s)


# Indexed by the two possible replies (no, yes). No choice sees a slip.
READERS = ((high, ('PQ', 'P')), (low, ('P', 'Q')), (unlike, ('P', 'PQ')))


class Payment(NamedTuple):
    ready: tuple
    reserve: tuple
    returned: tuple

    @property
    def word(self):
        return max(self.returned)


def pay(stock, offstage=()):
    """Follow the actual unguarded actions until the ordinary move.

    In these installations there is only one active place. A guest can
    arrive at a table. The first solo move returns the active slip. The
    examiner records unspent stock separately, including anything put aside.
    """
    while True:
        uses = list(three.actions(stock, guard=False))
        if not uses:
            return None  # Examiner's failed trial. No receipt is issued.
        (after, _), = uses
        if len(after) == len(stock):
            return Payment(stock[0], stock[1:] + offstage, after[0])
        stock = after


def attach(offer, choice):
    """One attachment. Make PQ from the two actual reserves if ordered."""
    if choice == 'P':
        companion, rest = P, (Q,)
    elif choice == 'Q':
        companion, rest = Q, (P,)
    elif choice == 'PQ':
        companion, rest = slips.join(P, Q), ()
    else:
        raise ValueError(choice)
    assert three.held(offer) and three.held(companion)
    return pay((slips.join(offer, companion),), rest)


def later(offer):
    """P is attached blindly. Now Q can participate under the old rules."""
    return pay((slips.join(offer, P), Q))


def read_twice(offer):
    """One covered arrival and its own direct return. Keep the first face."""
    probe, order = READERS[0]
    first = probe(offer)
    paid = attach(offer, order[first])
    second = probe(paid.returned)
    return first, second, dido.already_joined(first, second)


# Only the examiner may compare alternative installations and preparations.
def designs():
    for bits in product((False, True), repeat=3):
        for order in product(CHOICES, repeat=2):
            payments = tuple(attach(s, order[b]) for s, b in zip(OFFERS, bits))
            if all(payments):
                yield bits, order, payments


def histories():
    for choices in product(CHOICES, repeat=3):
        payments = tuple(map(attach, OFFERS, choices))
        if all(payments):
            yield choices, payments


if __name__ == '__main__':
    for offer in OFFERS:
        before = attach(offer, READERS[0][1][high(offer)])
        assert before == later(offer)
        print(offer, 'on either road', before, 'word', before.word,
              'answers and verdict', read_twice(offer))
    all_rules = list(histories())
    binary = list(designs())
    print('Successful choices out of 27', len(all_rules))
    print('Successful one-bit installations out of 72', len(binary))
    print('Effective choices made by those installations',
          len({tuple(order[b] for b in bits) for bits, order, _ in binary}))
    print('One-bit installations where the returned parity suffices with the saved bit',
          sum(len(set(zip(bits, (high(p.returned) for p in payments)))) == 3
              for bits, _, payments in binary))
    print('Choices with the exact delayed payment on all three offers',
          [choices for choices, pays in all_rules if pays == tuple(map(later, OFFERS))])
