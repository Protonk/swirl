"""Who needs a distinction, and where can a later reader find it?"""
from itertools import combinations, product
import unittest

from notes.appointment import three
from notes.discovery import check as trial
from swirl import dido, slips


def determines(record, answers):
    return all(x != y or a == b for (x, a), (y, b)
               in combinations(zip(record, answers), 2))


def words(s):
    """Every actual solo word up to the next hold, with no new guest."""
    result = []
    while not three.held(s):
        moved = slips.move(s)
        if moved is None:
            break
        result.append(sum(s))
        s = moved
    return tuple(result)


class Discovery(unittest.TestCase):
    def test_live_and_allowed(self):
        for s in (*trial.OFFERS, trial.P, trial.Q, slips.join(trial.P, trial.Q)):
            self.assertTrue(three.held(s))
        for offer, opposite in zip(trial.OFFERS, trial.CHOICES):
            for choice in trial.CHOICES:
                payment = trial.attach(offer, choice)
                if choice == opposite:
                    self.assertIsNone(payment)
                else:
                    self.assertFalse(three.held(payment.ready))
                    self.assertEqual(slips.move(payment.ready), payment.returned)
                    self.assertEqual(payment.word, sum(payment.ready))

    def test_three_real_readers(self):
        pooled = set()
        for read, order in trial.READERS:
            for s in trial.OFFERS:
                self.assertIsNotNone(trial.attach(s, order[read(s)]))
            pooled.update((x, y) for x, y in combinations(trial.OFFERS, 2)
                          if read(x) == read(y))
        self.assertEqual(pooled, set(combinations(trial.OFFERS, 2)))

    def test_every_binary_design(self):
        designs = list(trial.designs())
        self.assertEqual(len(designs), 12)
        self.assertEqual(len({tuple(order[b] for b in bits)
                              for bits, order, _ in designs}), 6)
        enough = 0
        for bits, order, payments in designs:
            traces = [words(p.ready) for p in payments]
            calls = [p.word for p in payments]
            self.assertEqual([t[0] for t in traces], calls)
            self.assertEqual(len(set(calls)), 2)
            self.assertEqual(len(set(zip(bits, calls))), 3)
            for fact in product((False, True), repeat=3):
                self.assertEqual(determines(bits, fact) and determines(traces, fact),
                                 len(set(fact)) == 1)
            # A different channel lets the reader see which side moved.
            sides = [p.returned[0] == p.word for p in payments]
            self.assertEqual(len(set(zip(sides, calls))), 3)
            self.assertEqual(len({(p.reserve, p.word) for p in payments}), 3)
            enough += len(set(zip(bits, (w % 2 for w in calls)))) == 3
        self.assertEqual(enough, 8)

    def test_both_answers_must_arrive(self):
        self.assertEqual([trial.read_twice(o) for o in trial.OFFERS],
                         [(False, True, False), (True, False, False), (True, True, True)])
        for x, y in [(None, True), (False, None), (False, False)]:
            with self.assertRaises(ValueError):
                dido.already_joined(x, y)

    def test_the_actual_second_operation(self):
        for s, after in zip(trial.OFFERS, [
            ((110, 85),), ((140, 76), trial.Q), ((195, 110), trial.Q)
        ]):
            stock = (slips.join(s, trial.P), trial.Q)
            self.assertEqual(list(three.actions(stock, False)), [(after, None)])
        self.assertEqual([words(trial.later(o).ready) for o in trial.OFFERS],
                         [(195, 305), (140, 216, 356), (195, 305)])

    def test_all_the_stock(self):
        histories = list(trial.histories())
        self.assertEqual(len(histories), 8)
        delayed = tuple(map(trial.later, trial.OFFERS))
        self.assertEqual([choices for choices, paid in histories if paid == delayed],
                         [('PQ', 'P', 'P')])
        self.assertEqual([p.reserve for p in delayed], [(), (trial.Q,), (trial.Q,)])
        # Three distinct actions can let the first word reveal everything.
        full = [choices for choices, paid in histories if len({p.word for p in paid}) == 3]
        self.assertEqual(len(full), 2)

    def test_different_stock_beats_the_lower_bound(self):
        extra = (4, 3)
        self.assertTrue(three.held(extra))
        self.assertEqual([trial.pay((slips.join(s, extra),)).word for s in trial.OFFERS],
                         [62, 92, 147])

    def test_fourth_arrival_can_defeat_every_payment(self):
        extra = (89, 51)
        self.assertTrue(three.held(extra))
        payments = (trial.P, trial.Q, slips.join(trial.P, trial.Q))
        results = [slips.join(extra, payment) for payment in payments]
        self.assertEqual(results, [(123, 72), (144, 81), (178, 102)])
        self.assertTrue(all(three.held(s) for s in results))
        for choice in trial.CHOICES:
            self.assertIsNone(trial.attach(extra, choice))
