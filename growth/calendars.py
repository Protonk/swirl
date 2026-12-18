"""Ask the same street twice. Run python3 -m growth.calendars [--check]."""

from argparse import ArgumentParser
from random import Random
from typing import NamedTuple

from swirl.dido import anna_date, corrected_date, echo_date
from .chronology import HIDDEN, SITE, openings
from .post import PORTS, index
from .street import entrance, shortages, street, switches


class Reading(NamedTuple):
    waking: int             # referee only
    before: tuple           # local (elapsed, count), just short appointments
    after: tuple            # local dates of shortages after any replacement

    def dates(self):
        """Use on the sixteen openings with the agreed return at the tenth call."""
        if len(self.after) == len(self.before):
            raise ValueError("the joint reading requires returning Anna's letter")
        return anna_date(self.before[5][0]), echo_date(self.after, restored=True)


class Comparison(NamedTuple):
    changed: Reading
    ordinary: Reading
    renamed: int
    first_difference: tuple


def scrambled(key, site):
    """The wall builder's deal. Carry six public switches along with the house."""
    rng, public = Random(key), switches()
    phase = public.copy()
    for j in range(7, 328):
        if site <= j < site + 6:
            phase[j] = public[SITE + j - site]
        else:
            phase[j] = rng.randrange(2)
    return phase


def check_wall(key, site):
    """Check a local answer against the launch clock, without a sister."""
    dates = [t for t, _ in shortages(scrambled(key, site), site, 24000)]
    age = dates[4]
    answer = echo_date((t-age for t in dates[4:] if t-age <= 20000), site=site)
    assert answer == age, (key, site, age, answer)
    return age


def exchange(room, a, b):
    x, y = (room.edits.get(p, room.base[p[1]]) for p in (a, b))
    room.edits[a], room.edits[b] = y, x


def side_street(room, early=False):
    """Two extra letters and a road in the yz plane. Set up before the first step.

    The upper chain brings two letters eight knocks apart to (31,30,0).
    The lower chain has enough room for outgoing traffic through knock 1940.
    """
    def address(y, z, port):
        x, y, z = 33, y + 2, z + 2
        return (x//4, y//4, z//4), PORTS*index(4, x, y, z) + port

    for i in range(1, 340):
        exchange(room, address(30-i, i, 11), address(30-i, i, 9))
    exchange(room, address(30, 0, 9), address(30, 0, 10))
    for i in range(1, 710):
        exchange(room, address(30-i, -i, 8), address(30-i, -i, 10))
    for tag, date in enumerate((649, 657), 1001):
        t = date - 4*early
        room.mail[tag] = address(30 - (t+1)//2, (t-1)//2, 8)


def listen(room, stop, *, keep=None, restore=False, alterations=(), seals=None):
    """Read before each departure. Leave the post at stop, before departure.

    keep is Anna's local delay. With no keeper, only the launch and any
    explicitly listed alterations can affect the ordinary motion. If requested,
    record both labelled entrances from waking, including the courier's parcel
    at the instant Dido puts it into the known vacant entrance.
    """
    start, ticket = None, None
    short, echoes = [], []
    a, i = entrance(30, 0)
    j = room.base[i]
    door = room.destination(a, i, j), j
    incoming, outgoing = entrance(SITE, 2), entrance(SITE, 0)
    for t in range(stop + 1):
        for when, corner in alterations:
            if when == t:
                exchange(room, entrance(corner, 0), entrance(corner, 2))
        if keep is not None and t % 4 == 1:
            if start is None and door not in room.mail.values():
                start = t
            elif start is not None and t == start + keep:
                ticket, = (k for k, addr in room.mail.items() if addr == door)
                del room.mail[ticket]
        if t % 4 == 0:
            count = (incoming in room.mail.values()) + (outgoing in room.mail.values())
            if count < 2:
                short.append((t, count))
                if restore and len(short) == 10:
                    # A courier walks 419 edges and waits. Dido posts at
                    # the agreed entrance, before the exchange at this knock.
                    assert ticket is not None and t >= start + keep + 419
                    assert count == 1 and incoming not in room.mail.values()
                    room.mail[ticket] = incoming
                else:
                    echoes.append(t)
            if seals is not None and len(short) >= 5:
                tags = {p: k for k, p in room.mail.items()}
                seals.append((tags.get(incoming), tags.get(outgoing)))
        if t != stop:
            room.step()
    waking = short[4][0]
    return Reading(waking, tuple((t-waking, c) for t, c in short[4:]),
                   tuple(t-waking for t in echoes[4:]))


def wager():
    """Compare Dido's whole past at the cut, then all inputs to the next step."""
    a, b = street(switches()), street(switches({100: 1}))
    changes = ((800, 96), (800, 98), (2000, 96))
    left, right = [], []
    x = listen(a, 2000, keep=524, restore=True, alterations=changes, seals=left)
    y = listen(b, 2008, keep=524, restore=True, seals=right)
    assert (x.waking, y.waking) == (1416, 1424)
    assert a.time - x.waking == b.time - y.waking == 584
    assert (x.before, x.after) == (y.before, y.after)
    assert len(a.mail) == len(b.mail) == len(set(a.mail.values())) == 338
    assert set(a.mail.values()) == set(b.mail.values())
    assert a.base == b.base
    for p in a.edits.keys() | b.edits.keys():
        assert a.edits.get(p, a.base[p[1]]) == b.edits.get(p, b.base[p[1]])
    # Match the seals by position at the cut. Does that same bijection
    # account for everyone Dido has *already* met, at each entrance?
    tags = {p: k for k, p in b.mail.items()}
    rename = {k: tags[p] for k, p in a.mail.items()}
    assert set(rename) == set(rename.values()) == set(b.mail)
    assert len(left) == len(right) == 147
    assert [tuple(rename[k] if k is not None else None for k in pair)
            for pair in left] == right
    first = next((4*i, u, v) for i, (u, v) in enumerate(zip(left, right)) if u != v)
    return Comparison(x, y, sum(k != v for k, v in rename.items()), first)


def survey():
    for site, keys in ((240, range(1, 501)), (120, range(5001, 5301))):
        ages = {check_wall(key, site) for key in keys}
        print("Wall at house", site, len(keys), "streets,", len(ages), "ages",
              min(ages), "to", max(ages), flush=True)
    print("98..101    age    Anna   wall   side street   early wait")
    for setting, phase in openings():
        r = listen(street(phase), 18000, keep=524, restore=True)
        anna, wall = r.dates()
        assert r.waking == anna == wall
        for early in (False, True):
            room = street(phase)
            side_street(room, early)
            replay = listen(room, 1940)
            assert len(room.mail) == 340 and replay.waking == r.waking
            delay = replay.before[5][0]
            if early:
                assert delay == 476
            else:
                assert replay.before[:6] == r.before[:6]
                side = anna_date(delay)
        print(f"  {setting}    {r.waking}   {anna}   {wall}      {side}           {delay}", flush=True)
    print("Change                      age    Anna   wall")
    for label, phase, changes in (
        ("before Anna", switches({20: 1-switches()[20]}), ()),
        ("one exchange", switches(), ((800, 100),)),
        ("three exchanges", switches(), ((800, 96), (800, 98), (2000, 96))),
    ):
        r = listen(street(phase), 18000, keep=524, restore=True, alterations=changes)
        print(f"{label:24}   {r.waking}   {r.dates()[0]}   {r.dates()[1]}", flush=True)


def repair(corner):
    """One unannounced exchange on the way out. Try the same one later."""
    shift = 4 if corner % 2 == 0 else -4
    for setting, phase in openings():
        r = listen(street(phase), 18000, keep=524, restore=True,
                   alterations=((800, corner),))
        anna, wall = r.dates()
        assert (anna - r.waking, wall - r.waking) == (shift, 2 * shift)
        assert corrected_date(anna, wall) == r.waking
        print(corner, setting, r.waking, anna, wall, corrected_date(anna, wall), flush=True)
    if corner == 100:
        late = listen(street(switches()), 18000, keep=524, restore=True,
                      alterations=((1450, corner),))
        assert (late.waking, *late.dates()) == (1416, 1416, 1424)
        print("Late exchange", late.waking, *late.dates(), corrected_date(*late.dates()))


def show_wager():
    x, y, names, first = wager()
    print("\nAsk the street twice")
    print("  Ages at waking", x.waking, y.waking, "Anna says", anna_date(x.before[5][0]))
    print("  At +584 the same renaming fits the past and the future.", names, "seals change.")
    print("  First difference with the launch list:", first)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="replay all sixteen in Room")
    parser.add_argument("--repair", type=int, choices=HIDDEN, help="try an extra exchange here")
    args = parser.parse_args()
    if args.repair is not None:
        repair(args.repair)
        return
    for seed in (314159, 759):
        rng = Random(seed)
        phase = switches({j: rng.randrange(2) for j in range(50, 220)})
        r = listen(street(phase), 2400, keep=524)
        print(seed, "age", r.waking, "Anna says", anna_date(r.before[5][0]), r.before[:6])
    x, y, names, first = wager()
    print("At +584, ages", x.waking, y.waking, "differing seals", names)
    print("Common record before filling the gap:", x.before)
    print("Common record after:", x.after)
    print("First difference with the launch list:", first)
    if args.check:
        survey()


if __name__ == "__main__":
    main()
