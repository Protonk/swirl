"""Follow each traveller through the printed film, without the camera."""

from collections import Counter
import unittest

from swirl.openwork import COUNT, END, HERE, LEAD, UNIT, addresses, record, standalone


class Openwork(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = record()

    def test_addresses(self):
        fib = [0, 1]
        while len(fib) <= 2*COUNT + 6:
            fib.append(fib[-1] + fib[-2])
        self.assertEqual(list(addresses()), [(fib[n], fib[n-1])
                                            for n in range(6, 6+2*COUNT, 2)])

    def test_every_arrival(self):
        # Reconstruct the larger side from the previous cut or crossing.
        # Two additions on a crossing preserve it. Only the opening mirrors
        # can have no earlier visit in the recording.
        mirror = {"left": "right", "right": "left"}
        seats = [row[0] for row in self.rows]
        self.assertEqual(len(seats), 576)
        starts, expected = [], {}
        events = sorted((t, i, kind, delays) for i, row in enumerate(self.rows)
                        for t, kind, *delays in row[1:])

        def send(t, i, side):
            if t <= END and i < COUNT:
                self.assertNotIn((t, i), expected)
                expected[t, i] = side

        previous = -1
        for t, i, kind, delays in events:
            self.assertLess(previous/UNIT, t/UNIT)
            self.assertLessEqual(t, END)
            self.assertLess(t + LEAD + sum(delays), 2**53)
            previous = t
            first = seats[i]
            guest = expected.pop((t, i), None)
            if guest is None:
                self.assertLess(t, 10*UNIT)
                self.assertNotIn(i, starts)
                starts.append(i)
                guest = mirror[self.rows[i][0]]
            if first == "spent":
                self.assertEqual(kind, "pass")
                travel, = delays
                send(t + travel, i+1, guest)
            elif first is None:
                self.assertEqual((kind, delays), (guest, []))
                seats[i] = guest
            elif guest == first:
                self.assertEqual((kind, delays), ("spent", []))
                seats[i] = "spent"
            else:
                self.assertEqual(kind, "cut")
                left, right, travel = delays
                seats[i] = None
                send(t + left, i, "left")
                send(t + right, i, "right")
                send(t + LEAD + travel, i+1, "right")
            if kind in ("pass", "cut"):
                self.assertTrue(0 < travel < 2*UNIT)  # Browser's lookback.
        self.assertFalse(expected)
        self.assertEqual(len(starts), 34)
        self.assertEqual(Counter(k for _, _, k, _ in events),
                         {"cut": 1231, "spent": 546, "left": 431,
                          "right": 792, "pass": 9871})

    def test_single_file(self):
        printed = (HERE / "index.html").read_text(encoding="utf-8")
        self.assertEqual(printed, standalone())
        self.assertIn("const score = ", printed)
        self.assertNotIn("/* SCORE */", printed)

    def test_tables_and_gold_travellers(self):
        for second, tables, gold in [(11, 557, 48), (22, 422, 151), (30, 308, 276),
                                    (52, 68, 606), (58, 30, 642)]:
            t = second * UNIT
            live, moving = COUNT, 0
            for i, row in enumerate(self.rows):
                for date, kind, *delays in row[1:]:
                    if date > t:
                        break
                    if kind == "spent":
                        live -= 1
                    if kind in ("pass", "cut"):
                        age = t - date - (LEAD if kind == "cut" else 0)
                        # Only the first half of the last crossing is on the floor.
                        if i == COUNT-1:
                            age *= 2
                        moving += 0 <= age < delays[-1]
            self.assertEqual((live, moving), (tables, gold), second)
