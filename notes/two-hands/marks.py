"""Replay a paid address for two locally paired reports, using held joins.

The investigator keeps the arrivals and actual slips. The marks alone
are the return record. The one-copy shared-pool control has less stock;
it is a separate installation, not a change of schedule on reserved stock.
"""
from collections import defaultdict
from itertools import combinations, permutations, product
from pathlib import Path
import sys
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl.slips import join, move
from notes.appointment.three import actions, held

ARRIVALS = {"A": (21, 34), "E": (30, 55), "J": (51, 89)}
RESERVES = {"P": (34, 21), "Q": (55, 30)}
TAGS = ((9, 3), (12, 6))  # odd and even, assigned to separate hands


def attach(a, b):
    result = join(a, b)
    if not any(after == (result,) for after, _ in actions((a, b), False)):
        raise ValueError("ineligible held join")
    return result


def step(s):
    after = move(s)
    if held(s) or after is None:
        raise ValueError("no ordinary move")
    return after


def intake(origin):
    return max(ARRIVALS[origin]) % 2


def payment_names(origin):
    return ("P",) if intake(origin) else ("P", "Q")


def paid_hand(origin, tag, names=None):
    names = payment_names(origin) if names is None else names
    payment = RESERVES[names[0]]
    for name in names[1:]:
        payment = attach(payment, RESERVES[name])
    payment = attach(payment, tag)
    return attach(ARRIVALS[origin], payment)


class Trial(NamedTuple):
    hand: tuple
    words: tuple
    marks: tuple
    after_first: tuple
    after_second: tuple


def trial(origin, tag):
    hand = paid_hand(origin, tag)
    after_first = step(hand)
    after_second = step(after_first)
    words = (sum(hand), sum(after_first))
    marks = (max(after_first) % 2, max(after_second) % 2)
    assert marks == tuple(word % 2 for word in words)
    return Trial(hand, words, marks, after_first, after_second)


def public_front(origins):
    # The payer keeps the receipt associated with the material it sends.
    # Neither the hidden incoming total nor the paid hand is revealed.
    return tuple((tag, intake(origin), payment_names(origin))
                 for origin, tag in zip(origins, TAGS))


def material(origins):
    prepared = 2 * sum(map(sum, RESERVES.values())) + sum(map(sum, TAGS))
    spent = sum(sum(RESERVES[name]) for origin in origins
                for name in payment_names(origin)) + sum(map(sum, TAGS))
    return prepared, spent, prepared - spent


def paired_record(origins, order, records):
    return public_front(origins), tuple(records[i] for i in order)


def shuffles(records):
    for positions in combinations(range(4), 2):
        slots = set(positions)
        odd, even = iter(records[0]), iter(records[1])
        yield tuple(next(odd if i in slots else even) for i in range(4))


def receipts():
    # All 9 ordered pairs of origins, both possible orders of two
    # locally paired packets, then all 6 order-preserving interleavings
    # of the four individual marks for each pair.
    paired = defaultdict(set)
    pre_paired = defaultdict(set)
    mailbox = defaultdict(set)
    pre_mailbox = defaultdict(set)
    for origins in product(ARRIVALS, repeat=2):
        rows = [trial(origin, tag) for origin, tag in zip(origins, TAGS)]
        marks = [row.marks for row in rows]
        # An alternative placement of the parity reader, before the
        # promised move and once after it. No second move is used.
        pre = [(max(row.hand) % 2, row.marks[0]) for row in rows]
        for order in permutations((0, 1)):
            paired[paired_record(origins, order, marks)].add(origins)
            pre_paired[paired_record(origins, order, pre)].add(origins)
        for tape in shuffles(marks):
            mailbox[public_front(origins), tape].add(origins)
        for tape in shuffles(pre):
            pre_mailbox[public_front(origins), tape].add(origins)

    assert len(paired) == len(pre_paired) == 18
    assert all(len(origins) == 1 for origins in paired.values())
    assert all(len(origins) == 1 for origins in pre_paired.values())
    collision = mailbox[public_front(("E", "E")), (0, 1, 0, 0)]
    assert {("E", "E"), ("J", "E")} <= collision
    assert material(("E", "E")) == material(("J", "E")) == (310, 140, 170)
    print("Both local-packet arrangements: 18 histories, all identified.")
    print("Merged marks: 54 histories per arrangement.")
    for name, records in (("two moves", mailbox), ("pre-move reading", pre_mailbox)):
        ambiguous = [origins for origins in records.values() if len(origins) > 1]
        one_each = [origins & {("E", "J"), ("J", "E")} for origins in records.values()]
        print(name, "records", len(records), "ambiguous", len(ambiguous),
              "given one E and one J: 12 histories,", sum(bool(x) for x in one_each),
              "records,", sum(len(x) > 1 for x in one_each), "ambiguous")
    assert all(len(origins & {("E", "J"), ("J", "E")}) <= 1
               for origins in mailbox.values())
    assert any(len(origins & {("E", "J"), ("J", "E")}) > 1
               for origins in pre_mailbox.values())
    print("Full public front", public_front(("E", "E")))
    print("Mailbox 0100 permits", sorted(collision), "material", material(("E", "E")))
    for origins in (("E", "E"), ("J", "E")):
        print("Covered deliveries", origins, "incoming stock",
              sum(sum(ARRIVALS[name]) for name in origins), "after two moves",
              tuple(trial(name, tag).after_second for name, tag in zip(origins, TAGS)))


def shared_control():
    # One copy of P and Q. The original policy always wants P, so a
    # second hand cannot execute that policy after the first spends it.
    complete = 0
    control_complete = 0
    for origins in product(ARRIVALS, repeat=2):
        for order in permutations((0, 1)):
            available = set(RESERVES)
            finished = 0
            for i in order:
                names = payment_names(origins[i])
                if not set(names) <= available:
                    continue
                available.difference_update(names)
                step(paid_hand(origins[i], TAGS[i], names))
                finished += 1
            assert finished == 1
            complete += finished == 2

            # The asymmetric tags also affect eligibility. With one
            # P allocated to the odd hand and one Q to the even hand,
            # every commission can be paid without the original receipt.
            available = set(RESERVES)
            for i in order:
                names = ("P",) if i == 0 else ("Q",)
                assert names[0] in available
                available.remove(names[0])
                step(paid_hand(origins[i], TAGS[i], names))
            assert not available
            control_complete += 1

    assert complete == 0 and control_complete == 18
    print("Shared pool, original policy: both finish", complete, "of 18.")
    print("Shared pool, reserved P/odd Q/even: both finish", control_complete, "of 18.")
    print("Shared material prepared", sum(map(sum, RESERVES.values())) + sum(map(sum, TAGS)))

    # An actual adversarial interleaving on the shared pool: A goes
    # first with both reserves and the odd tag. E is left the even tag.
    first = paid_hand("A", TAGS[0])
    second = attach(ARRIVALS["E"], TAGS[1])
    assert held(second)
    assert not list(actions((second,), False))
    print("A first:", first, "calls", sum(first), "held E after remaining tag", second)
    print("A spent", sum(map(sum, RESERVES.values())) + sum(TAGS[0]),
          "remaining tag", TAGS[1], "cannot release E.")
    print("Shared public intakes", (intake("A"), intake("E")),
          "A local pre-move/after-move marks", (max(first) % 2, max(step(first)) % 2),
          "no E receipt (silence alone is not a report).")


def shared_tag_tray():
    # Keep both copies of P and Q this time. The two tags lie in a shared
    # tray. The first visitor takes the odd tag, whoever gets there first.
    # The payer's intended allocation is recorded at intake, but the
    # actual consumption is not identified with an intake by the tray.
    records = defaultdict(set)
    worlds = {}
    for origins in product(ARRIVALS, repeat=2):
        for order in permutations((0, 1)):
            actual = {}
            for i, tag in zip(order, TAGS):
                actual[tag] = trial(origins[i], tag)
            record = (public_front(origins), material(origins),
                      tuple(actual[tag] for tag in TAGS))
            records[record].add(origins)
            worlds[origins, order] = record
    swapped = worlds[("E", "J"), (1, 0)]
    intended = worlds[("J", "E"), (0, 1)]
    assert swapped == intended
    print("Shared tag tray: 18 orders, all 2 commissions complete;",
          len(records), "records,",
          sum(len(origins) > 1 for origins in records.values()), "ambiguous.")
    print("Same full deliveries by actual tag and all receipts", sorted(records[swapped]),
          "material", material(("E", "J")))


def main():
    for origin in ARRIVALS:
        for tag in TAGS:
            row = trial(origin, tag)
            tag_bit = tag[0] % 2
            assert row.marks[0] == (origin != "E")
            assert row.marks[0] ^ row.marks[1] == tag_bit
            assert max(row.hand) % 2 == tag_bit
            print(origin, tag, row.hand, row.words, row.marks,
                  "live after first", not held(row.after_first),
                  "held after second", held(row.after_second))

    # Initial proposal checked and refused: a moving paid hand cannot
    # take either of these quiet spares under the existing held rule.
    for origin in ARRIVALS:
        names = payment_names(origin)
        payment = RESERVES[names[0]]
        for name in names[1:]:
            payment = attach(payment, RESERVES[name])
        hand = attach(ARRIVALS[origin], payment)
        for quiet in ((3, 3), (6, 6)):
            assert not any(len(after) == 1 for after, _ in actions((hand, quiet), False))

    # Minimal tag totals within positive unequal held tags of total <=18,
    # using the original payment and both ordinary moves.
    tags = defaultdict(list)
    held_candidates = 0
    for a in range(1, 18):
        for b in range(1, 19 - a):
            if not held((a, b)):
                continue
            held_candidates += 1
            try:
                rows = [trial(origin, (a, b)) for origin in ARRIVALS]
            except ValueError:
                continue
            if [row.marks[0] for row in rows] != [1, 0, 1]:
                continue
            bits = {row.marks[0] ^ row.marks[1] for row in rows}
            if len(bits) == 1:
                tags[bits.pop()].append((a+b, a, b))
    print("Tag search: 153 positive pairs, held candidates", held_candidates,
          "succeeding tags", sum(map(len, tags.values())))
    for bit, least in ((1, 12), (0, 18)):
        best = min(row[0] for row in tags[bit])
        assert best == least
        print("Tag bit", bit, "least total", best,
              "pairs", [row[1:] for row in tags[bit] if row[0] == best])

    receipts()

    odd_e = trial("E", TAGS[0])
    even_j = trial("J", TAGS[1])
    late_word = sum(odd_e.after_second)
    step(odd_e.after_second)
    assert (odd_e.words[1] % 2, late_word % 2) == even_j.marks
    print("Late E", (odd_e.words[1], late_word), "same marks as J", even_j.words)

    # A different instrument: on the yes-intake branch, one exact
    # first word already identifies both tag and E/J.
    exact = {trial(origin, tag).words[0]: (origin, tag)
             for origin, tag in product(("E", "J"), TAGS)}
    assert len(exact) == 4
    print("Exact-word control", sorted(exact.items()))

    shared_control()
    shared_tag_tray()


if __name__ == "__main__":
    main()
