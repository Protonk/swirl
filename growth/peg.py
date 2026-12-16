"""Eve carries the calendar. From the Swirl root run python3 -m growth.peg."""

from fractions import Fraction as Q
from itertools import islice
from math import gcd
from typing import NamedTuple

from swirl.dido import PegMail, pegs_bracket
from .returns import DIDO, MOVED, visitors


BETWEEN = Q(7001, 4000)


def _rim(x):
    """Reduce a positive ratio modulo whole laps, exactly."""
    if x <= 0:
        raise ValueError("a rim label must be positive")
    n, d = x.numerator, x.denominator
    shift = n.bit_length() - d.bit_length()
    if shift >= 0:
        d <<= shift
    else:
        n <<= -shift
    return Q(n if n >= d else 2*n, d)


def reunion(start, count):
    """Leave together. A negative count grants the backwards rehearsal."""
    step = Q(3, 2) if count >= 0 else Q(4, 3)
    return _rim(start * step**abs(count))


def repeat_interval(door):
    """The companion walks from reunion two to the door and repeats that walk.

    The referee models equal times at the companion's unchanged speed as
    equal spatial ratios. The traveller needs a way to copy one duration.
    """
    second = reunion(door, 2)
    remaining = _rim(second / door)  # along the companion's direction
    return _rim(door / remaining)


def survey(door, peg, near):
    """Leave a flag two forward meetings beyond each peg. Walk from the door."""
    flags = [(peg, "peg"), (near, "near"), (reunion(peg, 2), "peg return"),
             (reunion(near, 2), "near return")]
    if len({x for x, _ in flags} | {door}) != 5:
        raise ValueError("the survey needs four separate flags off the door")
    return tuple(label for x, label in sorted(flags, key=lambda f: (f[0] < door, f[0])))


def contacts(door, peg, near=None):
    """Merge encounters on Eve's unrolled journey, after launch.

    Exponentiate distances. Meetings are at (3/2)^n, landmark z on
    lap i at z*2^i. Compare on a common integer scale. The shift counts
    meetings plus whole laps. The launch has already set Eve's bit.
    """
    places = [(door, "door"), (peg, "peg")]
    if near is not None:
        places.append((near, "near"))
    labels = {x for x, _ in places}
    if len(labels) != len(places) or not all(1 < x < 2 for x in labels):
        raise ValueError("use distinct landmarks strictly between 1 and 2")
    scale = 1
    for x, _ in places:
        scale *= x.denominator // gcd(scale, x.denominator)
    marks = [(x.numerator * (scale // x.denominator), event) for x, event in sorted(places)]
    meeting = scale
    shift = index = 0
    while True:
        meeting *= 3
        shift += 1
        while True:
            position, event = marks[index]
            crossing = position << shift
            if crossing > meeting:
                break
            if crossing == meeting:
                raise ValueError("a meeting at a landmark needs a tie rule")
            yield event
            index += 1
            if index == len(marks):
                shift += 1
                index = 0
        yield "meeting"


def decisions(door, peg, near=None):
    """Yield Eve's decision immediately. Score a companion visit as None."""
    if near is not None and not pegs_bracket(survey(door, peg, near)):
        raise ValueError("these pegs did not pass the survey")
    eve = PegMail()
    called = False
    for event in contacts(door, peg, near):
        answer = eve.contact(event)
        if answer is not None:
            called = True
            yield answer
        elif event == "meeting":
            if not called:
                yield None
            called = False


class Stop(NamedTuple):
    visit: int
    answer: str
    owed: str


def _exceptions(door, peg, horizon, near):
    """Only the scorer looks ahead. Continuing assumes each request was answered."""
    calls = visitors(door)
    current = next(calls)
    for i, answer in enumerate(islice(decisions(door, peg, near), horizon), 1):
        if current != (answer is not None):
            raise ArithmeticError("journey and door calendar disagree")
        current = next(calls)  # after Eve has committed
        owed = "keep" if current else "post"
        if answer is not None and answer != owed:
            yield Stop(i, answer, owed)


def first_stop(door, peg, horizon, near=None):
    """Stop at the first error or request for help."""
    return next(_exceptions(door, peg, horizon, near), None)


def requests(door, peg, near, horizon):
    """Count demands on a helper. Check every definite answer along the way."""
    count = 0
    for stop in _exceptions(door, peg, horizon, near):
        if stop.answer != "ask":
            raise ArithmeticError(f"wrong definite answer at visit {stop.visit}")
        count += 1
    return count


def first_fit(door, horizon, limit):
    """Referee's search over forward reunions 1..limit on a tie-free deal."""
    peg = door
    for k in range(1, limit+1):
        peg = reunion(peg, 1)
        if first_stop(door, peg, horizon) is None:
            return k
    return None


def eve_record(door, visit, peg, near=None):
    """Referee's copy of Eve's contacts, ending as she reaches the door."""
    if visit < 1:
        raise ValueError("visits start at one")
    tape = []
    for event in contacts(door, peg, near):
        tape.append(event)
        if event == "door" and visit == 1:
            return tuple(tape)
        if event == "meeting":
            visit -= 1
            if visit == 0:
                raise ValueError("the companion called on that visit")


def show_peg():
    print("\nEve carries the calendar")
    for door in (DIDO, MOVED):
        peg = repeat_interval(door)
        assert peg == reunion(door, -2) and reunion(peg, 2) == door
        assert first_stop(door, peg, 1000) is None
        answer = next(islice(decisions(door, peg), 596, None))
        print(f"  Door {door}   peg {peg}   visit 597:", answer)
    print("  Door          first error with 663    first warning with 304 and 663")
    for door in (DIDO, BETWEEN, MOVED):
        far, near = reunion(door, 304), reunion(door, 663)
        mistake = first_stop(door, near, 15000)
        warning = first_stop(door, far, 15000, near)
        print(f"  {str(door):<13} {mistake.visit:5} {mistake.answer:<18}",
              f"{warning.visit:5} {warning.answer} (owed {warning.owed})")
    a, b = [eve_record(z, 597, reunion(z, 304), reunion(z, 663))
            for z in (BETWEEN, MOVED)]
    assert a == b
    print(f"  Last two doors: all {len(a)} contacts agree up to the request.")


if __name__ == "__main__":
    show_peg()
    print("  First forward peg good through the named visit")
    for n in (596, 597):
        print(f"  {n} at the two original doors:",
              *(first_fit(d, n, 663) for d in (DIDO, MOVED)))
    print("  Requests through visit 100000 in the order above, each supplied")
    for k in (304, 15599):
        print(f"  {k:5} and 663:",
              *(requests(d, reunion(d, k), reunion(d, 663), 100000)
                for d in (DIDO, BETWEEN, MOVED)))
