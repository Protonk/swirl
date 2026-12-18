"""A finite return check for three pieces of the open post.

Run python3 -m growth.packets. The argument extending the check is in ROOM.md.
"""

from typing import NamedTuple

from .post import PORTS
from .room import Room, opened

START = 4096


class Block(NamedTuple):
    period: int
    shift: int
    visits: list
    permutation: dict


def packet_blocks():
    """Check the translated returns and retain one period of junction visits."""
    room = Room(opened(4, 4, 80))
    for _ in range(START):
        room.step()

    def cell(address):
        sheet, i = address
        return tuple(room.n*a+b//2-2 for a, b in zip(sheet, room.xyz[i]))

    # The sample strips in tapes.py must be untouched at the cut.
    assert all(-230 <= cell(addr)[0] < 650 for addr in room.first)

    # Cut between whole towns at two empty gaps. Once translated back,
    # compare the entire half-space, including switches behind the tail.
    def region(address):
        x = address[0][0]
        return -1 if x <= -32 else 1 if x >= 128 else 0

    def translate(address, towns):
        (x, y, z), i = address
        return (x+towns, y, z), i

    def switches(side, towns):
        # Absent entries agree too, by periodicity of the release table.
        return {translate(addr, -towns): j for addr, j in room.edits.items()
                if j != room.base[addr[1]] and region(translate(addr, -towns)) == side}

    groups = {s: {tag: addr for tag, addr in room.mail.items() if region(addr) == s}
              for s in (-1, 0, 1)}
    assert [len(g) for g in groups.values()] == [6, 317, 61]
    initial = {s: switches(s, 0) for s in (-1, 1)}

    # Close the middle letters under the frozen exits at START. Later trades
    # between these inputs permute exits within this same finite set.
    middle = set()
    for addr in groups[0].values():
        while addr not in middle:
            assert len(middle) < 1942 and region(addr) == 0
            middle.add(addr)
            sheet, i = addr
            j = room.edits.get(addr, room.base[i])
            addr = room.destination(sheet, i, j), j
    assert len(middle) == 1942
    cells = [cell(addr) for addr in middle]
    assert (min(x for x, y, z in cells), max(x for x, y, z in cells)) == (-43, 298)
    assert all(-8 <= y < 8 and -8 <= z < 8 for x, y, z in cells)

    # Every departure in a returning block stays on its side of the cut.
    # Save the phase of each address for the last visit calculation below.
    periods = {-1: (80, -1), 1: (52, 2)}
    phases = {-1: [], 1: []}
    visits = {-1: [], 1: []}
    blocks = {}
    for dt in range(105):
        if dt:
            room.step()
        for side, (period, towns) in periods.items():
            old = groups[side]
            if dt < period:
                coords = [cell(room.mail[k]) for k in old]
                assert all(region(room.mail[k]) == side for k in old)
                assert all(-8 <= y < 8 and -8 <= z < 8 for x, y, z in coords)
                phases[side].append([x for x, _, _ in coords])
                visits[side].extend((dt, xyz, k, room.mail[k][1] % PORTS)
                                    for k, xyz in zip(old, coords)
                                    if room.mail[k][1] < PORTS * room.n**3)
            if dt == period or (side == 1 and dt == 2*period):
                shift = towns * (dt//period)
                assert switches(side, shift) == initial[side]
                owner = {a: k for k, a in old.items()}
                after = {k: owner[translate(room.mail[k], -shift)] for k in old}
                changes = {k: v for k, v in after.items() if k != v}
                if side == 1 and dt == period:
                    assert changes == {24: 273, 273: 24, 87: 347, 347: 87, 219: 326, 326: 219}
                else:
                    assert not changes
                if dt == period:
                    # 'after' names the previous occupant of each final place.
                    blocks[side] = Block(period, shift*room.n, visits[side],
                                         {v: k for k, v in after.items()})

    # Each axial coordinate recedes monotonically when sampled once per
    # block. Half-open cells on the left use -1-x for the shell index.
    result = {}
    for side, (period, towns) in periods.items():
        shift = abs(towns)*room.n
        reach = [(dt, x if side == 1 else -1-x)
                 for dt, xs in enumerate(phases[side]) for x in xs]
        result[side] = min(d for _, d in reach), max(d for _, d in reach)
        if side == -1:
            for r, expected in ((512, 20608), (1024, 41088)):
                last = max(START+dt+period*((2*r-1-d)//shift) for dt, d in reach)
                assert last == expected
        else:
            # Even the slowest right-hand phase leaves both shells sooner.
            assert max(START+dt+period*((2*r-1-d)//shift)
                       for dt, d in reach for r in (512, 1024)) < 20608
    return result, blocks


def check_packets():
    return packet_blocks()[0]


if __name__ == "__main__":
    print("Shell indices in one block each, negative and positive x", check_packets())
