import math
import unittest
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from unittest.mock import Mock

from swirl.cards import changes, count_laws, fair_windows, first_total_collision, paired_windows
from swirl.clocks import bent, dial_lap, disk_ratio, independent_counts, payment, rounded_span_law
from swirl.clocks import shared_counts, walk
from swirl.dido import estimate_stride, sliding_count_variance, squared_errors_from_total, squared_red_error
from swirl.laws import convolve, variance


class CoveredDialTests(unittest.TestCase):
    def test_two_laps_decode_every_start(self):
        first = (6, 4, 2)
        record = ((0, False), (1, False), (0, False))
        self.assertEqual([s for s in range(12) if dial_lap(s, first) == record], [3, 4, 5])
        transcripts = set()
        for start in range(12):
            report = dial_lap(start, first)
            followup = (8, 2, 2) if report[1][0] else (2, 2, 8)
            transcripts.add((report, dial_lap(start, followup)))
        self.assertEqual(len(transcripts), 12)


class CardTests(unittest.TestCase):
    def test_weighted_means_and_variances(self):
        for length in range(1, 11):
            paired_flash_var = Fraction(length, 8) + Fraction(length % 2, 16)
            for windows, flash_mean, red_var, flash_var in (
                (paired_windows, Fraction(3 * length, 4), Fraction(1, 4), paired_flash_var),
                (fair_windows, Fraction(length, 2), Fraction(length, 4), Fraction(length, 4)),
            ):
                for law, mean, var in zip(count_laws(windows(length)),
                                          (Fraction(length, 2), flash_mean), (red_var, flash_var)):
                    self.assertEqual(sum(law.values()), 1)
                    self.assertEqual(sum(n*p for n, p in law.items()), mean)
                    self.assertEqual(variance(law), var)

    def test_ordered_changes_without_cards_or_offset(self):
        for length in range(1, 9):
            for _, cards, _ in fair_windows(length):
                observed = changes(cards)
                actual = Fraction(cards[1:].count("R")) - Fraction(length, 2)
                self.assertEqual(squared_red_error(observed), actual**2)
        self.assertEqual(changes("RRB"), changes("BBR"))
        self.assertEqual(squared_red_error(()), 0)

    def test_red_discrepancy_is_an_endpoint_difference(self):
        for length in range(1, 11):
            for offset, cards, _ in paired_windows(length):
                def balance(site):
                    if site % 2 != offset:
                        return 0
                    return Fraction(1 if cards[site] == "R" else -1, 2)

                actual = Fraction(cards[1:].count("R")) - Fraction(length, 2)
                self.assertEqual(actual, balance(length) - balance(0))

    def test_total_only_and_disclosed_offset_against_all_histories(self):
        for length in range(1, 11):
            possible = defaultdict(set)
            for offset, cards, _ in paired_windows(length):
                flashes = sum(changes(cards))
                loss = (Fraction(cards[1:].count("R")) - Fraction(length, 2))**2
                possible[flashes, offset].add(loss)
                possible[flashes, None].add(loss)
            for flashes in range(length + 1):
                for offset in (None, 0, 1):
                    self.assertEqual(squared_errors_from_total(length, flashes, offset),
                                     possible[flashes, offset])
        self.assertIsNone(first_total_collision(1))
        length, total, decks = first_total_collision(2)
        self.assertEqual((length, total), (2, 1))
        self.assertEqual({row[2] for row in decks}, {0, 1})

    def test_player_tapes_are_fair_and_paired(self):
        opposite = str.maketrans("RB", "BR")
        for size in range(1, 6):
            marginals = defaultdict(Counter)
            opposite_mass = 0
            for offset, cards, weight in paired_windows(2 * size - 1):
                alice, dido = cards[::2], cards[1::2]
                marginals[offset, "Alice"][alice] += weight
                marginals[offset, "Dido"][dido] += weight
                if offset == 0:
                    self.assertEqual(dido, alice.translate(opposite))
                else:
                    self.assertEqual(dido[:-1], alice[1:].translate(opposite))
                if alice[0] != dido[0]:
                    opposite_mass += weight
            # These joint masses include the probability 1/2 of the offset.
            expected = {"".join(w): Fraction(1, 2**(size + 1))
                        for w in product("RB", repeat=size)}
            for marginal in marginals.values():
                self.assertEqual(marginal, expected)
            self.assertEqual(opposite_mass, Fraction(3, 4))

    def test_covariances_in_the_sign_spectrum(self):
        for lag in range(9):
            correlation = sum((1 if cards[0] == cards[-1] else -1) * weight
                              for _, cards, weight in paired_windows(lag))
            expected = {0: 1, 1: Fraction(-1, 2)}.get(lag, 0)
            self.assertEqual(correlation, expected)


class RulerTests(unittest.TestCase):
    def test_worked_moves_and_knots(self):
        self.assertEqual(list(walk(4)), [(Fraction(3, 2), 0), (Fraction(9, 8), 1),
                                         (Fraction(27, 16), 0), (Fraction(81, 64), 1)])
        for t, height in ((0, 0), (Fraction(2, 3), Fraction(2, 3)),
                          (Fraction(3, 4), Fraction(5, 6)), (1, 1)):
            self.assertEqual(bent(t), height)
        theta = math.log2(1.5)
        a, b, c = [math.log2(x) for x, _ in list(walk(4))[1:]]
        self.assertAlmostEqual(payment(bent(a), bent(b), 0), 2 / 3)
        self.assertAlmostEqual(payment(bent(b), bent(c), 1), 2 * theta - 2 / 3)

    def test_every_stretch_of_a_96_move_walk(self):
        theta = math.log2(1.5)
        phases = [0]
        errors = [0]
        arrivals = [0]
        for index, (position, turn) in enumerate(walk(96), 1):
            t = math.log2(position)
            issued = payment(bent(phases[-1]), bent(t), turn)
            errors.append(errors[-1] + issued - theta)
            phases.append(t)
            if turn:
                arrivals.append(index)
        for end, t in enumerate(phases):
            for start in range(end):
                delta = errors[end] - errors[start]
                s = phases[start]
                self.assertAlmostEqual(delta, (bent(t) - t) - (bent(s) - s))
                self.assertLessEqual(abs(delta), 1 / 12 + 1e-12)
        for end in arrivals:
            self.assertAlmostEqual(errors[end], 0)


class EchoTests(unittest.TestCase):
    def test_rounding_law_and_independent_interval_sums(self):
        self.assertEqual(rounded_span_law(2),
                         {1: Fraction(1, 6), 2: Fraction(2, 3), 3: Fraction(1, 6)})
        for stride in (Fraction(4, 3), Fraction(math.log2(2.5))):
            unit = rounded_span_law(stride)
            independent = {0: 1}
            for m in range(1, 10):
                shared = rounded_span_law(m * stride)
                independent = convolve(independent, unit)
                for law in (shared, independent):
                    self.assertEqual(sum(law.values()), 1)
                    self.assertEqual(sum(k*v for k, v in law.items()), m * stride)
                self.assertEqual(variance(shared), Fraction(1, 3))
                self.assertEqual(variance(independent), Fraction(m, 3))
                if m == 1:
                    self.assertEqual(shared, independent)

    def test_adjacent_intervals_use_one_reading_at_the_join(self):
        rho = math.log2(2.5)
        rng = Mock()
        rng.random.side_effect = [0.25, 0.5, 0.5, 0.5, 0.5]
        tape = list(shared_counts(3, rho, rng))
        self.assertEqual(tape, [2, 1, 1])
        self.assertEqual(estimate_stride(tape), Fraction(4, 3))
        self.assertEqual(sliding_count_variance(tape, 2), 0.25)

        # Two separate one-interval experiments, each with its own phase.
        rng.random.side_effect = [0.25, 0.5, 0.5, 0.75, 0.2, 0.9]
        self.assertEqual(list(independent_counts(2, rho, rng)), [2, 1])


class DiskTests(unittest.TestCase):
    def test_disk_areas_and_large_radius_limit(self):
        for k in range(4):
            for radius in (3, 7, 12):
                inner = radius - k * math.log(2)
                self.assertAlmostEqual(disk_ratio(radius, k),
                                       (math.cosh(inner) - 1) / (math.cosh(radius) - 1))
            self.assertAlmostEqual(disk_ratio(1000, k), 2**(-k))
        self.assertEqual(disk_ratio(math.log(2), 1), 0)
