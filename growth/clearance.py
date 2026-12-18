"""Room for a witness. A ring of switches, with optional requests for room.

Only the first section runs the post. Places here FOLLOW their switches, as
in Eight ticks and no bell. Neither the film nor the budget feeds a switch.
"""

from itertools import accumulate, groupby
from typing import NamedTuple

from swirl.dido import offer_room, third_switch
from .callers import copy_predecessor, ready


class Ring(NamedTuple):
    bits: str
    offers: frozenset = frozenset()  # indexed by recipient, one latch per request


def joined(ends):
    """Each end names one three-switch piece. Keep no marks at the joins."""
    pieces = {'1': '101', '0': '010'}
    return Ring(''.join(pieces[bit] for bit in ends))


def view(bits, i):
    return bits[i-1] + bits[i] + bits[(i+1) % len(bits)]


def _sites(requests, n):
    sites = frozenset(requests)
    if any(type(i) is not int or not 0 <= i < n for i in sites):
        raise ValueError('choose switches on this ring')
    return sites


def moves(ring, requests=()):
    """Offer from the next switch, or copy here. Either may have to wait."""
    w, offers = ring
    requests = _sites(requests, len(w))
    if not offers <= requests:
        raise ValueError('keep the installation fixed through the run')
    for i in range(len(w)):
        if i in requests and i not in offers:
            if offer_room(*view(w, (i+1) % len(w))):
                yield 'offer', i
        elif ready(w, i):
            yield 'copy', i


def act(ring, event):
    """Apply an event supplied by moves. Taking a copy spends its offer."""
    kind, i = event
    if kind == 'offer':
        return Ring(ring.bits, ring.offers | {i})
    if kind == 'copy':
        return Ring(copy_predecessor(ring.bits, i), ring.offers - {i})
    raise ValueError(event)


def first_arrivals(bits, waiting):
    """An alternative installation. A marked switch needs a fresh input edge.

    The upstream copy itself clears the wait. No offer or return path.
    """
    waiting = _sites(waiting, len(bits))
    for i in range(len(bits)):
        if i not in waiting and ready(bits, i):
            yield i, copy_predecessor(bits, i), waiting - {(i+1) % len(bits)}


# The investigator can put a camera anywhere and order the changes.

def places(w):
    return tuple(int(x != y) for x, y in zip(w, w[1:] + w[:1]))


def film(start, order):
    """Initial row, then one row per copy. No requests in this experiment."""
    yield start.bits
    for i in order:
        if not ready(start.bits, i):
            raise ValueError(f'closed switch {i} in {start.bits}')
        start = act(start, ('copy', i))
        yield start.bits


def journal(rows, i):
    """Grant a perfect recorder. Write the initial view and each change of it."""
    return tuple(k for k, _ in groupby(view(w, i) for w in rows))


def stamped(rows, i, radius, dial):
    """The camera can read a common hand only when its view changes."""
    last = None
    for tick, w in enumerate(rows):
        window = ''.join(w[j % len(w)] for j in range(i-radius, i+radius+1))
        if window != last:
            yield tick % dial, window
            last = window


def exposure(rows):
    """The referee gives unit weight to the view immediately after each copy."""
    return sum(w[-1] != w[0] for w in rows[1:])


def shutter(pieces, sharp=False):
    """Move the closing of the shutter, optionally moving the opening too."""
    if pieces < 3:
        raise ValueError('start with at least three pieces')
    n = 3 * pieces
    head = (n-1, 2, 1)
    far = tuple(i for j in range(5, n-3, 3) for i in (j, j-1, j-2))
    if sharp:
        block = far + (n-3,)
        return (2, n-1, 1, n-2, 0) + block, head + (n-2,) + block + (0,)
    tail = (n-2, n-3)
    return head + (0,) + far + tail, head + far + (0,) + tail


def guarded_shutter(s, t, radius=1):
    """Swap two stretches of work, each lasting whole turns of a 2n hand.

    The two active sections contain s and t three-switch pieces. Leave at
    least twice the camera radius between them in both directions.
    """
    if min(s, t, radius) < 1:
        raise ValueError('use positive lengths and camera radius')
    gap = 3 * ((2*radius + 2) // 3)
    n = 3*(s+t) + 2*gap
    hand = 2*n
    if min(s*(s+2), t*(t+1)) < hand:
        raise ValueError('each section must accommodate one turn')
    start = copy_predecessor('101' * (n//3), n-1)

    def section(indices, work):
        w = start
        for _ in range(work):
            i = next(i for i in indices if ready(w, i))
            w = copy_predecessor(w, i)
            yield i

    left = tuple(section(range(3*s), hand))
    right = tuple(section(range(3*s+gap, n-gap), t*(t+1)//hand * hand))
    return joined('1' * (n//3)), ((n-1,) + left + right, (n-1,) + right + left)


def ninth(quiet):
    """The same four distant copies may fall on either side of the bell."""
    if not 8 <= quiet <= 12:
        raise ValueError('choose 8 through 12 quiet ticks')
    far = (6, 5, 4, 3)
    return (8, 7, 5, 4, 2, 1, 3, 2) + far[:quiet-8] + (0,) + far[quiet-8:]


def third_trials(ends):
    """Every order up to switch 2's first verdict. Only zero knows its pin."""
    start = joined(ends)
    if len(start.bits) != 9:
        raise ValueError('join three pieces')
    pinned = start.bits[-1] == start.bits[0]
    opening = view(start.bits, 2)
    initial = opening[1]
    todo = [(start, (), (opening,), third_switch(initial, *opening))]
    while todo:
        ring, order, tape, answer = todo.pop()
        if answer is not None:
            yield order, tape, answer
            continue
        choices = [e for e in moves(ring) if not pinned or e[1] != 0]
        if not choices:
            raise ValueError('the post stopped without a verdict')
        for event in choices:
            after = act(ring, event)
            log, verdict = tape, None
            if event[1] in (1, 2, 3):
                reading = view(after.bits, 2)
                log = tape + (reading,)
                verdict = third_switch(initial, *reading)
            todo.append((after, order + (event[1],), log, verdict))


def budget(bits, requests):
    """Exact copies still due at each switch, or None for perpetual motion.

    Try each cut just after a final letter. Match vacancies from right to
    left. Each pass is linear, regardless of the number of possible stops.
    """
    busy = places(bits)
    n = len(bits)
    requests = _sites(requests, n)
    if not any(busy):
        return (0,) * n
    if busy.count(0) > len(requests):
        return None
    best, least = None, None
    for cut in range(n):
        target, area = [1] * n, 0
        p = n-2  # keep the last place full, even if the first is vacant
        for a in range(n-1, -1, -1):
            if busy[(cut+a) % n]:
                continue
            p = min(p, a)
            while p >= 0 and (cut+p) % n not in requests:
                p -= 1
            if p < 0:
                break
            target[(cut+p) % n] = 0
            area += a-p
            p -= 2
        else:
            if least is None or area < least:
                best, least = target, area
    if best is None:
        return None
    heights = tuple(accumulate((x-y for x, y in zip(busy, best)), initial=0))[:-1]
    base = min(heights)
    return tuple(h - base for h in heights)


def show_clearance():
    print('\nRoom for a witness   one copy, one exposure unit')
    print('  cameras    fixed opening     moving both ends')
    for pieces in (3, 4, 10, 20):
        n, readings = 3 * pieces, []
        for sharp in (False, True):
            a, b = (tuple(film(joined('1' * pieces), order)) for order in shutter(pieces, sharp))
            assert all(journal(a, i) == journal(b, i) for i in range(n))
            readings.append(f'{exposure(a):2}/{n} or {exposure(b):2}/{n}')
        print(f'     {n:2}     ' + '     '.join(readings))
    start, orders = guarded_shutter(12, 12)
    a, b = (tuple(film(start, order)) for order in orders)
    assert all(tuple(stamped(a, i, 1, 156)) == tuple(stamped(b, i, 1, 156)) for i in range(78))
    print(f'  78 cameras, stamps modulo 156    light {exposure(a)}/313 or {exposure(b)}/313')
    for ends, order in [('111', '852741630'), ('101', '876543210')]:
        rows = tuple(film(joined(ends), map(int, order)))
        print('  ends', ends, 'at zero', *journal(rows, 0))
    print('  requests        copies + offers remaining for ends 111 / 101')
    for sites in [(0,), (0, 3, 6), (0, 2, 4), (0, 1, 4), (0, 1, 2, 3)]:
        costs = [budget(joined(e).bits, sites) for e in ('111', '101')]
        print(' ', str(sites).ljust(15), ' / '.join(
            'forever' if c is None else f'{sum(c)} + {sum(c[i] for i in sites)}'
            for c in costs))
    print('  let zero stay shut on a vacancy, listen at two')
    for ends in ('111', '110', '101'):
        for tape, answer in sorted({(t, a) for _, t, a in third_trials(ends)}):
            print(' ', ends, ' '.join(tape), 'agree' if answer else 'mixed')


if __name__ == '__main__':
    show_clearance()
