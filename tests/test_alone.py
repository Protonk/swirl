import importlib
import unittest

alone = importlib.import_module("notes.without-box.alone")


class AloneTests(unittest.TestCase):
    def test_early_real_stock_makes_46_without_touching_working(self):
        waiting, stock, first, moves, second, last = alone.early_46_route()
        self.assertEqual(waiting, (2800, 1800))
        self.assertEqual(first[-2:], ("visitor+53", (8, 7)))
        self.assertEqual(tuple(e[2] for e in moves), (15, 23))
        self.assertEqual(second[-2:], ("visitor+spares", (26, 20)))
        self.assertEqual(last[2:], (46, (26, 46)))
        self.assertEqual(stock, [("working", (2800, 1800)),
                                 ("visitor+spares", (26, 46))])

    def test_contact_needs_two_occurrences(self):
        _, stock = alone.start_stock()
        with self.assertRaises(ValueError):
            alone.join_at(stock, 3, 3, "twice")
        with self.assertRaises(IndexError):
            alone.join_at(stock, 3, -1, "twice")

    def test_changed_stock_gives_same_handoff(self):
        s = alone.meet((6, 11), (20, 9))
        self.assertEqual(s, (26, 20))
        self.assertEqual(alone.ordinary(s), (26, 46))

    def test_physical_recipient_of_26_46_can_make_two_more_calls(self):
        self.assertEqual(alone.continue_handoff((26, 46)),
                         ((72, 118), (72, 118)))

    def test_third_release_consumes_35_and_later_route_cannot_reuse_it(self):
        waiting, result, stock = alone.after_third_release()
        self.assertEqual(waiting, (2800, 1800))
        self.assertEqual(result.spent, ((3, 5),))
        self.assertEqual(result.successor, (2803, 4608))
        self.assertEqual(stock, [("working", (2803, 4608)),
                                 ("spare-53", (5, 3)),
                                 ("visitor", (3, 4))])
        words, _ = alone.exhaustive_words(stock)
        self.assertNotIn(46, words)

    def test_post_release_visitor_and_spare_make_15_23_while_work_is_untouched(self):
        _, _, stock = alone.after_third_release()
        stock, first = alone.join_at(stock, alone.find_index(stock, "visitor"),
                                     alone.find_index(stock, "spare-53"), "visitor+53")
        self.assertEqual(first[-2:], ("visitor+53", (8, 7)))
        calls = []
        for _ in range(2):
            stock, event = alone.move_at(stock, alone.find_index(stock, "visitor+53"))
            calls.append(event)
        self.assertEqual(tuple(event[2] for event in calls), (15, 23))
        self.assertIn(("working", (2803, 4608)), stock)

    def test_third_traveller_can_meet_both_held_outputs_but_says_nothing(self):
        _, _, stock = alone.after_third_release()
        # Work once and independently make the visitor/spare held result.
        stock, work = alone.move_at(stock, alone.find_index(stock, "working"))
        stock, join = alone.join_at(stock, alone.find_index(stock, "visitor"),
                                    alone.find_index(stock, "spare-53"), "visitor+53")
        for _ in range(2):
            stock, _ = alone.move_at(stock, alone.find_index(stock, "visitor+53"))
        stock, meet_result = alone.join_at(stock, alone.find_index(stock, "working"),
                                           alone.find_index(stock, "visitor+53"),
                                           "third-traveller")
        self.assertEqual(work[2:], (7411, (7411, 4608)))
        self.assertEqual(meet_result[-1], (7434, 4623))
        self.assertTrue(alone.play.held(meet_result[-1]))
        self.assertEqual(stock, [("third-traveller", (7434, 4623))])


if __name__ == "__main__":
    unittest.main()
