"""Check the complete field, with the order of the free slips included."""

import json
import unittest

from swirl.after_you import join
from swirl.glider import Field, call, opening
from swirl.tables import arrive


def record(turned, count=512):
    state = opening(turned)
    for _ in range(count):
        word, state = call(state)
        yield (word, state)


class GliderTests(unittest.TestCase):
    def test_same_opening_with_original_cut(self):
        tables = {13: None}
        queue = list(opening().queue)
        meetings = []
        for _ in range(8):
            outgoing = arrive(queue.pop(0), tables, split=True)
            queue.extend(outgoing)
            if len(outgoing) == 3:
                meetings.append(outgoing)
        self.assertEqual(meetings, [((5, 3), (8, 5), (8, 13))] * 2)
        self.assertEqual(tables, {13: None})
        self.assertEqual(queue[0], (21, 13))

    def test_four_calls(self):
        self.assertEqual(list(record(False, 4)), [
            (8, Field(13, None, ((3, 5), (5, 8)))),
            (8, Field(13, None, ((5, 8), (8, 5)))),
            (13, Field(13, (13, 8), ((8, 5),))),
            (13, Field(21, None, ((8, 5), (5, 8)))),
        ])

    def test_all_phases_translate(self):
        # At every index shift the larger entry one Fibonacci place
        # forward on its own side, and the smaller one on its own side.
        def shift(pair):
            x, y = pair
            return (x+y, x) if x > y else (y, x+y)

        state = opening()
        for _ in range(2048):
            advanced = state
            for _ in range(4):
                _, advanced = call(advanced)
            near = state.seated or state.queue[0]
            x, y = sorted(near)
            while y < state.table:
                x, y = y, x+y
            self.assertEqual(y, state.table)
            self.assertEqual(advanced, Field(x+y, shift(state.seated) if state.seated else None,
                                             tuple(map(shift, state.queue))))
            _, state = call(state)

    def test_columns_and_other_starts(self):
        for a in range(2, 41):
            for b in range(1, a):
                field = Field(2*a+b, None, ((a, b), (b, a)))
                for _ in range(4):
                    _, field = call(field)
                self.assertEqual(field, Field(3*a+2*b, None, ((a+b, a), (a, a+b))))
                self.assertEqual(join(*field.queue), (2*a+b, 2*a+b))
                for _ in range(4):
                    _, field = call(field)
                self.assertEqual(field, Field(5*a+3*b, None, ((2*a+b, a+b), (a+b, 2*a+b))))
                self.assertEqual(join(*field.queue), (3*a+2*b, 3*a+2*b))

    def test_one_turnover(self):
        flights = [list(record(turned, 5)) for turned in (False, True)]
        self.assertEqual([[n for n, _ in r] for r in flights],
                         [[8, 8, 13, 13, 13], [8, 8, 13, 13, 68]])
        _, end = flights[1][3]
        tables = {13: (13, 8)}
        self.assertEqual(end, Field(None, None, arrive((5, 8), tables, split=True)))
        self.assertFalse(tables)


if __name__ == '__main__':
    # Encode all integers in decimal to compare with browser BigInts.
    def encode(value):
        if value is None:
            return None
        return str(value) if isinstance(value, int) else [encode(x) for x in value]
    print(json.dumps([encode(record(turned)) for turned in (False, True)]))
