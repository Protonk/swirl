"""The clock, ledger and penny post are scored here, outside the two doors."""

from fractions import Fraction as Q
from itertools import islice, product
from unittest import TestCase

from swirl.clocks import walk
from growth.return_flow import EMPTY, Receipt, digit, join, program
from growth.returns import (ALICE, DIDO, MOVED, Ledger, appointments, change,
                            last_digit, pennies, trace)


def words(n):
    if n == 0:
        yield ()
    for first in range(1, n+1):
        for rest in words(n-first):
            yield (first,) + rest


def direct(counts):
    result = Q(0)
    for a in reversed(counts):
        result = (2-result) / (1 << a)
    return Receipt(sum(counts), result)


class ReturnTests(TestCase):
    def test_joins_against_reading_backward(self):
        trials = {w: program(*w) for n in range(1, 8) for w in words(n)}
        self.assertEqual(len(trials), 127)
        for a, left in trials.items():
            self.assertEqual(left.receipt, direct(a))
            self.assertEqual(join(EMPTY, left), join(left, EMPTY))
            for b, right in trials.items():
                ab = join(left, right)
                self.assertEqual(ab.receipt, direct(a+b))
                self.assertEqual(join(ab, digit(2)).receipt, direct(a+b+(2,)))
        for bad in (0, -1, 2.5, True):
            with self.assertRaises(ValueError):
                digit(bad)

    def test_whose_span_can_be_forgotten(self):
        a, b = digit(2), program(1, 1)
        self.assertEqual(a.receipt, b.receipt)
        aa, ab = join(a, a), join(a, b)
        self.assertEqual(aa.receipt, ab.receipt)
        self.assertEqual(aa.receipt.value, Q(3, 8))
        self.assertEqual(join(b, a).receipt.value, Q(5, 8))
        self.assertEqual(join(aa, a).receipt.value, Q(13, 32))
        self.assertEqual(join(ab, a).receipt.value, Q(11, 32))
        self.assertEqual(join(ab, a), join(a, join(b, a)))

    def test_every_six_exchange_input_tape(self):
        # Include tapes no triangle supplies, and compare two independent orders.
        for pairs in product(tuple(product((False, True), repeat=2)), repeat=6):
            ledger = Ledger()
            post = pennies(pairs)
            for pair in pairs:
                slip = ledger.meet(*pair)
                reply, _, _ = next(post)
                self.assertEqual(last_digit(slip), 10 if reply else 6)

    def test_independent_clocks_and_delayed_answers(self):
        for door in (DIDO, MOVED, Q(10, 7), Q(8, 5)):
            tape = appointments(door)
            post = pennies(appointments(door))
            ledger = Ledger()
            origin, expected = Q(1), (None, None)
            for goal, _ in walk(1024):
                # The referee has the rim. No door sees either meeting label.
                def passes(z):
                    return origin < z < goal if origin < goal else z > origin or z < goal

                pair = next(tape)
                self.assertEqual(pair, (passes(ALICE), passes(door)))
                reply, alice, dido = next(post)
                self.assertEqual((alice, dido), expected)
                old = ("departure", ALICE < origin < door)
                new = ("arrival", ALICE < goal < door)
                expected = (new, old) if ledger.dido_first else (old, new)
                slip = ledger.meet(*pair)
                self.assertEqual(ledger.dido_first, reply)
                self.assertEqual(change(slip, ledger.try_tail(2)), Q(-1 if new[1] else 1, 2))
                origin = goal

    def test_a_missing_appointment_rule(self):
        with self.assertRaisesRegex(ValueError, "triangle"):
            appointments(Q(9, 5))
        with self.assertRaisesRegex(ValueError, "tie"):
            next(appointments(Q(3, 2)))

    def test_only_one_old_stop_and_one_identical_new_job(self):
        x, y = Ledger(), Ledger()
        pairs = zip(appointments(), appointments(MOVED))
        for a, b in islice(pairs, 597):
            self.assertEqual(a, b)
            self.assertEqual(x.meet(*a), y.meet(*b))
        a, b = next(pairs)
        self.assertEqual((a, b), ((True, True), (True, False)))
        stop = x.meet(*a)
        self.assertEqual(stop, y.meet(*b))
        self.assertEqual(stop.cost, 2392)
        self.assertEqual(x.try_tail(), y.try_tail())
        self.assertEqual(x.try_tail(2).value - y.try_tail(2).value, Q(1, 2**2392))
        # Keep both visitors fixed before blaming a change in the route.
        a, _ = next(pairs)
        self.assertEqual(change(stop, x.meet(*a)), Q(3, 8))
        self.assertEqual(change(stop, y.meet(*a)), Q(-3, 8))
        self.assertNotEqual(x.dido_first, y.dido_first)

    def test_rebuild_changes_the_order_without_moving_either_door(self):
        original = trace(MOVED)
        replaced = trace(MOVED, rebuild_at=598)
        for a, b in islice(zip(original, replaced), 598):
            self.assertEqual(a, b)
        x, y = next(original), next(replaced)
        self.assertEqual(x[1:], (True, True))
        self.assertEqual(y[1:], (False, True))

    def test_same_meeting_known_on_different_visits(self):
        for door, between in ((DIDO, False), (MOVED, True)):
            post = pennies(appointments(door))
            _, _, dido = next(islice(post, 598, None))
            _, alice, _ = next(post)
            self.assertEqual(dido, ("arrival", between))
            self.assertEqual(alice, ("departure", between))
