"""Exact finite controls for the covered echo clock in notebook F."""

import unittest
from collections import Counter
from fractions import Fraction as Q
from itertools import accumulate, product
from math import floor, log2
from random import Random
from unittest.mock import Mock

import zero_post
from clocks import rounded_span_law
from dido import delayed_echo_score, echo_spread, extreme_joins, first_echo_gap
from dido import penny_bound, shared_stride_range, third_echo_score
from echo_joins import Join, deliver, joins, receiver, reports, switch_chance
from experiments import variance


def pairs(u, p, face):
    """Integrate out the private switch, retaining both bits at this cut."""
    for first, mass in enumerate((1-u, u)):
        q = switch_chance(p, first, face)
        for second, weight in enumerate((1-u, u)):
            chance = mass * (q*weight + (1-q)*(first == second))
            if chance:
                yield first, second, chance


def tape_law(width, x, stride, p, d=None, totals=False, ends=False):
    """Enumerate all faces and all bit pairs, merging matching partial histories."""
    size = d or 0
    histories = {(faces, None, ()): Q(1, 2**size)
                 for faces in product((0, 1), repeat=size)}
    for j in range(width+1):
        base = floor(x + j*stride)
        phase = x + j*stride - base
        options = {s: list(pairs(phase, p, s)) for s in (None, 0, 1)}
        following = Counter()
        for (faces, previous, word), mass in histories.items():
            for first, second, chance in options[faces[0] if faces else None]:
                # Rotate the queue. A changed bit necessarily wrote the new face.
                next_faces = faces
                if faces:
                    face = second if first != second else faces[0]
                    next_faces = faces[1:] + (face,)
                record = word
                if j and (not ends or j in (1, width)):
                    record += (base + first - previous,)
                    if totals:
                        record = (sum(record),)
                following[next_faces, base+second, record] += mass*chance
        histories = following
    law = Counter()
    for (_, _, word), mass in histories.items():
        law[word[0] if totals else word] += mass
    return law


def prefix_spread(tape):
    """Independent brute force including overlapping windows."""
    sums = list(accumulate(tape, initial=0))
    for width in range(1, len(sums)):
        totals = [b-a for a, b in zip(sums, sums[width:])]
        yield max(totals)-min(totals)


class CoveredClockTests(unittest.TestCase):
    def test_pencil_tape_and_late_identification(self):
        # At the first join the second reading rounds up after the first rounded down.
        # The same tape results if the next join also rereads but stays low.
        for new in (False, True):
            rng = Mock()
            rng.random.side_effect = ([0, .9, .9, 0, 0, .99] +
                                      ([0, .99] if new else [.9]) + [0, .9, 0, .9])
            history = list(joins(4, log2(2.5), .5, rng, origin=.25))
            self.assertEqual(history, [Join(1, 1, False), Join(1, 2, True),
                                       Join(2, 2, new), Join(5, 5, False), Join(6, 6, False)])
            self.assertEqual(list(reports(history)), [0, 0, 3, 1])
        self.assertEqual(shared_stride_range([0, 0]), (0, 1))
        self.assertEqual(extreme_joins([0, 0]), {})
        self.assertIsNone(shared_stride_range([0, 0, 3]))
        self.assertEqual(extreme_joins([0, 0, 3]), {1: -1, 2: 0})
        self.assertEqual(first_echo_gap([0, 0, 3, 1]), (0, 2, 2, 0, 4))
        for word in product(range(4), repeat=2):
            self.assertIsNotNone(shared_stride_range(word))

    def test_shared_stride_is_a_strict_intersection(self):
        for word in product(range(4), repeat=5):
            region = shared_stride_range(word)
            sums = list(accumulate(word, initial=0))
            if region:
                rate = sum(region)/2
                intercepts = [s-j*rate for j, s in enumerate(sums)]
                self.assertLess(max(intercepts) - min(intercepts), 2)
            # At this fixed stride all changes of allowed intercept occur
            # at multiples of 1/3. Try one interior point in every cell.
            rate = Q(4, 3)
            exists = any(all(abs(s-j*rate-Q(i, 6)) < 1 for j, s in enumerate(sums))
                         for i in range(-5, 6, 2))
            self.assertEqual(exists, region is not None and region[0] < rate < region[1])

    def test_first_gap_scores_the_first_prefix_at_any_width(self):
        for tape in product(range(4), repeat=6):
            expected = next((j for j in range(1, 7) if max(prefix_spread(tape[:j])) >= 4), None)
            gap = first_echo_gap(iter(tape))
            self.assertEqual(gap and gap.b + gap.width, expected)
            if gap:
                a, b, m, u, v = gap
                self.assertEqual((u, v), (sum(tape[a:a+m]), sum(tape[b:b+m])))
                self.assertGreaterEqual(abs(u-v), 4)
            self.assertEqual([echo_spread(tape, m) for m in range(1, 7)],
                             list(prefix_spread(tape)))

    def test_zero_rate_and_illegal_setup(self):
        for d in (None, 1, 3):
            cuts = list(joins(80, Q(4, 3), 0, Random(12), pennies=d, origin=Q(1, 7)))
            self.assertTrue(all(not c.reread and c.incoming == c.outgoing for c in cuts))
            self.assertIsNone(first_echo_gap(reports(cuts)))
        for p, d in ((.75, 1), (1, 0), (-.5, None)):
            with self.assertRaises(ValueError):
                list(joins(10, 1, p, Random(1), pennies=d))


class PennyClockTests(unittest.TestCase):
    def test_actual_order_and_endpoint_balance_on_every_subinterval(self):
        for d in (1, 2, 5):
            seed = 100+d
            rng = Random(seed)
            faces = [rng.randrange(2) for _ in range(d)]
            x, stride = Q(1, 9), Q(9, 7)
            cuts = list(joins(40, stride, Q(1, 2), Random(seed), pennies=d, origin=x))
            readings = []
            for j, cut in enumerate(cuts):
                position = x+j*stride
                readings.append(faces.count(0) + cut.incoming-position)
                self.assertEqual(cut.reread, cut.incoming-floor(position) == faces[j % d])
                if cut.reread:
                    faces[j % d] = cut.outgoing-floor(position)
                else:
                    self.assertEqual(cut.incoming, cut.outgoing)
            tape = list(reports(cuts))
            for b in range(1, len(cuts)):
                for a in range(b):
                    self.assertEqual(sum(tape[a:b])-stride*(b-a), readings[b]-readings[a])
            for j, jump in extreme_joins(tape).items():
                self.assertEqual(cuts[j].incoming-cuts[j].outgoing, jump)

    def test_full_law_and_first_variance_difference(self):
        x, stride = Q(1, 11), Q(4, 3)
        for d in (1, 2, 3):
            for p in (Q(1, 4), Q(1, 2)):
                fresh = tape_law(d+1, x, stride, p)
                self.assertEqual(sum(fresh.values()), 1)
                self.assertEqual(tape_law(d+1, x, stride, p, d), fresh)
                free = tape_law(d+2, x, stride, p, totals=True)
                kept = tape_law(d+2, x, stride, p, d, totals=True)
                w = [(x+j*stride) % 1 for j in range(d+3)]
                w = [u*(1-u) for u in w]
                self.assertEqual(variance(free), w[0]+w[-1]+2*p*sum(w[1:-1]))
                self.assertEqual(variance(free)-variance(kept), 8*p*p*w[1]*w[d+1])
                self.assertGreater(variance(free), variance(kept))

    def test_support_extremes_at_both_floor_values(self):
        # For widths 1..8 these phases lie strictly inside opposite floor cells.
        for m in range(1, 9):
            for p, d in ((0, None), (Q(1, 2), None), (Q(1, 2), 1), (Q(1, 2), 3)):
                left, right = [tape_law(m, x, Q(22, 17), p, d, totals=True)
                               for x in (Q(1, 34), Q(33, 34))]
                spread = max(right)-min(left)
                self.assertEqual(spread, 3 if not p else 2*min(m, d+1 if d else m)+1)
                if d:
                    self.assertEqual(penny_bound(spread), min(m-1, d))


class HalfMinuteTests(unittest.TestCase):
    """The half-mark clock of Penny For Your Thoughts? has a fair bit at every cut."""

    def test_longest_match_and_first_impossible_run(self):
        for d in range(1, 6):
            free = tape_law(d+1, Q(1, 2), 1, Q(1, 2))
            self.assertEqual(tape_law(d+1, Q(1, 2), 1, Q(1, 2), d), free)
            self.assertEqual(free[(0,)*(d+1)], Q(1, 4*8**d))
            kept = tape_law(d+2, Q(1, 2), 1, Q(1, 2), d, totals=True)
            self.assertEqual(kept[0], 0)
            free = tape_law(d+2, Q(1, 2), 1, Q(1, 2), totals=True)
            self.assertEqual(free[0], Q(1, 4*8**(d+1)))
            self.assertEqual(variance(free), Q(d+3, 4))

    def test_two_outside_zeros_and_the_post(self):
        # Enumerate Alice's actual readings. The paper instead tracks labels.
        for d in (None, 1, 2, 3, 4, 5):
            for k in range(1, 11):
                law = tape_law(k+2, Q(1, 2), 1, Q(1, 2), d, ends=True)
                same = Q(1, 2**(1+k//d)) if d and k % d == 0 else 0
                self.assertEqual(law[0, 0], (1-same)/16)

        # Sum the first ten possible returns and price the geometric tail.
        for d, answer in enumerate((Q(1, 18), Q(45, 784), Q(71, 1200)), 1):
            lost = sum(Q(n*d, 2**(n*d+1))*Q(1, 2**(n+1)) for n in range(1, 11))
            z = Q(1, 2**(d+1))
            tail = d*z**11 * (11-10*z) / (4*(1-z)**2)
            self.assertEqual((1-lost-tail)/16, answer)


class DelayedEchoTests(unittest.TestCase):
    def test_negative_covariance_by_gap_and_unspent_remainder(self):
        x, stride, p = Q(1, 11), Q(4, 3), Q(1, 4)
        u = [(x+j*stride) % 1 for j in range(8)]
        w = [v*(1-v) for v in u]
        for d in (None, 1, 2, 3):
            total, remaining = 0, p*w[1]
            for gap in range(1, 7):
                law = tape_law(gap+2, x, stride, p, d, ends=True)
                self.assertEqual(sum(law.values()), 1)
                amount = sum((stride-a)*(b-stride)*mass for (a, b), mass in law.items())
                if d and gap % d == 0:
                    self.assertEqual(amount, remaining*4*p*w[gap+1])
                    remaining *= 1-4*p*w[gap+1]
                else:
                    self.assertEqual(amount, 0)
                total += amount
                self.assertEqual(total+remaining, p*w[1])

    def test_dido_selects_two_counts_and_leaves_the_clock_running(self):
        tape = list(joins(40, Q(22, 17), .5, Random(9), pennies=2))
        counts = list(reports(tape))
        take = receiver(iter(tape))
        # Two pairs of width three consume six intervals at stage one.
        delayed_echo_score(1, take)
        # Stage two asks for four of width three, then four of width four.
        left = [counts[j] for j in (6, 9, 12, 15, 18, 22, 26, 30)]
        right = [counts[j] for j in (8, 11, 14, 17, 21, 25, 29, 33)]
        expected = sum((Q(sum(left), 8)-a)*b for a, b in zip(left, right))/4
        self.assertEqual(delayed_echo_score(2, take), expected)
        self.assertEqual(take(0), counts[34])

    def test_undated_delivery_and_score_for_every_short_mask(self):
        tape = [2, 0, 2, 1, 1, 3, 0, 1]
        for mask in product((False, True), repeat=len(tape)):
            rng = Mock()
            rng.random.side_effect = [0 if bit else .75 for bit in mask]
            kept = list(deliver(iter(tape), .5, rng))
            self.assertEqual(kept, [v for v, bit in zip(tape, mask) if bit])
            n = len(kept)-2
            if n <= 0:
                with self.assertRaises(ValueError):
                    third_echo_score(kept)
                continue
            mean = Q(sum(kept[:-2]), n)
            expected = sum((mean-a)*b for a, b in zip(kept, kept[2:]))/n
            self.assertEqual(third_echo_score(iter(kept)), expected)

    def test_two_more_deliveries_mix_the_exact_gap_laws(self):
        x, stride, p, q = Q(1, 11), Q(4, 3), Q(1, 4), Q(2, 3)
        # Given the opening delivery, sum masks through the next five intervals.
        # Omit masks in which the third letter still has not arrived.
        gaps = Counter()
        for mask in product((False, True), repeat=5):
            delivered = [i for i, arrives in enumerate(mask) if arrives]
            if len(delivered) >= 2:
                gap = delivered[1]
                gaps[gap] += q**len(delivered) * (1-q)**(5-len(delivered))
        self.assertEqual(set(gaps), {1, 2, 3, 4})

        def w(t):
            return (t % 1)*(1-t % 1)

        for d in (None, 1, 2, 3):
            amount = Counter()
            for word, mass in tape_law(6, x, stride, p, d).items():
                for gap, weight in gaps.items():
                    amount[gap] += mass*weight*(stride-word[0])*(word[gap+1]-stride)
            expected = Counter()
            if d:
                remaining = p*w(x+stride)
                for gap in range(d, 5, d):
                    portion = remaining*4*p*w(x+(gap+1)*stride)
                    expected[gap] = gap*q*q*(1-q)**(gap-1)*portion
                    remaining -= portion
            self.assertEqual(dict(amount), {k: expected[k] for k in range(1, 5)})
            if d:
                self.assertGreater(sum(amount.values()), 0)


class ZeroPostTests(unittest.TestCase):
    def test_integration_rule(self):
        rule = list(zero_post.integration_rule())
        for degree in range(20):
            self.assertEqual(sum(w*x**degree for x, w in rule), Q(1, degree+1))
        lo, hi = zero_post.stride_bounds()
        self.assertLess(zero_post.STRIDE, lo)
        self.assertLess(lo, hi)
        self.assertLess(hi, zero_post.STRIDE + zero_post.EPSILON)

    def test_against_every_raw_word(self):
        x, stride = Q(3, 4), Q(13, 10)
        for p, d in ((Q(0), 0), (Q(1, 2), 0), (Q(1, 2), 3)):
            # Use the original full-tape enumerator, including both sides
            # of cut zero. Apply the post only after all nine slips exist.
            expected = Counter()
            for word, mass in tape_law(9, x, stride, p, d or None).items():
                if word[0]:
                    expected[tuple(c for c in word if c)[:3]] += mass
            self.assertEqual(zero_post.triple_mass(x, stride, p, d), expected)

    def test_three_clocks(self):
        stride = zero_post.STRIDE
        shared = zero_post.arrivals(stride, 0)
        free = zero_post.arrivals(stride, Q(1, 2))
        pocket = zero_post.arrivals(stride, Q(1, 2), 3)
        one = rounded_span_law(stride)
        kept = 1 - one[0]
        for law, result in ((shared, '0.02291547420998'), (free, '0.00815026087236'),
                            (pocket, '0.00819690915841')):
            self.assertEqual(sum(law.values()), 1)
            for i in range(3):
                counts = Counter()
                for word, mass in law.items():
                    counts[word[i]] += mass
                self.assertEqual(counts, {c: one[c]/kept for c in (1, 2, 3)})
            self.assertEqual(zero_post.decimal(zero_post.score(law), zero_post.SCORE_ERROR), result)
        gap = zero_post.pair_11(free) - zero_post.pair_11(pocket)
        self.assertEqual(gap*kept, zero_post.lost_word(stride))
        self.assertGreater(gap, 2*zero_post.MASS_ERROR)
        self.assertEqual(set(free), set(product((1, 2, 3), repeat=3)))
        self.assertEqual(set(pocket), set(free) - {(3, 3, 3)})
        self.assertGreater(min(free.values()), zero_post.MASS_ERROR)
        self.assertGreater(min(pocket.values()), zero_post.MASS_ERROR)
        distance = zero_post.check_bet(free, pocket)
        self.assertEqual(zero_post.decimal((1+distance)/2, zero_post.MASS_ERROR),
                         '0.50004778707541')


if __name__ == "__main__":
    unittest.main()
