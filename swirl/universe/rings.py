"""The two cuts of a three-switch clock. Reuse the copy rule of Four letters home."""

from typing import NamedTuple

from growth.callers import copy_predecessor, ready


class NoReturn(Exception):
    """The investigator has found a stopped configuration. No bell rings for this."""


class Gate(NamedTuple):
    """One strip, or two with their last-to-first links crossed.

    A last switch consumes its own permission. A first switch writes a
    receipt on the corresponding wire. Only the two cuts meet the desk.
    """
    bits: str
    permissions: tuple
    returns: tuple

    @classmethod
    def release(cls, *strips):
        if len(strips) not in (1, 2) or any(s not in ("101", "010") for s in strips):
            raise ValueError("release one or two clocks held at their cuts")
        return cls("".join(strips), (True,) * len(strips), (False,) * len(strips))

    def available(self):
        return tuple(i for i in range(len(self.bits))
                     if (i % 3 != 2 or self.permissions[i // 3]) and ready(self.bits, i))

    def copy(self, i):
        if i not in self.available():
            raise ValueError("the switch has no permission or no room")
        permits, receipts = list(self.permissions), list(self.returns)
        side, local = divmod(i, 3)
        if local == 2:
            permits[side] = False
        if local == 0:
            receipts[side] = True
        return Gate(copy_predecessor(self.bits, i), tuple(permits), tuple(receipts))


class Stroke(NamedTuple):
    switch: int
    after: Gate


def passage(*strips, choose=min):
    """One possible film. choose sees only the moves presently available."""
    gate = Gate.release(*strips)
    film = []
    while not all(gate.returns):
        moves = gate.available()
        if not moves:
            raise NoReturn(gate.bits)
        i = choose(moves)
        gate = gate.copy(i)
        film.append(Stroke(i, gate))
    return tuple(film)
