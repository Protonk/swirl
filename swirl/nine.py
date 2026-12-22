"""Three single-use slips, consumed by joins; investigator-side replay."""
from itertools import combinations
from typing import NamedTuple, Optional

from .slips import join, move

STOCK = ((5, 2), (4, 3), (4, 3))
FIRST_PAIRS = tuple(combinations(range(3), 2))


class Deal(NamedTuple):
    first: tuple
    stepped: bool
    intermediate: tuple
    after_first: tuple
    interim_word: Optional[int]
    final: tuple
    word: int
    successor: tuple


def construct(first, stepped, stock=STOCK):
    """Each join consumes its two inputs; a move replaces its input."""
    if first not in FIRST_PAIRS or type(stepped) is not bool:
        raise ValueError("choose two different slips and whether to move once")
    if len(stock) != 3 or any(len(s) != 2 or any(type(n) is not int or n <= 0 for n in s)
                              for s in stock):
        raise ValueError("prepare three positive slips")
    a, b = first
    remaining, = set(range(3)) - {a, b}
    intermediate = join(stock[a], stock[b])
    after_first = move(intermediate) if stepped else intermediate
    if after_first is None:
        raise ValueError("the intermediate slip is quiet")
    return intermediate, after_first, join(after_first, stock[remaining])


def deal(first, stepped, stock=STOCK):
    """Only final is handed over. The recipient pays one fresh move."""
    intermediate, after_first, final = construct(first, stepped, stock)
    successor = move(final)
    if successor is None:
        raise ValueError("the handed-over slip is quiet")
    return Deal(first, stepped, intermediate, after_first,
                sum(intermediate) if stepped else None, final, sum(final), successor)


def paid_trios(first_product, first_witness):
    """Two separately prepared trios, with independent routing choices.

    The product is handed over untouched. Only the witness is moved by
    its recipient. A controller may impose the same first choice on both
    trios, but this is an additional grant.
    """
    _, _, product = construct(first_product, False)
    witness = deal(first_witness, True)
    return product, witness.word, witness.successor


def main():
    for first in FIRST_PAIRS:
        for stepped in (False, True):
            d = deal(first, stepped)
            print(f"{first} {'move' if stepped else 'no move'}: "
                  f"first {d.intermediate}, interim word {d.interim_word}, "
                  f"after {d.after_first}, hand {d.final}, "
                  f"fresh call {d.word}, then {d.successor}")
    print("Two trios, one shared first-pair instruction")
    for first in FIRST_PAIRS:
        print(first, paid_trios(first, first))
    print("Two independent choices, same witness, different product histories")
    for first in ((0, 1), (1, 2)):
        print(first, paid_trios(first, (0, 1)))


if __name__ == "__main__":
    main()
