from unittest import TestCase

from notes.together import pair
from notes.underway.replay import crossed, deal, imitation
from swirl import slips, underway as way


class JointDelivery(TestCase):
    def test_closed_pair(self):
        a, b = map(pair.release, crossed(deal(), deal(34, True)))
        self.assertEqual(a, ((124, 81), (147, 76)))
        self.assertEqual(b, ((79, 120), (149, 76)))
        self.assertEqual(list(pair.alternatives(a, b)), [
            (2, {"resident": (124, 81), "seat": (744, 448)}),
            (1, {"resident": (79, 120), "seat": (296, 448)}),
        ])

    def test_delayed_second_crossing(self):
        first, later = crossed(deal(), deal(34, True))
        arrived = {"a": pair.release(first)[1]}
        self.assertIsNone(pair.SHARE.fire(arrived))
        arrived["b"] = pair.release(later)[1]
        stock = pair.SHARE.fire(arrived)
        self.assertEqual(stock, {"leaving": (296, 152)})
        self.assertIsNone(pair.SHARE.fire(stock))

    def test_same_joint_does_not_supply_another_release(self):
        first, other = crossed(deal(), imitation())
        self.assertIsNotNone(pair.release(first))
        self.assertIsNone(pair.release(other))

    def test_two_of_three(self):
        a, b, c = pair.three()
        self.assertIsNone(c)
        self.assertEqual(pair.refill(*a)[1]["seat"], (370, 223))
        self.assertEqual(pair.refill(*b)[1]["seat"], (223, 147))
        joined = pair.SHARE.fire({"a": a[1], "b": b[1]})["leaving"]
        self.assertEqual(joined, (223, 223))
        self.assertIsNone(slips.move(joined))
        self.assertEqual(list(pair.alternatives(a, b)), [None, None])

    def test_ordered_survey(self):
        self.assertEqual(pair.survey(), (2720, {0: 7363408, 1: 34912, 2: 80}))
