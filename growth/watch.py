"""Can two letters repeat an interval? Run python3 -m growth.watch."""

from collections import Counter
from fractions import Fraction as Q
from math import prod
from typing import NamedTuple, Optional

from swirl.dido import WatchHand
from .peg import Stop, _rim, first_stop, reunion
from .post import PORTS
from .returns import DIDO
from .turn import Pond


# Durations are logs. Multiplication joins them and 1 is no time at all.
PULSE = Q(101, 100)
DELAY = Q(10001, 10000)
MODES = ("live", "fresh", "undo")
PENNIES = (None, "company", "home")


def uneven(place):
    """The hand drives the whole pond. Wait at phase j for j+1 pulses."""
    _, phase = place
    return PULSE**(phase+1)


def delayed(place):
    """A little longer at the start of road 3, on either stroke."""
    return uneven(place) * (DELAY if place == (2, 0) else 1)


class Reading(NamedTuple):
    """Referee's record. Paths include the starting and stopping slots."""
    outward: tuple
    partial: Q
    reply: tuple
    contacts: int
    outcome: str
    duration: Optional[Q]


def _company(pond, slot):
    house = pond.house(slot)
    return house is not None and all(pond.letters[house*PORTS:house*PORTS+2])


def _move(pond, hand, seal, home, reverse=False):
    """Count arrivals. In reverse, remove that contribution before leaving."""
    if reverse:
        slot = pond.letters.index(seal)
        hand.cross(company=_company(pond, slot), home=slot == home)
    pond.step(reverse=reverse)
    slot = pond.letters.index(seal)
    if not reverse:
        hand.cross(company=_company(pond, slot), home=slot == home)
    return slot


def _charge(rate, place):
    cost = rate(place)
    if not isinstance(cost, (int, Q)) or cost <= 1:
        raise ValueError("each dwell needs a rational factor greater than one")
    return cost


def _wind(pond, hand, seal, span, rate):
    """The referee delivers the door signal. At a tie, move before stopping."""
    if not isinstance(span, (int, Q)) or span < 1 or seal not in range(1, 8):
        raise ValueError("use a rational span factor >= 1 and a seal from 1 to 7")
    home = slot = pond.letters.index(seal)
    outward = [pond.place[slot]]
    partial = Q(span)
    while True:
        cost = _charge(rate, pond.place[slot])
        if partial < cost:
            return home, tuple(outward), partial
        partial /= cost
        slot = _move(pond, hand, seal, home)
        outward.append(pond.place[slot])


def run(span, mode, *, crossed=True, seal=4, penny=None, retain=True,
        rate=uneven, limit=8192):
    """Apply the door signal after the given span. No deadline reaches the hand.

    The post moves at the end of each dwell. A partial dwell leaves the
    discrete state untouched. The brake can keep the point inside that
    dwell, or clear it and keep only the slot. The limit is for the referee.
    """
    if mode not in MODES or limit < 0:
        raise ValueError("choose live, fresh or undo and a nonnegative limit")
    pond = Pond(crossed)
    hand = WatchHand(penny)
    home, outward, partial = _wind(pond, hand, seal, span, rate)
    slot = pond.letters.index(seal)
    target, face = slot, hand.face
    reverse = mode == "undo"
    if reverse:
        # The second seal takes over the first seal's place and penny.
        target, face = home, WatchHand(penny).face
    else:
        if mode == "fresh":
            pond = Pond(crossed)
        else:
            # Park the first letter outside the traffic. The spare uses its
            # number. No other letter may be displaced to make room for it.
            pond.letters[slot] = 0
            if pond.letters[home]:
                return Reading(outward, partial, (), 0, "occupied", None)
            pond.letters[home] = seal
        slot, hand = home, WatchHand(penny)

    # In reverse unwind the unfinished wait first. Going forward, encounter
    # its mark during a visit to the target. The referee prices it once.
    residue = partial if retain else Q(1)
    opening = pond.frame(), hand.face
    reply = [pond.place[slot]]
    hits = 0
    for i in range(limit+1):
        if slot == target:
            hits += 1
            if hand.accepts(face):
                paid = Counter(reply[1:] if reverse else reply[:-1])
                duration = residue * prod(_charge(rate, p)**n for p, n in paid.items())
                return Reading(outward, partial, tuple(reply), hits, "ring", duration)
        # A repeated named state proves silence. A cutoff only ends the test.
        if i and (pond.frame(), hand.face) == opening:
            return Reading(outward, partial, tuple(reply), hits, "cycle", None)
        if i == limit:
            return Reading(outward, partial, tuple(reply), hits, "limit", None)
        slot = _move(pond, hand, seal, home, reverse)
        reply.append(pond.place[slot])


class Match(NamedTuple):
    """A coincidence. Only the referee sees the knock counts and duration."""
    leading: int
    pursuing: int
    place: tuple
    faces: tuple
    duration: Q


class Chase(NamedTuple):
    matches: tuple

    @property
    def duration(self):
        return self.matches[-1].duration


def chase(span, *, crossed=True, seal=4, penny=None, rate=uneven):
    """Leave the first hand running. Release an identical copy at twice the rate.

    Compare the hands at equal progress within the same slot. The referee
    merges the two event streams. At worst they agree when they have run
    for the same internal time, so no cutoff or stored finish is needed.
    """
    slow, fast = Pond(crossed), Pond(crossed)
    left, right = WatchHand(penny), WatchHand(penny)
    home, outward, partial = _wind(slow, left, seal, span, rate)
    i, j = len(outward)-1, 0
    x = slow.letters.index(seal)
    y = home
    # At elapsed factor z from the door, local progress is z/a and z²/b.
    a, b = 1/partial, Q(1)
    matches = []
    while True:
        end = a * _charge(rate, slow.place[x])
        fast_end = b * _charge(rate, fast.place[y])
        if x == y:
            z = b/a
            if a <= z < end and b <= z*z < fast_end:
                matches.append(Match(i, j, slow.place[x], (left.face, right.face), z))
                if left.accepts(right.face):
                    return Chase(tuple(matches))
        # A shared boundary belongs to the two new slots.
        if end*end <= fast_end:
            a = end
            x = _move(slow, left, seal, home)
            i += 1
        if fast_end <= end*end:
            b = fast_end
            y = _move(fast, right, seal, home)
            j += 1


class Planting(NamedTuple):
    peg: Q
    verified: bool
    mistake: Optional[Stop]


def plant(door, reading, *, wait=Q(1), drive="time", horizon=15000):
    """The companion pauses at the door before resuming the ordinary pace."""
    if drive not in ("time", "travel") or not isinstance(wait, (int, Q)) or wait < 1:
        raise ValueError("choose time or travel and a rational wait factor >= 1")
    if reading.duration is None:
        return None
    distance = reading.duration
    if drive == "time":
        distance = max(Q(1), distance / wait)
    peg = _rim(door / distance)
    verified = reunion(peg, 2) == door
    # A peg at the door has failed the placement test before play begins.
    mistake = None if peg == door else first_stop(door, peg, horizon)
    return Planting(peg, verified, mistake)


def rehearsal(mode, *, door=DIDO, **options):
    """Time the companion's finish of the lap from reunion two to the door."""
    span = _rim(reunion(door, 2) / door)
    if mode == "chase":
        return chase(span, **options)
    return run(span, mode, **options)


def census(mode, penny):
    """Price the interval itself over both openings and all seven hands."""
    span = _rim(reunion(DIDO, 2) / DIDO)
    counts = Counter()
    for crossed in (False, True):
        for seal in range(1, 8):
            r = rehearsal(mode, crossed=crossed, seal=seal, penny=penny)
            if r.duration is None:
                counts[r.outcome] += 1
            else:
                counts["exact" if r.duration == span else "wrong"] += 1
    return counts


def verdict(planting):
    if planting is None:
        return "no peg"
    if planting.verified:
        return "verified"
    if planting.mistake is None:
        return "failed placement"
    return f"{planting.mistake.answer} at {planting.mistake.visit}"


def show_watch():
    print("\nTwo letters for a watch. Road 4, through at house 3.")
    print("  reply  penny     knocks  contacts  result       peg at 7/4")
    for penny in PENNIES:
        for mode in MODES:
            r = rehearsal(mode, penny=penny)
            print(f"  {mode:6} {str(penny):7} {len(r.reply)-1:8} {r.contacts:9}"
                  f"  {r.outcome:11}  {verdict(plant(DIDO, r))}")
        c = rehearsal("chase", penny=penny)
        pairs = [(m.leading, m.pursuing) for m in c.matches]
        print(f"  chase  {str(penny):7}  {pairs!s:28} {verdict(plant(DIDO, c))}")
    print("  Live without the unfinished wait:",
          verdict(plant(DIDO, rehearsal("live", retain=False))))
    print("  Road delay    companion wait    time             travel")
    for rate in (uneven, delayed):
        r = rehearsal("live", rate=rate)
        for wait in (Q(1), DELAY):
            a, b = [verdict(plant(DIDO, r, wait=wait, drive=d)) for d in ("time", "travel")]
            print(f"  {str(rate == delayed):13} {str(wait > 1):17} {a:16} {b}")


if __name__ == "__main__":
    show_watch()
    print("  Interval census over 14 openings per row")
    for mode in MODES + ("chase",):
        for penny in PENNIES:
            print(f"  {mode:6} penny {str(penny):7}", dict(census(mode, penny)))
