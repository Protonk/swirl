"""One preparation. Compare every printed prefix with direct substitution."""

from fractions import Fraction as Q
from itertools import product
from unittest import TestCase

from growth.one_flow import (NARROW, WIDE, coefficients, error_rate, expose,
                             horizon, moment, prepare)
from growth.return_flow import digit, program
from swirl.dido import read_grid


def action(words):
    steps = sum(words, ())
    value = Q(0)
    for a in reversed(steps):
        value = (2-value)/(1 << a)
    return value, Q((-1)**len(steps), 1 << sum(steps))


class ShearTests(TestCase):
    def test_independent_jobs(self):
        examples = ((1,), (2,), (1, 1), (2, 1))
        for n in (1, 2, 3):
            for jobs in product(examples, repeat=n):
                field = prepare(*(program(*job) for job in jobs))
                raw = coefficients(field)
                self.assertEqual({raw[k] for k in field.references}, {1})
                for j in range(n):
                    expected = action(jobs[:j+1])
                    self.assertEqual((raw[field.values[j]], raw[field.spans[j]]), expected)
                    self.assertEqual(field.values[j].cost, sum(map(sum, jobs[:j+1])))
                self.assertLessEqual(4*horizon(field)*sum(map(abs, field.middle.values())), 1)
                self.assertEqual(horizon(field)*error_rate(field),
                                 Q(1, 8 << field.spans[-1].cost))
                correct = [n for j in range(len(jobs)) for n in action(jobs[:j+1])]
                for weights in (NARROW, WIDE, (0, 0, 1)):
                    got = [x for _, _, _, x in expose(field, weights, weights)]
                    self.assertEqual(got, correct)

    def test_a_shared_mean_date(self):
        a = prepare(digit(2), digit(2), digit(2))
        b = prepare(digit(2), program(1, 1), digit(2))
        self.assertEqual(horizon(a), horizon(b))
        self.assertEqual(horizon(b), Q(1, 22720100424840000))
        # Change a single conjugate pair, without altering a vertical input.
        self.assertEqual(a.vertical, b.vertical)
        self.assertEqual([abs(s) for s in a.middle if a.middle[s] != b.middle[s]], [81, 81])
        self.assertEqual([moment(WIDE, i)/moment(NARROW, i) for i in range(3)],
                         [1, 1, Q(13, 11)])
        p, q, r = [[x for _, _, _, x in exp] for exp in
                   (expose(a), expose(b), expose(b, WIDE, NARROW))]
        self.assertEqual(p[::2], [Q(1, 2), Q(3, 8), Q(13, 32)])
        self.assertEqual(q[::2], [Q(1, 2), Q(3, 8), Q(11, 32)])
        self.assertEqual(r[::2], p[::2])
        self.assertEqual(r[1::2], q[1::2])
        self.assertNotEqual(r[1::2], p[1::2])
        self.assertEqual([x for _, _, _, x in expose(a, NARROW, WIDE)][::2], q[::2])

    def test_grid_holds_off_at_a_tie(self):
        self.assertIsNone(read_grid(Q(3, 8), Q(1, 2), 2))
        self.assertIsNone(read_grid(Q(-1, 2), Q(-3, 8), 2))
        self.assertEqual(read_grid(Q(-1, 2), Q(-2, 5), 2), Q(-1, 2))
        with self.assertRaises(ValueError):
            moment((0, 0, 0), 3)
        with self.assertRaises(ValueError):
            prepare()
