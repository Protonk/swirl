"""Run both roads without clipping any traveller at the edge of the drawing."""

from itertools import islice
import json
import unittest

from swirl.tables import arrive
from swirl.tomorrow import U, steps


def sweeps(exchange):
    tables = {6765: None}
    queue = []
    for start in (U, U[::-1]):
        for slip in arrive(steps(start, 14), tables, split=True):
            queue.append((6765, slip))
    assert tables.pop(6765) is None
    y, e = 5, 8
    while e < 6765:
        tables[e] = (e, y)
        y, e = e, y+e

    number = 0
    while True:
        number += 1
        if exchange and number == 15:
            assert queue[2:4] == [(8, (5, 8)), (21, (8, 5))]
            queue[2], queue[3] = queue[3], queue[2]
        waiting, queue = queue, []
        events = []
        for origin, slip in waiting:
            word = sum(slip)
            free = arrive(slip, tables, split=True)
            queue.extend((word, release) for release in free)
            events.append((origin, slip, word, free))
        yield events, tables.copy(), queue.copy()


def visible(exchange, count=48):
    """Digits outside the field still move in the reference calculation."""
    for turn, (events, tables, _) in enumerate(islice(sweeps(exchange), count), 1):
        yield [[e for e in events if turn <= 18 or e[0] <= 6765], tables]


class ThirteenTests(unittest.TestCase):
    def test_order(self):
        first, second = [list(islice(sweeps(x), 17)) for x in (False, True)]
        self.assertEqual(first[:14], second[:14])
        self.assertEqual(first[13][1][13], (8, 13))
        for road in (first, second):
            visits = dict.fromkeys(word for events, _, _ in road for _, _, word, free in events
                                   if len(free) == 3)
            self.assertEqual(list(visits), [4181, 2584, 1597, 987, 610, 377, 233, 144,
                                           89, 55, 34, 21, 13, 8])
        a, b = [[event[2] for events, _, _ in road for event in events]
                for road in (first, second)]
        self.assertEqual(sum(len(events) for events, _, _ in first[:15]), 254)
        self.assertEqual(a[:255], b[:255])
        self.assertEqual((a[255], b[255]), (8, 68))
        self.assertEqual(first[16][1], {})

    def test_eight(self):
        stream = sweeps(True)
        for turn, (events, tables, queue) in enumerate(islice(stream, 100), 1):
            if turn < 17:
                continue
            self.assertEqual(tables, {8: (5, 8) if turn % 2 else None})
            close = [slip for _, slip in queue if sum(slip) <= 8]
            self.assertEqual(close, [(3, 5)] if turn % 2 else [(3, 2), (5, 3)])
            cuts = [free for _, _, word, free in events if word == 8 and len(free) == 3]
            self.assertEqual(cuts, [] if turn % 2 else [((3, 2), (5, 3), (5, 8))])


if __name__ == '__main__':
    print(json.dumps([list(visible(exchange)) for exchange in (False, True)]))
