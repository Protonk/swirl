"""Two writers, one reader. Example: python3 -m growth.lens.message 101 010"""

from typing import NamedTuple

from swirl.dido import CompanyReader
from .passages import LEADER, checkpoint
from .street import READER, RESIDENT, STEP, WEST, company, entrance, launch, transitions


def write(bits):
    """Either writer can prepare their own stations independently."""
    if any(b not in "01" for b in bits):
        raise ValueError("write a word of zeros and ones")
    return tuple(4*int(b) for b in bits)


def program(alice, dido):
    if len(alice) != len(dido):
        raise ValueError("one vote apiece per round")
    pairs = zip(write(alice), write(dido))
    return tuple(d for pair in pairs for d in pair) + (0, 2)


class Result(NamedTuple):
    answer: bool
    visits: int
    knock: int


def live_message(start, word, *, local=False):
    """Prepare by calendar or by waiting for 359. Never give Eve the word,
    the number of stations, a boundary signal, or a report at a wait.
    """
    # Begin the local version farther east so that each writer can see 359.
    skip = 20 if local else 0
    room = launch(start, () if local else word)
    reader = CompanyReader()
    visits = 0
    due = {}
    # Scorer only. A finite replay that fails to hear punctuation is inconclusive.
    for knock in range(STEP*(skip+len(word)+1)):
        if local:
            town, slot = room.mail[LEADER]
            j = town[0] - WEST - skip
            if 0 <= j < len(word) and (town, slot) == entrance(town[0]):
                # A single referee keeps all local appointments. In this
                # travelling packet the next booking is 26 knocks away.
                assert not due
                due[knock+1+word[j]] = RESIDENT+j, (town, 665)
            if knock in due:
                seal, address = due.pop(knock)
                assert seal not in room.mail and address not in room.mail.values()
                room.mail[seal] = address
        signal = company(room, READER)
        if signal is not None:
            visits += 1
            answer = reader.visit(signal)
            if answer is not None:
                return Result(answer, visits, knock)
        room.step()
    raise ValueError("no answer within the replay")


def play(rows, word):
    """Referee's composition of the certified stations. Include no padding."""
    carry = False
    for j, d in enumerate(word):
        row = rows[j%2, d, carry]
        yield row
        carry = row.following is not None


def check_marker(rows):
    """Every row has 18 visits. Any nine consecutive calls are in at most
    two rows. Test even incompatible neighbours and both incoming states.
    """
    for previous in rows.values():
        for (odd, phase, carry), row in rows.items():
            eye = CompanyReader()
            for bit in previous.calls[-8:]:
                eye.visit(bit)
            first = None
            for j, bit in enumerate(row.calls):
                if eye.visit(bit) is not None and first is None:
                    first = j, eye.answer
            if odd and phase == 2:
                assert first == (7, carry)
            else:
                assert first is None
    # Seven most recent calls cannot settle whether the next bit is an answer.
    assert rows[1,2,False].calls[:7] == rows[0,0,False].calls[2:9]


def show_message(alice, dido):
    start = checkpoint()
    check_marker(transitions(start))
    word = program(alice, dido)
    print(f"\nAlice {alice}   Dido {dido}")
    for local in (False, True):
        result = live_message(start, word, local=local)
        method = "book on 359" if local else "at launch  "
        print(f"  {method}  visit {result.visits:4}  knock +{result.knock:4}"
              f"  companion {int(result.answer)}")


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("alice")
    parser.add_argument("dido")
    args = parser.parse_args()
    show_message(args.alice, args.dido)
