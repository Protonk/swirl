"""One different cut for Swirl. One slip moves per call."""

from typing import NamedTuple, Optional

from .slips import gliderPieces, join, move


class Field(NamedTuple):
    table: Optional[int]
    seated: Optional[tuple]
    queue: tuple


def opening(turned=False):
    left = (5, 3)
    return Field(13, None, (left, left if turned else left[::-1]))


def call(field):
    table, seated, queue = field
    slip, rest = queue[0], queue[1:]
    guest = move(slip)
    if guest is None:
        raise ValueError("An equal pair cannot move.")
    word = sum(slip)
    if word != table:
        return word, Field(table, seated, rest + (guest,))
    return word, seat(Field(table, seated, rest), guest)


def seat(field, guest):
    """Accept one already moved guest. Its caller has left the free stock."""
    table, seated, rest = field
    if seated is None:
        return Field(table, guest, rest)

    # Same meeting as at Thirteen until the guests face opposite ways.
    result = join(seated, guest)
    if result[0] != result[1]:
        return Field(None, None, rest + (join(result, (table, table)),))

    # Let the guests make the new table. Cut the old one at the
    # unchanged entry, left-heavy piece first on the queue.
    y = min(guest)
    pieces = tuple(gliderPieces(table, y))
    return Field(result[0], None, rest + pieces)


if __name__ == '__main__':
    for turned in (False, True):
        field = opening(turned)
        print('Alike' if turned else 'Opposite', field)
        for _ in range(8):
            word, field = call(field)
            print(f'{word:4}', field)
