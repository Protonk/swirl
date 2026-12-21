"""Audit the preparation and seventh word using actual strokes."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from swirl.freehand import Paper, call
from swirl.glider import opening

words = set()
seats = set()
for a in range(1, 13):
    _, prepared = call(Paper(((13, None),), ((a, 13-a),)))
    guest = prepared.tables[0][1]
    seats.add(guest)
    for alike in (False, True):
        paper = Paper(((13, None), (13, guest), (13, None), (107, None)),
                      opening(alike).queue)
        for tick in range(6):
            _, paper = call(paper)
        if alike:
            assert not paper.queue
        else:
            words.add(sum(paper.queue[0]))
assert len(seats) == 12 and min(map(min, seats)) == 7
assert words == {13, *range(67, 73)}
print(len(seats), "prepared seats. Opposite seventh words", sorted(words))

stack = ((13, None), (13, (13, 8)), (13, None), (107, None))
paper = Paper(stack, opening().queue)
trace = []
for tick in range(1, 12):
    word, paper = call(paper)
    trace.append(word)
    if tick == 6:
        assert (13, (13, 8)) in paper.tables
assert trace == [8, 8] + [13]*8 + [21]
print("Opposite with (13,8)", *trace)

marked = stack + ((21, None),)
for alike in (False, True):
    paper = Paper(marked, opening(alike).queue)
    for tick in range(1, 7 if alike else 12):
        assert (21, None) in paper.tables
        word, paper = call(paper)
        if tick == 7:
            assert (13, (13, 8)) not in paper.tables
    if alike:
        assert not paper.queue and (21, None) in paper.tables
    else:
        assert paper.tables[0] == (107, None)
        assert paper.tables[1] == (21, (13, 21))
