import unittest

from notes.complement.reach import histories, initial, starts


class ComplementReach(unittest.TestCase):
    def test_all_orders_to_two_calls(self):
        direct, repaired = [list(histories(initial(s))) for s in starts()]
        self.assertCountEqual([h.calls for h in direct], [
            (7411, 12026), (7411, 12034), (7411, 15), (7411, 15),
            (15, 7411), (15, 23),
        ])
        self.assertEqual([h.calls for h in repaired], [(7251, 11780)])
        all_rows = direct + repaired
        self.assertTrue(any(not h.met for h in all_rows))
        self.assertTrue(all(h.marks[0] == 1 for h in all_rows))
        self.assertTrue(all((h.marks[1] == 0) == h.met for h in all_rows))

    def test_before_the_first_common_descendant(self):
        rows = [h for s in starts() for h in histories(initial(s), until_meeting=True)]
        self.assertCountEqual([h.calls for h in rows], [
            (), (7411,), (7411,), (7411, 15, 23), (7411, 15, 23),
            (15, 7411, 23), (15, 23, 7411),
        ])
        for h in rows:
            self.assertTrue(h.met)
            self.assertNotIn(0, h.marks)
        # A join need never issue a report of its own.
        self.assertIn((("SVW", (7434, 4623)),), [h.stock for h in rows])

    def test_marks_are_pooled(self):
        rows = list(histories(initial(starts()[0])))
        neither = next(h for h in rows if h.calls == (15, 23))
        self.assertFalse(neither.met)
        self.assertEqual(neither.marks, (1, 1))
        self.assertEqual(neither.steps,
                         (("join", "V", "S"), ("say", "SV", 15),
                          ("say", "SV", 23)))


if __name__ == "__main__":
    unittest.main()
