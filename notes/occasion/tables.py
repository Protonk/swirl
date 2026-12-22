"""Investigator of the fixed local field, not Dido's memory.

Run from root: python3 notes/occasion/tables.py
"""
from __future__ import annotations
from dataclasses import dataclass
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl.slips import join, move
from swirl.tables import arrive


OPENINGS = ((7, 6), (6, 7), (8, 5), (5, 8))
HELPERS = ((27, 6), (22, 12))


class Lane:
    """Two private tables and one shared table, all initially empty."""
    def __init__(self, private, shared):
        self.private = private
        self.shared = shared

    def address_map(self, e):
        return self.private if e in (33, 34) else self.shared

    def __contains__(self, e):
        return e in self.address_map(e)

    def __getitem__(self, e):
        return self.address_map(e)[e]

    def __setitem__(self, e, value):
        self.address_map(e)[e] = value

    def __delitem__(self, e):
        del self.address_map(e)[e]


@dataclass(frozen=True)
class Cut:
    free: tuple
    # Fixed layout: two lane-local maps and the shared map.
    tables: tuple
    outlet: tuple | None = None
    heard: int | None = None


def opening(left, right):
    free = tuple(sorted((lane, slip) for lane, visitor in enumerate((left, right))
                        for slip in (visitor, *HELPERS)))
    return Cut(free, (((33, None), (34, None)), ((33, None), (34, None)), ((179, None),)))


def material(cut):
    slips = [slip for _, slip in cut.free]
    for tables in cut.tables:
        for address, guest in tables:
            slips.append((address, address))
            if guest is not None:
                slips.append(guest)
    if cut.outlet is not None:
        slips.append(cut.outlet)
    return tuple(map(sum, zip(*slips)))


def doer(cut, index):
    """One enabled ordinary move, with its actual local address lookup."""
    lane, slip = cut.free[index]
    maps = [dict(tables) for tables in cut.tables]
    address = sum(slip)
    common_contact = address == 179 and address in maps[2]
    free = list(cut.free)
    del free[index]
    returned = arrive(slip, Lane(maps[lane], maps[2]))
    outlet = cut.outlet
    if common_contact and returned:
        assert outlet is None and len(returned) == 1
        outlet = returned[0]
    else:
        free.extend((lane, s) for s in returned)
    result = Cut(tuple(sorted(free)), tuple(tuple(sorted(m.items())) for m in maps),
                 outlet, cut.heard)
    # A move adds the larger old entry to the column total.
    expected = join(material(cut), (max(slip), 0) if slip[0] < slip[1]
                    else (0, max(slip)))
    assert material(result) == expected
    return result


def listen(cut):
    """An actual local outlet move, available immediately on delivery."""
    assert cut.outlet is not None and cut.heard is None
    spoken = sum(cut.outlet)
    delivered = move(cut.outlet)
    assert delivered is not None
    result = Cut(cut.free, cut.tables, delivered, spoken)
    expected = join(material(cut), (max(cut.outlet), 0) if cut.outlet[0] < cut.outlet[1]
                    else (0, max(cut.outlet)))
    assert material(result) == expected
    return result


def children(cut, withheld=()):
    for i, actor in enumerate(cut.free):
        if actor not in withheld and move(actor[1]) is not None:
            yield doer(cut, i)
    if cut.outlet is not None and cut.heard is None:
        yield listen(cut)


def investigate(left, right, withheld=()):
    start = opening(left, right)
    agrees = OPENINGS.index(left) // 2 == OPENINGS.index(right) // 2
    delivered = set()
    heard = set()
    terminal = set()
    edges = 0

    @lru_cache(None)
    def visit(cut):
        nonlocal edges
        if cut.outlet is not None and cut.heard is None:
            delivered.add(cut)
            assert sum(cut.outlet) % 2 == (0 if agrees else 1)
            assert move(cut.outlet) is not None
        if cut.heard is not None:
            heard.add(cut)
            assert cut.heard % 2 == (0 if agrees else 1)
        next_cuts = tuple(children(cut, withheld))
        edges += len(next_cuts)
        if not next_cuts:
            terminal.add(cut)
            return (1, int(cut.heard is not None))
        totals = [visit(c) for c in next_cuts]
        return tuple(map(sum, zip(*totals)))

    runs, answered = visit(start)
    return dict(cuts=visit.cache_info().currsize, edges=edges, deliveries=len(delivered),
                heard=len(heard), terminal=len(terminal), runs=runs, answered=answered)


def main():
    totals = {}
    for left, right in product(OPENINGS, repeat=2):
        result = investigate(left, right)
        assert result['runs'] == result['answered']
        for name, count in result.items():
            totals[name] = totals.get(name, 0) + count
    print('16 deals, per-deal totals summed:', totals)
    for label, withheld in [('necessary', ((0, HELPERS[0]),)),
                            ('unused', ((0, HELPERS[1]),))]:
        result = investigate(OPENINGS[0], OPENINGS[2], withheld)
        print(label, result)
        assert result['answered'] == (result['runs'] if label == 'unused' else 0)


if __name__ == '__main__':
    main()
