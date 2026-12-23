"""Two uses of a free slip. See Swirl.Hand. Run from the repository root."""

from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl import dido, glider, slips


def opening(visitor):
    return glider.Field(3, None, ((1, 2), (2, 1), visitor))


def act(field, choice):
    """Take one occurrence. A walk needs no table. Sitting makes no call."""
    use, slip = choice
    rest = list(field.queue)
    if slip not in rest:
        return None
    rest.remove(slip)
    if use == 'walk':
        moved = slips.move(slip)
        if moved is None:
            return None
        return field._replace(queue=tuple(rest) + (moved,))
    if use != 'sit':
        raise ValueError(use)
    if field.table != max(slip) or not slips.admissible(field.table, min(slip)):
        return None
    return glider.seat(field._replace(queue=tuple(rest)), slip)


def listen(slip, held=False):
    """The hand has exclusive custody. Only the stamp goes to the reader."""
    moved = slips.move(slip)
    if moved is None:
        return None
    held, report = dido.appointment(held, sum(slip) % 3 == 0)
    return moved, held, report


# The rest is the examiner's. Keep all the stock and choose particular
# histories. A stopped replay never counts as a missed appointment.
def play(field, choices):
    for choice in choices:
        after = act(field, choice)
        if after is None:
            raise ValueError((field, choice))
        field = after
    return field


def walk_to(slip, address):
    route = []
    while max(slip) < address:
        route.append(('walk', slip))
        slip = slips.move(slip)
    if max(slip) != address:
        raise ValueError('Passed the address')
    return route, slip


def prepare(address):
    """One legal way the two arms can build this table, leaving a visitor alone."""
    field = glider.Field(3, None, ((1, 2), (2, 1)))
    route = []
    while field.table < address:
        for slip in field.queue:
            travel, guest = walk_to(slip, field.table)
            choices = travel + [('sit', guest)]
            field = play(field, choices)
            route.extend(choices)
    if field.table != address:
        raise ValueError('No such table on this road')
    return route, field.queue


def visit(address, visitor, partner=0, first=True):
    """The visitor makes its calls before the pair have even begun."""
    journey, guest = walk_to(visitor, address)
    make, pair = prepare(address)
    meet, other = walk_to(pair[partner], address)
    seats = [('sit', guest), ('sit', other)]
    if not first:
        seats.reverse()
    return journey + make + meet + seats


def parcel(name):
    """The examiner chooses which free slip to forward. Retain the whole field."""
    visitor = (1, 27)
    if name == 'passed':
        choices = walk_to(visitor, 83)[0] + prepare(89)[0]
        field = play(opening(visitor), choices)
        return field, field.queue[0]
    choices = visit(55, visitor)
    if name == 'other':
        choices += walk_to((13, 21), 89)[0]
    elif name != 'kept':
        raise ValueError(name)
    field = play(opening(visitor), choices)
    return field, field.queue[-1]


def canonical(field):
    # Order has no force. Sorting here collapses equal examiner's records.
    return field._replace(queue=tuple(sorted(field.queue)))


def columns(field):
    total = (field.table or 0,) * 2
    for slip in field.queue + (field.seated or (0, 0),):
        total = slips.join(total, slip)
    return total


def survey(visitor, limit):
    """All finite orders up to a depth, including walkers passing open seats."""
    layer = Counter({canonical(opening(visitor)): 1})
    products = set()
    tables = set()
    for _ in range(limit):
        following = Counter()
        for field, paths in layer.items():
            before = columns(field)
            for slip in field.queue:
                for use in ('walk', 'sit'):
                    after = act(field, (use, slip))
                    if after is None:
                        continue
                    if use == 'sit':
                        assert columns(after) == before
                        if after.table is None:
                            products.add((field.table, after.queue[-1]))
                        elif after.table != field.table:
                            tables.add(after.table)
                    else:
                        assert columns(after) == tuple(
                            v - x + y for v, x, y in zip(before, slip, slips.move(slip)))
                    following[canonical(after)] += paths
        layer = following
    return sum(layer.values()), products, tables


if __name__ == '__main__':
    for name in ('kept', 'passed', 'other'):
        field, slip = parcel(name)
        print(name, field, 'forward', slip)
    for e, visitor in [(13, (1, 6)), (13, (12, 1)), (55, (1, 27))]:
        for side in (0, 1):
            field = play(opening(visitor), visit(e, visitor, side))
            assert field == play(opening(visitor), visit(e, visitor, side, False))
            print('Visitor', visitor, 'at', e, 'either order leaves', field)
            slip = field.queue[-1]
            x, held, _ = listen(slip)
            _, _, report = listen(x, held)
            print('  Calls', sum(slip), sum(x), 'two threes?', report)
        count, products, tables = survey(visitor, 40)
        print('Orders of length 40', count, 'products', sorted(products),
              'tables made', sorted(tables))
