"""Two unlabelled marks from each of two paid hands.

Prediction before checking: four distinct two-bit names may fail under
interleaving, but an aggregate count can encode the two independent
verdicts if each hand contributes exactly two fresh marks. A replay
can counterfeit that count if a genuine mark has yet to arrive.

Run from the root: python3 notes/two-hands/four.py
"""
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl.slips import join, move
from notes.appointment.three import held


WORDS = tuple(product((0, 1), repeat=2))
ARRIVALS = {'E': (30, 55), 'J': (51, 89)}
TAGS = ((60, 6), (12, 6))
P = (34, 21)


def shuffles(a, b):
    """All orders preserving each sender's own order."""
    results = set()
    for positions in combinations(range(4), 2):
        left, right = iter(a), iter(b)
        results.add(tuple(next(left if i in positions else right)
                          for i in range(4)))
    return results


def separated(code):
    a, b, c, d = code
    traces = [shuffles(x, y) for x, y in product((a, b), (c, d))]
    return all(not x & y for x, y in combinations(traces, 2))


def speak(s):
    assert min(s) > 0 and s[0] != s[1] and not held(s)
    t = move(s)
    assert t is not None
    return t, sum(s) % 2


def paid_marks(tag, arrival):
    """One hand spends its own tag and P, then the arriving held slip.

    That hand performs two real ordinary moves. After each successful
    move a local reader sends one parity mark of the spoken sum.
    The receiver is given no hand label or pairing.
    """
    assert held(P) and held(tag) and held(arrival)
    tagged = join(P, tag)
    assert held(tagged)
    initial = join(arrival, tagged)
    first, a = speak(initial)
    final, b = speak(first)
    return initial, first, final, (a, b)


def main():
    accepted = [code for code in product(WORDS, repeat=4) if separated(code)]
    assert len(accepted) == 32
    count_codes = [code for code in product(WORDS, repeat=4)
                   if sorted((abs(sum(code[0]) - sum(code[1])),
                              abs(sum(code[2]) - sum(code[3])))) == [1, 2]]
    assert set(accepted) == set(count_codes)
    assert not any(len(set(code)) == 4 for code in accepted)
    print('256 codes tested, 32 separate all four outcomes, none uses four distinct words.')

    code = []
    for i, tag in enumerate(TAGS):
        for label, arrival in ARRIVALS.items():
            initial, first, final, marks = paid_marks(tag, arrival)
            code.append(marks)
            print('hand', i, label, initial, '->', first, '->', final, 'marks', marks)
    code = tuple(code)
    assert code == ((0, 0), (1, 0), (0, 0), (1, 1))
    assert code in accepted

    for left, right in product(ARRIVALS, repeat=2):
        a = code[int(left == 'J')]
        b = code[2 + int(right == 'J')]
        traces = shuffles(a, b)
        expected = int(left == 'J') + 2 * int(right == 'J')
        assert all(sum(trace) == expected for trace in traces)
        # A positive mark proves some J; two prove right J; three prove
        # both J, even before completion, if no mark can arrive twice.
        for trace in traces:
            for n in range(1, 5):
                count = sum(trace[:n])
                assert count < 1 or 'J' in (left, right)
                assert count < 2 or right == 'J'
                assert count < 3 or left == right == 'J'
        print(left + right, 'traces', sorted(traces), 'ones', expected)

    # Three initial zeros settle EE under sender order, even before
    # the fourth fresh mark. Let the first hand's 0 overtake its 1.
    prefix = (0, 0, 0)
    possible = [(left, right) for left, right in product(ARRIVALS, repeat=2)
                if any(t[:3] == prefix
                       for t in shuffles(code[int(left == 'J')],
                                         code[2 + int(right == 'J')]))]
    assert possible == [('E', 'E')]
    overtaken = prefix + (1,)
    assert overtaken not in shuffles(code[1], code[2])
    assert overtaken in shuffles(code[1][::-1], code[2])
    assert sum(overtaken) == 1
    print('000 settles EE with sender order; one overtake permits JE as 0001.')

    # A duplicate first mark of left J arrives ahead of a withheld zero.
    # This four-message prefix now looks exactly like E,J.
    original = (1, 0, 0, 0)
    replayed = original[:1] + original
    counterfeit = replayed[:4]
    assert replayed[4:] == (0,)
    assert original in shuffles(code[1], code[2])
    assert counterfeit in shuffles(code[0], code[3])
    print('Replay', counterfeit, 'can counterfeit EJ from JE with a zero still due.')
    print('The verdicts are attached to two installed tags; authorship of each mark remains unknown.')


if __name__ == '__main__':
    main()
