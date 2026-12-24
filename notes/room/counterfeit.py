"""Executable checks for the side-based offer rule in the room."""

from swirl import dido, slips


def check():
    resident = (47, 76)

    # Both are genuine postmove visitor papers offered to the same reachable
    # resident vacancy. They isolate the side and distinct-word conditions.
    opposite_input = (29, 48)
    opposite = slips.move(opposite_input)
    assert opposite == (77, 48)
    assert dido.side_offer((resident, None), opposite_input) == (
        (resident, None), opposite
    )
    assert slips.join(resident, opposite) == (124, 124)
    assert slips.move(slips.join(resident, opposite)) is None

    equal_input = (48, 28)
    equal = slips.move(equal_input)
    assert equal == (48, 76)
    assert dido.side_offer((resident, None), equal_input) == (
        (resident, None), equal
    )
    equal_join = slips.join(resident, equal)
    assert equal_join == (95, 152)
    assert slips.move(equal_join) is not None
    assert max(resident) == max(equal)

    arbitrary = (12, 32)
    assert slips.move(arbitrary) == (44, 32)
    assert dido.side_offer((resident, None), arbitrary) == (
        (resident, None), (44, 32)
    )

    # Four consecutive presentations are needed. The visitor is advanced by
    # the fitting once per presentation and no call is skipped.
    visitor = (2, 37)
    calls = []
    states = []
    for _ in range(4):
        before = visitor
        after = slips.move(before)
        assert after is not None
        calls.append(sum(before))
        places, remaining = dido.side_offer((resident, None), before)
        states.append(after)
        if remaining is None:
            visitor = None
            break
        assert places == (resident, None)
        visitor = remaining
    assert calls == [39, 76, 115, 191]
    assert states == [(39, 37), (39, 76), (115, 76), (115, 191)]
    assert visitor is None
    accepted = states[-1]
    joined = slips.join(resident, accepted)
    assert joined == (162, 267)
    assert slips.move(joined) is not None

    # If one move is hidden between presentations, the same visitor can miss
    # forever because every presented state returns to the wrong written side.
    visitor = (33, 12)
    first_unseen = slips.move(visitor)
    assert first_unseen == (33, 45)
    missed = []
    for _ in range(3):
        places, remaining = dido.side_offer((resident, None), first_unseen)
        assert places == (resident, None)
        assert remaining is not None
        assert slips.writtenLeft(remaining) != slips.writtenLeft(resident)
        missed.append(remaining)
        first_unseen = slips.move(remaining)
        assert first_unseen is not None
    assert [max(paper) for paper in missed] == [78, 201, 525]

    # Full-desk entry is also tied to one paper's two columns. The correct
    # visitor matches marks 13 and 34; a forged same word with 33 beside it
    # does not.
    left, right = (13, 8), (34, 21)
    correct = (21, 34)
    assert slips.move(correct) == (55, 34)
    assert dido.side_offer((left, right), correct) == (
        (None, slips.join(left, right)), (55, 34)
    )
    counterfeit = (22, 33)
    assert slips.move(counterfeit) == (55, 33)
    assert dido.side_offer((left, right), counterfeit) == (
        (left, right), (55, 33)
    )

    return {
        "vacancy_controls": (opposite, equal),
        "four_calls": calls,
        "missed_presentations": [max(paper) for paper in missed],
        "joined_ready": joined,
    }


if __name__ == "__main__":
    print(check())
