"""A local promise, scored by the two calendars in The Intercalary Letter."""

from fractions import Fraction as Q
from itertools import islice
from unittest import TestCase

from growth.intercalary import almanac
from growth.peg import (BETWEEN, Stop, contacts, decisions, eve_record, first_fit,
                        first_stop, repeat_interval, requests, reunion, survey)
from growth.returns import DIDO, MOVED, visitors
from swirl.clocks import walk
from swirl.dido import PegMail, intercalary_letters, pegs_bracket


class PegTests(TestCase):
    def test_rehearsals_and_forward_check(self):
        for i, (mark, _) in enumerate(walk(128), 1):
            self.assertEqual(reunion(1, i), mark)
            self.assertEqual(reunion(mark, -i), 1)
        # Include both sides of the seam on each rehearsal.
        for d, p in ((DIDO, Q(14, 9)), (MOVED, Q(1751, 1125)),
                     (Q(11, 10), Q(88, 45)), (Q(19, 10), Q(76, 45))):
            self.assertEqual(reunion(d, -2), p)
            self.assertEqual(repeat_interval(d), p)
            self.assertEqual(reunion(p, 2), d)
            self.assertNotEqual(reunion(reunion(d, 663), 2), d)

    def test_every_row_through_10000(self):
        # The almanac merges the travellers' local arrival times. The peg
        # experiment orders only Eve's meetings and her landmark crossings.
        edges, rows = almanac(10000)
        self.assertEqual(len(rows), 11)
        for index, (a, b) in enumerate(zip([DIDO]+edges, edges+[MOVED])):
            door = (a+b)/2
            row = rows[index]
            letters = intercalary_letters(rows, index)
            observed = list(islice(decisions(door, repeat_interval(door)), 10000))
            self.assertEqual(bytes(x is not None for x in observed), row[:-1])
            self.assertEqual(bytes(x == "post" for x in observed), letters)
            self.assertNotIn("ask", observed)

    def test_on_opposite_sides_of_the_last_binary_place(self):
        t = Q(3**598, 1 << 947)
        delta = Q(1, 3 << 947)
        left, right = t-delta, t+delta
        tapes = [eve_record(d, 597, repeat_interval(d)) for d in (left, right)]
        self.assertEqual(tapes[0][:-3], tapes[1][:-3])
        self.assertEqual(tapes[0][-3:], ("peg", "meeting", "door"))
        self.assertEqual(tapes[1][-3:], ("meeting", "peg", "door"))
        for tape, decision in zip(tapes, ("keep", "post")):
            eve = PegMail()
            for event in tape:
                reply = eve.contact(event)
            self.assertEqual(reply, decision)

    def test_one_forward_count_on_three_doors(self):
        for door, k in ((DIDO, 357), (MOVED, 304)):
            self.assertEqual(first_fit(door, 596, 663), k)
            self.assertEqual(first_fit(door, 597, 663), 663)
        for door, visit in ((DIDO, 14203), (MOVED, 7247), (BETWEEN, 597)):
            self.assertEqual(first_stop(door, reunion(door, 663), 15000),
                             Stop(visit, "post", "keep"))
        # At this door the forward peg lands on reunion 596 exactly.
        cut = Q(1 << 107, 3**67)
        self.assertTrue(DIDO < cut < BETWEEN < reunion(1, 598) < MOVED)
        self.assertEqual(reunion(cut, 663), reunion(1, 596))
        with self.assertRaisesRegex(ValueError, "tie"):
            first_stop(cut, reunion(cut, 663), 597)

    def test_first_wrong_decision_is_one_before_the_doors_disagree(self):
        for d in (DIDO, MOVED, BETWEEN):
            for direction in (-1, 1):
                peg = repeat_interval(d) * (1 + Q(direction, 10000))
                target = reunion(peg, 2)
                self.assertEqual(repeat_interval(target), peg)
                calls = islice(zip(visitors(d), visitors(target)), 15001)
                split = next(i for i, (a, b) in enumerate(calls, 1) if a != b)
                mistake = first_stop(d, peg, 15000)
                self.assertEqual(mistake.visit, split-1)
                self.assertEqual(mistake.answer, "post" if direction == 1 else "keep")

    def test_a_warning_even_with_perfect_recall(self):
        records, hearings = [], []
        for door, owed in ((BETWEEN, "keep"), (MOVED, "post")):
            a, b = reunion(door, 304), reunion(door, 663)
            self.assertEqual(survey(door, a, b), ("near return", "peg", "near", "peg return"))
            self.assertEqual(first_stop(door, a, 597, b), Stop(597, "ask", owed))
            records.append(eve_record(door, 597, a, b))
            hearings.append(tuple(islice(visitors(door), 598)))
        self.assertEqual(len(records[0]), 1643)
        self.assertEqual(records[0], records[1])
        self.assertEqual(records[0][-4:], ("peg", "meeting", "near", "door"))
        self.assertEqual(hearings[0][:597], hearings[1][:597])
        self.assertNotEqual(hearings[0][597], hearings[1][597])

    def test_pay_for_the_rehearsal_or_for_the_help(self):
        near = reunion(DIDO, 663)
        for k, first, count in ((304, 238, 154), (15599, 14203, 8)):
            far = reunion(DIDO, k)
            warning = first_stop(DIDO, far, 15000, near)
            self.assertEqual((warning.visit, warning.answer), (first, "ask"))
            self.assertEqual(requests(DIDO, far, near, 100000), count)

    def test_all_definite_replies_with_two_pegs(self):
        # Continue recording after a warning, without executing the orders.
        for door in (DIDO, BETWEEN, MOVED):
            for j, k in ((39, 51), (304, 663), (15599, 663)):
                a, b = reunion(door, j), reunion(door, k)
                self.assertTrue(pegs_bracket(survey(door, a, b)))
                single = decisions(door, repeat_interval(door))
                joint = decisions(door, a, b)
                left, right = decisions(door, a), decisions(door, b)
                for exact, answer, x, y in islice(zip(single, joint, left, right), 15000):
                    self.assertEqual(answer, x if x == y else "ask")
                    if answer != "ask":
                        self.assertEqual(answer, exact)

    def test_reject_a_bad_survey_or_collision(self):
        a, b = reunion(DIDO, 304), reunion(DIDO, 663)
        for left, right in ((b, a), (reunion(DIDO, 51), b)):
            with self.assertRaisesRegex(ValueError, "survey"):
                next(decisions(DIDO, left, right))
        with self.assertRaisesRegex(ValueError, "tie"):
            next(contacts(DIDO, Q(3, 2)))
        with self.assertRaises(ValueError):
            next(contacts(DIDO, DIDO))
        with self.assertRaises(ValueError):
            eve_record(DIDO, 1, a)
        with self.assertRaises(ValueError):
            PegMail().contact("calendar")
