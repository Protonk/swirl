"""The arithmetic of Freehand between touches. Tables are oldest first."""

from typing import NamedTuple

from . import glider


class Paper(NamedTuple):
    """A raw position. To reproduce a legal guest, call a slip at an empty table."""

    tables: tuple  # Each entry is (address, guest). None means an empty seat.
    queue: tuple


def call(paper):
    """Return the word and next paper, or None if there is no caller."""
    tables, queue = paper
    if not queue:
        return None
    slip = queue[0]
    address = sum(slip)
    index = next((i for i, (n, _) in enumerate(tables) if n == address), None)
    seat = (None, None) if index is None else tables[index]
    word, after = glider.call(glider.Field(*seat, queue))
    if index is not None:
        before, behind = tables[:index], tables[index + 1:]
        if after.seated is not None:
            # A first guest keeps the table's place.
            tables = before + ((word, after.seated),) + behind
        else:
            tables = before + behind
            if after.table is not None:
                tables += ((after.table, None),)
    return word, Paper(tables, after.queue)
