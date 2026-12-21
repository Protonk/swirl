"""Compare the clerk and the unattended paper. No browser or Node required."""

from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from swirl.after_you import move
from swirl.freehand import Paper, call
from swirl.glider import opening


STACK = ((13, (8, 13)), (13, None), (107, None))


def run(turned, clerk):
    paper = Paper(((13, None),) + (() if clerk else STACK), opening(turned).queue)
    callers, words = [], []
    for tick in range(1, 7):
        callers.append(paper.queue[0])
        word, paper = call(paper)
        words.append(word)
        if tick == 4:
            children = paper.queue
            assert children == (((39, 29),) if turned else ((8, 5), (5, 8)))
        if tick == 5:
            if clerk:
                address = {13: 13, 68: 107}[word]
                paper = Paper(paper.tables + ((address, None),), paper.queue)
            if turned:
                assert paper.queue == (move(children[0]),)
            else:
                assert paper.queue[0] is children[1]
            address = sum(paper.queue[0])
            assert next(g for n, g in paper.tables if n == address) is None
    assert (word, (107, 68) if turned else (13, 8)) in paper.tables
    following = call(paper)
    return callers, words, None if following is None else following[0]


def occupied(slip):
    """Seat a real caller before we arrange the tables."""
    _, paper = call(Paper(((sum(slip), None),), (slip,)))
    return paper.tables[0]


def one_between(turned):
    marked = tuple((n, None) for n in (13, 107, 21))
    tables = ((13, None), occupied((7, 6)), marked[0], marked[1],
              occupied((10, 1)), occupied((10, 1)), (64, None), (67, None), marked[2])
    paper = Paper(tables, opening(turned).queue + ((1, 10),))
    # The auditor can see the queue. A listener watches only the three
    # marked tables. The original 13 and the two loaded 11s are spent.
    trace, marks = [], []
    for tick in range(1, 13):
        if not paper.queue:
            break
        address = sum(paper.queue[0])
        trace.append(address)
        seat = next((t for t in paper.tables if t[0] == address), None)
        if any(seat is t for t in marked):
            marks.append((tick, address))
        if tick == 5:
            assert paper.queue[0] == ((5, 8) if turned else (8, 5))
        if tick == 8:
            fifth = paper.queue[0]
            assert fifth == ((39, 29) if turned else (8, 5))
        if tick == (11 if turned else 9):
            assert paper.queue[0] is sixth
        _, paper = call(paper)
        if tick == 5 and not turned:
            sixth = paper.queue[-1]
            assert sixth == (5, 8)
        if tick == 8 and turned:
            sixth = paper.queue[-1]
            assert sixth == move(fifth)
    assert not paper.queue
    assert (21, (11, 21)) in paper.tables
    assert ((107, (107, 68)) if turned else (13, (13, 8))) in paper.tables
    return trace, marks


if __name__ == "__main__":
    for turned in (False, True):
        clerk = run(turned, True)
        stack = run(turned, False)
        assert clerk[:2] == stack[:2]
        assert (clerk[2], stack[2]) == ((None, None) if turned else (21, 68))
        print("Alike" if turned else "Opposite", *clerk[1])
        print("  Seventh call with clerk:", clerk[2], "with stack:", stack[2])
        trace, marks = one_between(turned)
        print("  With one helper:", *trace)
        print("  Marked arrivals (turn, address):", marks)
