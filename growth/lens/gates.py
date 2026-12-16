"""Book a visit to each of the two disputed junctions. Fork before intervening."""

from copy import deepcopy
from typing import NamedTuple, Optional

from swirl.dido import exit_forecast
from ..post import PORTS
from .passages import CALIBRATE, LEADER, PERIOD, RIDER, Readers, checkpoint, direct, run, table


# In each trial we pay for one introduction in the next town one knock
# after 359 passes. Both roads reach the disputed junction three knocks later.
ROADS = {665: 211, 648: 577}


class Change(NamedTuple):
    exits: tuple        # (relative address, new road)
    added: tuple        # occupancy differences, ignoring names
    missing: tuple


class Trial(NamedTuple):
    wake: int
    port: Optional[int]
    appointments: tuple        # (elapsed since waking, delay or silence)
    exits: tuple               # direct road at the chosen input at T, T+4, T+78
    other: bool                # independent check of what happened at T+4
    forecast: int
    first_change: Optional[int]   # knock since T, among all original letters
    pair_change: Optional[int]    # same, restricting to the two travellers
    diverted: tuple               # seals at the first change
    changes: tuple                # whole-post differences at 4, 5 and 11


def differences(room, baseline, town):
    """Compare against the untouched run, relative to the booked town."""
    def relative(address):
        sheet, slot = address
        return tuple(a-b for a, b in zip(sheet, town)) + (slot,)

    # Outside the two finite edit tables the release roads agree.
    changed = []
    for a in room.edits.keys() | baseline.edits.keys():
        road = room.edits.get(a, room.base[a[1]])
        if road != baseline.edits.get(a, baseline.base[a[1]]):
            changed.append((relative(a), road))
    new, old = set(room.mail.values()), set(baseline.mail.values())
    assert len(new) == len(room.mail) and len(old) == len(baseline.mail)
    return Change(tuple(sorted(changed)), tuple(sorted(map(relative, new-old))),
                  tuple(sorted(map(relative, old-new))))


def visit(start, tape, passage, port):
    """Replay 91 knocks beyond the passage. Compare with untouched traffic."""
    room = deepcopy(start)
    readers = Readers()
    calls, exits, changes = [], [], []
    diverted = ()
    first = pair = None
    wake = passage + 67
    while room.time <= passage + 91:
        age = room.time - passage
        if age == 0:
            town, slot = room.mail[LEADER]
            assert slot == 668
            baseline = deepcopy(room)
        if age == 1 and port is not None:
            x, y, z = town
            launch = ((x+1, y, z), ROADS[port])
            assert launch not in room.mail.values() and 385 not in room.mail
            room.mail[385] = launch
        if age >= 0:
            if first is None:
                diverted = tuple(k for k, a in baseline.mail.items() if room.mail[k] != a)
                if diverted:
                    first = age
            if pair is None and any(room.mail[k] != baseline.mail[k] for k in (LEADER, RIDER)):
                pair = age
            if age == 4 and port is not None:
                assert room.mail[385] == (town, port)
            if age in (0, 4, 78):
                exits.append(direct(room, town, slot if port is None else port))
            if age in (4, 5, 11):
                changes.append(differences(room, baseline, town))
            baseline.step()

        report = readers.observe(room)
        if room.time >= wake and room.mail[RIDER][1] < PORTS * room.n**3:
            calls.append((room.time-wake, report.delay if report else None))
        if age == 78:
            assert report.address == (town, slot) and report.decided == passage + 4
            other = report.other
            heard = [delay for _, delay in calls]
            forecast, = exit_forecast(tape, heard, direct=exits[-1],
                                      spare=port is not None)
        room.step()
    return Trial(wake, port, tuple(calls), tuple(exits), other, forecast, first, pair,
                 diverted, tuple(changes))


def trials(start):
    tape = table(run(deepcopy(start), CALIBRATE + PERIOD))
    for passage in (4241, 4267):
        for port in (None, *ROADS):
            yield visit(start, tape, passage, port)


def show_gates():
    print("\nRead one exit before the ninth departure. Keep the old forecast rule.")
    print("  wake   input  road      forecast   following calls    first change   pair")
    for t in trials(checkpoint()):
        road = "direct" if t.exits[-1] else "wait"
        calls = " ".join("-" if d is None else str(d) for _, d in t.appointments[9:14])
        print(f"  {t.wake}   {t.port or 668}    {road:6}    {t.forecast:4}       {calls:17}"
              f"  {t.first_change or '-':>3}          {t.pair_change or '-':>3}")
