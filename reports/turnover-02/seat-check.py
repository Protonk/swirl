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
