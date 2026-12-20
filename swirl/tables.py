"""Fable's table for two. A key e stands for (e,e), its value for the first guest."""

from .after_you import join, move


def arrive(slip, tables, *, split=False):
    """Make one replacement, update the tables and return all free results.

    There is at most one table at each address in these experiments. A collision
    between tables needs another rule. The optional cut applies only at a tie.
    """
    moved = move(slip)
    if moved is None:
        raise ValueError("a quiet pair cannot take a turn")
    e = max(moved)
    if e not in tables:
        return (moved,)
    first = tables[e]
    if first is None:
        tables[e] = moved
        return ()

    a, b = join(join(first, moved), (e, e))
    if a != b:
        del tables[e]
        return ((a, b),)

    # The guests are (e,y) and (y,e), in either order.
    y = min(moved)
    if split and 0 < 2*y - e < e - y:
        tables[e] = None
        return (e - y, 2*y - e), (y, e - y), (y, e)
    if a in tables:
        raise ValueError("two tables at one address")
    del tables[e]
    tables[a] = None
    return ()


def sit(slip, tables):
    """In the original rule there is at most one free result."""
    free = arrive(slip, tables)
    return free[0] if free else None
