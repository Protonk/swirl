"""A reader behind the right packet. Only the launch writes an instruction."""

from copy import copy, deepcopy
from typing import NamedTuple, Optional

from ..packets import START
from ..post import PORTS
from .passages import LEADER, checkpoint

WEST = 130
STEP = 26
LAG = 6
READER, COMPANION, ANNA, RESIDENT = 385, 386, 387, 388
PHASES = (0, 2, 4, None)  # None leaves the circuit empty


class Passage(NamedTuple):
    company: tuple       # local knocks with company, before departure
    calls: tuple         # company bit at each junction, omitting private waits
    following: Optional[int]   # seal leaving six knocks behind, if any
    left: int            # letters remaining in the station


def entrance(x):
    return (x, 0, 1), 668


def path(room, start, length, stop, *, live=False):
    """Follow a frozen road. Verify the named endpoint, including the sheet."""
    here = start
    route = []
    for _ in range(length):
        town, i = here
        route.append(here)
        j = room.edits.get(here, room.base[i]) if live else room.base[i]
        here = room.destination(town, i, j), j
    assert here == stop and len(set(route)) == length
    return tuple(route)


def road(room, x, live=False):
    return path(room, entrance(x), STEP, entrance(x+1), live=live)


def orbit(room, x):
    start = (x, 0, 1), 665
    return path(room, start, LAG, start)


def gates(room, places):
    return {(town, i//PORTS) for town, i in places if i < PORTS*room.n**3}


def certify_street(start):
    """Use with packet_blocks(). Check the geometry once and the old traffic
    through one translated return. The induction is in READING.md.
    """
    assert start.time == START and start.rule == "local" and start.first is None
    room = deepcopy(start)
    # The sections consist of the same 32 slots in either order. Only the
    # road into the next section crosses the boundary in this set of slots.
    for x in (WEST, WEST+1):
        main, side = road(room, x), orbit(room, x)
        assert set(road(room, x, True)) == set(main)
        assert set(main).isdisjoint(side)
        places = main + side
        assert {s[0] for s, _ in places} == {x, x+1}
        adjacent = road(room, x+1) + orbit(room, x+1)
        assert set(places).isdisjoint(adjacent)
        assert gates(room, places).isdisjoint(gates(room, adjacent))

    # A large x alone cannot tell which parallel road a letter uses.
    # Retain both transverse coordinates in the comparisons.
    side = orbit(room, WEST)
    inputs = {(s[1:], i) for s, i in side}
    parity = {(s[1:], i//PORTS): j % 2 for j, (s, i) in enumerate(side)
              if i < PORTS*room.n**3}
    assert len(parity) == 4
    for (s, i), j in room.edits.items():
        if s[0] >= WEST and (s[1:], i) in inputs:
            assert j == room.base[i]
    appointments = []
    for t in range(2*STEP):
        if room.mail[LEADER][1] == 668:
            appointments.append((t, room.mail[LEADER]))
        for town, i in room.mail.values():
            if town[0] < 128:
                continue
            assert town[0] > WEST+2
            assert (town[1:], i) not in inputs
            key = town[1:], i//PORTS
            if i < PORTS*room.n**3 and key in parity:
                assert t % 2 != parity[key]
        room.step()
    assert appointments == [(15, entrance(144)), (15+STEP, entrance(145))]


def resident(room, x, phase, age=0):
    """Place it now so it uses 665 'phase' knocks after the reader enters."""
    if phase not in (0, 2, 4):
        raise ValueError("choose phase 0, 2 or 4")
    return orbit(room, x)[(-age-phase) % LAG]


def company(room, seal):
    """What can be seen on arrival? No tick or observation at a private wait."""
    town, i = room.mail[seal]
    if i >= PORTS*room.n**3:
        return None
    return any(k != seal and h == town and j//PORTS == i//PORTS
               for k, (h, j) in room.mail.items())


def local_post(start, x, phase, fresh=False):
    """One vacated section and a single entrance on the west."""
    main, side = road(start, x), orbit(start, x)
    places = set(main+side)
    room = copy(start)
    room.mail = {READER: entrance(x)}
    room.edits = {} if fresh else {a: start.edits[a] for a in places if a in start.edits}
    if phase is not None:
        room.mail[RESIDENT] = resident(room, x, phase)
    return room


def frames(room, x, follower, *, anna=None, through=STEP+2*LAG):
    """Yield the live room before each departure. Capture the eastern exits."""
    places = set(road(room, x) + orbit(room, x))
    finish = entrance(x+1)
    for t in range(through+1):
        if t == anna:
            assert entrance(x) not in room.mail.values()
            room.mail[ANNA] = entrance(x)
        if t == LAG and follower:
            assert entrance(x) not in room.mail.values()
            room.mail[COMPANION] = entrance(x)
        exits = []
        for seal, a in list(room.mail.items()):
            if a == finish:
                exits.append((t, seal))
                del room.mail[seal]
            else:
                assert a in places
        yield t, exits
        if t < through:
            room.step()


def state(room):
    """All occupied slots and every exception to the common opening map."""
    return room.mail.copy(), {a: j for a, j in room.edits.items() if j != room.base[a[1]]}


def station(start, x, phase, follower, *, fresh=False):
    """Catch everything at the eastern boundary. Check the state left behind."""
    room = local_post(start, x, phase, fresh)
    expected = road(room, x, live=True)
    exits, heard, calls = [], [], []
    for t, departures in frames(room, x, follower):
        exits.extend(departures)
        if t < STEP:
            assert room.mail[READER] == expected[t]
            bit = company(room, READER)
            if bit is not None:
                calls.append(bit)
                if bit:
                    heard.append(t)
        if t == STEP+LAG:
            settled = state(room)
        if t == STEP+2*LAG:
            assert state(room) == settled

    assert exits[0] == (STEP, READER) and len(calls) == 18
    assert len(exits) == 1 or (len(exits) == 2 and exits[1][0] == STEP+LAG)
    tag = exits[1][1] if len(exits) == 2 else None
    return Passage(tuple(heard), tuple(calls), tag, len(room.mail))


def transitions(start, *, fresh=False):
    """The first two vacated stations give both parities of the repeating road."""
    return {(x % 2, phase, carry): station(start, x, phase, carry, fresh=fresh)
            for x in (WEST, WEST+1) for phase in PHASES for carry in (False, True)}


def launch(start, phases, *, anna=False):
    """Place all mail at the packet cut. No later intervention or change to a road."""
    room = deepcopy(start)
    room.mail[READER] = entrance(WEST)
    if anna:
        # The last input of the preceding station leads into 668 one knock later.
        room.mail[ANNA] = road(start, WEST-1, live=True)[-1]
    for j, phase in enumerate(phases):
        if phase is not None:
            room.mail[RESIDENT+j] = resident(room, WEST+j, phase, j*STEP)
    assert len(set(room.mail.values())) == len(room.mail)
    return room


def show_street():
    start = checkpoint()
    certify_street(start)
    print("\nThe reader, six knocks ahead. Times of company by incoming state.")
    print("  town    phase       alone        with a companion      out    left")
    rows = transitions(start)
    for parity, name in enumerate(("even", "odd")):
        for phase in PHASES:
            a, b = (rows[parity, phase, carry] for carry in (False, True))
            out = "".join(str(int(r.following is not None)) for r in (a,b))
            print(f"  {name:5}   {str(phase):4}    {str(a.company):15} {str(b.company):21}"
                  f"  {out}    {a.left} {b.left}")


if __name__ == "__main__":
    show_street()
