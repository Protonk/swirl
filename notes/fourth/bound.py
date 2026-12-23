"""Finite lower-bound check for the B34 offer listener.

Run from the Swirl root with `python3 notes/fourth/bound.py`.
The search enumerates every complete deterministic transition table with
one, two or three states. Each (state, mark) can issue an offer exactly
when it is never used at a forbidden moment.
"""

from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl import slips


MARKS = ("neither", "two", "three", "both")
MARK_INDEX = {mark: index for index, mark in enumerate(MARKS)}
QUIET = (11, 11)  # B34 is the right arm; 5 and 11 are congruent mod 6.


def mark_of(word):
    """The four marks on a completed call, in the listener's alphabet."""
    even = word % 2 == 0
    three = word % 3 == 0
    if even and three:
        return "both"
    if even:
        return "two"
    if three:
        return "three"
    return "neither"


def b34_offer_code(state):
    """Would the quiet join produce the 34 code, three-only divisibility?"""
    joined = slips.join(state, QUIET)
    two = joined[0] % 2 == 0 and joined[1] % 2 == 0
    three = joined[0] % 3 == 0 and joined[1] % 3 == 0
    return three and not two


def residue_trace():
    """Return one 24-step input/eligibility period from the actual B34 slip."""
    state = (8, 5)
    events = []
    state_after_24 = None
    for _ in range(48):
        after = slips.move(state)
        if after is None:
            raise AssertionError("B34 unexpectedly rested")
        completed_call = sum(state)
        events.append((mark_of(completed_call), b34_offer_code(after)))
        state = after
        if len(events) == 24:
            state_after_24 = state
    if (state_after_24[0] <= state_after_24[1] or
            tuple(v % 6 for v in state_after_24) != (8 % 6, 5 % 6)):
        raise AssertionError("B34 ordered residue pair did not return after 24 moves")
    if events[:24] != events[24:]:
        raise AssertionError("B34 marks and quiet-code eligibility are not 24-periodic")
    return tuple(events[:24])


def inspect_machine(transitions, nstates, events):
    """Check forbidden edge collisions and renewable safe offers on B34.

    After step 10 the environment repeats every 24 marks. The product of that
    phase with an n-state controller has at most 24*n states. We run until
    this product state repeats, so the recorded cycle is the whole future.
    """
    state = 0
    b4_edge = None
    forbidden_edges = set()
    records = []
    seen_product = {}
    step = 1
    cycle_start = None

    while True:
        if step >= 11:
            product_state = (state, (step - 1) % 24)
            if product_state in seen_product:
                cycle_start = seen_product[product_state]
                break
            seen_product[product_state] = step

        event = events[(step - 1) % 24]
        symbol, valid = event
        edge = (state, MARK_INDEX[symbol])
        if step == 4:
            b4_edge = edge
        elif step < 11 or not valid:
            forbidden_edges.add(edge)
        records.append((step, edge, valid))

        state = transitions[edge[0] * len(MARKS) + edge[1]]
        step += 1

    if b4_edge is None:
        raise AssertionError("the fourth call was not reached")
    if cycle_start is None:
        raise AssertionError("product cycle was not found")
    # Only valid edges on the eventual product cycle can renew an offer
    # indefinitely. A transient valid edge is not a renewable opportunity.
    valid_cycle_edges = {
        edge for at, edge, valid in records if at >= cycle_start and valid
    }
    b4_safe = b4_edge not in forbidden_edges
    renewable = any(edge not in forbidden_edges for edge in valid_cycle_edges)
    return b4_safe, renewable


def bound(nstates):
    events = residue_trace()
    examined = b4_safe = renewable = 0
    for transitions in product(range(nstates), repeat=nstates * len(MARKS)):
        safe_b4, can_renew = inspect_machine(transitions, nstates, events)
        examined += 1
        b4_safe += int(safe_b4)
        renewable += int(safe_b4 and can_renew)
    return examined, b4_safe, renewable


def four_states():
    """Start directly in the threes branch for the 34-only examination."""
    from notes.fourth.roam import RULES
    states = ['seekThree', 'sawThree', 'threeReady', 'turned']
    table = [entry for s in states for entry in RULES[s]]
    assert all(RULES[s][3][0] == ('seekThree' if s == 'turned' else 'turned')
               for s in states)
    assert [(i, offer) for i, (_, offer) in enumerate(table) if offer] == [(8, True)]
    transitions = [states.index(dest) for dest, _ in table]
    # Only (threeReady, blank) offers. Check that precise edge recurs.
    events = residue_trace()
    state = 0
    for step in range(1, 49):
        symbol, valid = events[(step-1) % 24]
        edge = 4 * state + MARK_INDEX[symbol]
        assert table[edge][1] == (step in (4, 28))
        assert not table[edge][1] or valid
        state = transitions[edge]
        if step == 24:
            after = state
    assert state == after
    return inspect_machine(transitions, 4, events)


def main():
    for nstates in (1, 2, 3):
        examined, safe_b4, renewable = bound(nstates)
        print(f"States {nstates}, transition tables {examined}, "
              f"safe first offers {safe_b4}, renewable candidates {renewable}")
        if renewable:
            raise SystemExit("small renewable controller found; inspect result")
    assert four_states() == (True, True)
    print("The four-state threes branch passes.")


if __name__ == "__main__":
    main()
