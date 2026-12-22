"""A shared-seat counterexperiment using only ordinary Swirl tables.

Prediction before running: with one shared 33 seat, whichever of the two
opposite 33 visitors arrives first will consume its helper. Since their
retained entries differ, pairing that release with the 34 release should
produce different calls from the common 179 table, despite identical stock.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl.slips import move
from swirl.tables import arrive


def prepared_tables():
    """One shared seat at each address, plus the common quiet 179 table."""
    tables = {33: None, 34: None, 179: None}
    at_33 = arrive((27, 6), tables)   # helper arrives at 33 as (27, 33)
    at_34 = arrive((22, 12), tables)  # helper arrives at 34 as (22, 34)
    assert at_33 == () and at_34 == ()
    return tables


def local_arrival(slip, address, tables):
    """Advance through the third call, noting whether this visitor used a seat."""
    calls = []
    current = slip
    for _ in range(3):
        calls.append(sum(current))
        had_seat = address in tables
        released = arrive(current, tables)
        if had_seat and address not in tables:
            assert len(released) == 1
            return calls, released[0], True
        assert len(released) == 1
        current = released[0]
    return calls, current, False


def reach_179(released, tables):
    """Make the next ordinary move; the common seat accepts the arrival."""
    moved = move(released)
    assert moved is not None and max(moved) == 179
    result = arrive(released, tables)
    assert result == ()
    return True


def case(first_33):
    """Run the same three visitors, changing only who consumes seat 33 first."""
    tables = prepared_tables()
    visitors = {"A": (7, 6), "B": (6, 7), "C": (8, 5)}
    order = (first_33, "B" if first_33 == "A" else "A", "C")
    released = {}
    local_calls = {}
    used_seat = {}
    for name in order:
        address = 34 if name == "C" else 33
        local_calls[name], released[name], used_seat[name] = local_arrival(
            visitors[name], address, tables)

    assert used_seat[first_33] is True
    assert used_seat["B" if first_33 == "A" else "A"] is False
    assert used_seat["C"] is True
    assert local_calls["A"] == local_calls["B"] == [13, 20, 33]
    assert local_calls["C"] == [13, 21, 34]

    # The unassisted 33 visitor is not needed for the cue. The two released
    # guests from the consumed 33 and 34 seats are exactly the common-table pair.
    reached = reach_179(released[first_33], tables)
    assert reached
    common_release = arrive(released["C"], tables)
    assert len(common_release) == 1
    out = common_release[0]
    cue = sum(out)
    assert move(out) is not None
    return {
        "winner": first_33,
        "released": released,
        "private_calls": local_calls,
        "common_release": out,
        "cue": cue,
    }


def three_guest_case(order):
    """Race three anonymous arrivals through one plain 179 table.

    `order` is the actual arrival order, not information given to the reader.
    After the table is spent, its remaining guest takes one ordinary move on
    the now-free wire and is retained as an independent continuation.
    """
    guests = {
        "A": (80, 99),
        "A-reversed": (93, 86),
        "B": (77, 102),
    }
    tables = {179: None}
    table_release = None
    continuations = {}
    arrivals = []

    for name in order:
        arriving = move(guests[name])
        assert arriving is not None and max(arriving) == 179
        was_open = 179 in tables
        prior = tables.get(179)
        made = arrive(guests[name], tables)
        arrivals.append((max(arriving), name))
        if was_open and prior is not None and 179 not in tables:
            assert len(made) == 1
            table_release = made[0]
        elif not was_open:
            assert len(made) == 1
            free_state = made[0]
            next_call = sum(free_state)
            next_state = arrive(free_state, tables)
            assert len(next_state) == 1
            continuations[name] = (next_call, next_state[0])
        else:
            assert made == ()

    assert table_release is not None
    cue = sum(table_release)
    moved_release = arrive(table_release, tables)
    assert len(moved_release) == 1
    return {
        "arrival_order": order,
        "arrivals": arrivals,
        "release": table_release,
        "cue": cue,
        "parity": cue % 2,
        "continuations": continuations,
    }


if __name__ == "__main__":
    a_first = case("A")
    b_first = case("B")
    assert a_first["released"]["A"] == (80, 99)
    assert a_first["released"]["B"] == (33, 20)
    assert a_first["released"]["C"] == (77, 102)
    assert a_first["common_release"] == (537, 380)
    assert a_first["cue"] == 917

    assert b_first["released"]["B"] == (93, 86)
    assert b_first["released"]["A"] == (20, 33)
    assert b_first["released"]["C"] == (77, 102)
    assert b_first["common_release"] == (451, 460)
    assert b_first["cue"] == 911

    print("A first: common release", a_first["common_release"],
          "audible cue", a_first["cue"])
    print("B first: common release", b_first["common_release"],
          "audible cue", b_first["cue"])

    # Same three real arrivals and the same plain table; only event order differs.
    reverse_pair = three_guest_case(("A", "A-reversed", "B"))
    mixed_pair = three_guest_case(("A", "B", "A-reversed"))
    assert reverse_pair["release"] == (451, 457)
    assert reverse_pair["cue"] == 908 and reverse_pair["parity"] == 0
    assert reverse_pair["continuations"]["B"][0] == 281
    assert mixed_pair["release"] == (537, 380)
    assert mixed_pair["cue"] == 917 and mixed_pair["parity"] == 1
    assert mixed_pair["continuations"]["A-reversed"][0] == 272
    print("A with A-reversed first: release", reverse_pair["release"],
          "cue", reverse_pair["cue"], "third continues at",
          reverse_pair["continuations"]["B"][0])
    print("A with B first: release", mixed_pair["release"],
          "cue", mixed_pair["cue"], "third continues at",
          mixed_pair["continuations"]["A-reversed"][0])
