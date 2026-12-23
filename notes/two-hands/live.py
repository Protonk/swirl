"""Local receipt custody for the two-hand experiment.

Run from root: python3 notes/two-hands/live.py
"""
from dataclasses import dataclass, replace
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl import dido, slips
from notes.appointment.three import held

P = (34, 21)
TAGS = ((60, 6), (12, 6))
ARRIVALS = ((30, 55), (51, 89))


@dataclass(frozen=True)
class Receipt:
    mark: bool
    successor: tuple = None


@dataclass(frozen=True)
class Hand:
    slip: tuple = None
    remaining: int = 2
    pending: tuple = ()


def prepare(origin, tag):
    """Dealer pays tag with P, then joins arrival before the first move.

    This is an installed precedence, not an outcome of free local joins.
    """
    arrival = ARRIVALS[origin]
    assert held(P) and held(tag) and held(arrival)
    payment = slips.join(P, tag)
    assert held(payment)
    return Hand(slips.join(arrival, payment))


def produce(hand, *, interlocked=True):
    """An actual move lodges the successor with its waiting receipt.

    By default the hand has no free slip until contact returns it.
    The hand owns two commissioned receipt places. In the unlocked
    control the successor stays free and only the mark waits.
    """
    if not hand.remaining or hand.slip is None or held(hand.slip):
        return None
    successor = slips.move(hand.slip)
    if successor is None:
        return None
    a, b = hand.slip
    assert successor == slips.join(hand.slip, (b, 0) if a < b else (0, a))
    receipt = Receipt(bool(sum(hand.slip) % 2), successor if interlocked else None)
    return Hand(None if interlocked else successor, hand.remaining - 1, hand.pending + (receipt,))


def contact(hand, index=0, *, interlocked=True):
    """Take one existing receipt. No copy remains in the hand.

    With an interlock, the waiting receipt blocks the next move until
    this event. The reader gets just its parity, not the index.
    """
    if not 0 <= index < len(hand.pending) or (interlocked and index):
        return None
    receipt = hand.pending[index]
    successor = receipt.successor if receipt.successor is not None else hand.slip
    assert (hand.slip is None) == (receipt.successor is not None)
    return (receipt.mark,
            replace(hand, slip=successor, pending=hand.pending[:index] + hand.pending[index+1:]))


def further_work(hand):
    """After the two commissioned receipts leave, work may continue.

    These moves are outside the two-receipt agreement and send no mark.
    """
    if hand.remaining or hand.pending or hand.slip is None or held(hand.slip):
        return None
    successor = slips.move(hand.slip)
    return replace(hand, slip=successor) if successor is not None else None


def actions(hands, *, interlocked=True):
    """Investigator chooses any enabled local operation."""
    for i, hand in enumerate(hands):
        next_hand = produce(hand, interlocked=interlocked)
        if next_hand is not None:
            yield hands[:i] + (next_hand,) + hands[i+1:], None
        for j in range(len(hand.pending)):
            result = contact(hand, j, interlocked=interlocked)
            if result is not None:
                mark, next_hand = result
                yield hands[:i] + (next_hand,) + hands[i+1:], mark


def survey(origins, *, interlocked=True, reader_ordered=True):
    """All enabled histories, with investigator truth separate from Dido."""
    start = tuple(prepare(origin, tag) for origin, tag in zip(origins, TAGS))
    truth = tuple(map(bool, origins))
    completed, early, faulty = set(), set(), set()
    edges = 0

    @lru_cache(None)
    def visit(hands, memory, candidates, record):
        nonlocal edges
        if truth not in candidates:
            faulty.add(record)
        if len(candidates) == 1 and len(record) < 4:
            early.add(record)
        after = tuple(actions(hands, interlocked=interlocked))
        edges += len(after)
        if not after:
            assert all(not h.remaining and not h.pending for h in hands)
            assert memory[0] == 4
            if interlocked or not reader_ordered:
                assert candidates == (truth,)
            completed.add(record)
            return 1
        runs = 0
        for next_hands, mark in after:
            if mark is None:
                runs += visit(next_hands, memory, candidates, record)
            else:
                new_memory, new_candidates = dido.four_marks(memory, mark, ordered=reader_ordered)
                runs += visit(next_hands, new_memory, new_candidates, record + (int(mark),))
        return runs

    runs = visit(start, (0, 0, None), tuple(product((False, True), repeat=2)), ())
    return dict(cuts=visit.cache_info().currsize, edges=edges, runs=runs,
                completed=completed, early=early, faulty=faulty)


def replay_counter():
    """An unauthorized copy can replace a delayed genuine mark."""
    genuine = (1, 0, 0, 0)
    assert genuine in survey((1, 0))['completed']
    copied = genuine[:1] + genuine
    assert copied[4:] == (0,)
    memory, candidates = (0, 0, None), ()
    for bit in copied[:4]:
        memory, candidates = dido.four_marks(memory, bool(bit))
    return candidates


def main():
    for origins in product((0, 1), repeat=2):
        result = survey(origins)
        assert not result['faulty']
        print(origins, result)
    overtaken = survey((1, 0), interlocked=False)
    assert (0, 0, 0) in overtaken['faulty']
    assert (0, 0, 0, 1) in overtaken['completed']
    print('No interlock JE:', overtaken)
    assert replay_counter() == ((False, True),)
    print('Duplicated 1 on JE gives receiver EJ, one genuine zero still due.')
    h = prepare(0, TAGS[0])
    for _ in range(2):
        h = produce(h)
        _, h = contact(h)
    assert h.slip == (330, 206)
    continued = further_work(h)
    assert continued.slip == (330, 536)
    print('Actual completed E hand continues:', h.slip, '->', continued.slip)


if __name__ == '__main__':
    main()
