import unittest
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, inf

from swirl.cards import changes, fair_windows, paired_windows
from swirl.dido import DialFilm, card_arithmetic, final_lamp_reading, product_answers, red_counts
from swirl.dido import red_counts_from_total
from swirl.prime_history import Dial, NEW_DEPARTURE, PARITY_LAMP, SEVEN, TWELVE
from swirl.prime_history import bounded_histories, calibrate_after_silence, factors, insert_pointer_after_doubles
from swirl.prime_history import replay, seven_exponent_law


class RedArithmeticTests(unittest.TestCase):
    def test_both_deals_all_tapes_totals_and_colour_reveals(self):
        for length in range(10):
            for deal, windows in (("paired", paired_windows), ("independent", fair_windows)):
                tapes, totals = defaultdict(set), defaultdict(set)
                for offset, cards, _ in windows(length):
                    tape, n = changes(cards), cards[1:].count("R")
                    self.assertEqual(red_counts(tape, cards[0]), {n})
                    tapes[tape].add(n)
                    totals[sum(tape), None].add(n)
                    totals[sum(tape), offset].add(n)
                for tape, counts in tapes.items():
                    self.assertEqual(red_counts(tape), counts)
                    self.assertEqual(len({gcd(n, length) for n in counts}), 1)
                    if length % 2 == 0:
                        self.assertEqual(len({n % 2 for n in counts}), 1)
                    if deal == "paired" and length % 2:
                        self.assertEqual(counts, {length // 2, length // 2 + 1})
                for total in range(-1, length + 2):
                    for offset in ((None, 0, 1) if deal == "paired" else (None,)):
                        self.assertEqual(red_counts_from_total(length, total, deal, offset),
                                         totals[total, offset])

    def test_arithmetic_against_hidden_factorizations_and_zero_convention(self):
        for length in range(1, 9):
            truths = defaultdict(lambda: defaultdict(set))
            for _, cards, _ in fair_windows(length):
                tape, n = changes(cards), cards[1:].count("R")
                fs = factors(n) if n else {}
                answers = truths[tape]
                answers["divisible"].add(n % 6 == 0)
                answers["coprime"].add(gcd(n, 6) == 1)
                answers["valuation"].add(fs.get(2, 0) if n else inf)
                answers["prime"].add(sum(fs.values()) == 1)
                answers["prime_power"].add(len(fs) == 1)
            for tape, answers in truths.items():
                self.assertEqual(card_arithmetic(red_counts(tape), 6, 2), dict(answers))
        self.assertEqual(card_arithmetic({0, 1}, 1, 3), {
            "divisible": {True}, "coprime": {True}, "valuation": {0, inf},
            "prime": {False}, "prime_power": {False}})
        self.assertEqual(red_counts(()), {0})

    def test_small_collisions_and_arbitrarily_large_valuation_gap(self):
        self.assertEqual(changes("RBB"), changes("BRR"))
        self.assertEqual(red_counts((1, 0)), {0, 2})
        self.assertEqual(red_counts_from_total(2, 1, "paired"), {0, 1, 2})
        self.assertEqual(red_counts_from_total(2, 1, "paired", 0), {0, 2})
        self.assertEqual(red_counts_from_total(2, 1, "paired", 1), {1})
        for p, e in ((2, 10), (3, 4), (5, 3)):
            tape = (1,) * (2 * p**e + 1)
            counts = red_counts(tape)
            self.assertEqual(counts, {p**e, p**e + 1})
            self.assertEqual(card_arithmetic(counts, p, p)["valuation"], {0, e})

    def test_paired_valuation_variance_conditioned_on_each_tape(self):
        for p, e in ((2, 1), (3, 1), (2, 2)):
            length = 2 * p**e + 1
            masses = defaultdict(lambda: defaultdict(Fraction))
            for _, cards, weight in paired_windows(length):
                n = cards[1:].count("R")
                masses[changes(cards)][factors(n).get(p, 0)] += weight
            for law in masses.values():
                self.assertEqual(set(law), {0, e})
                self.assertEqual(law[0], law[e])
                self.assertEqual(sum(weight * (k - Fraction(e, 2))**2 for k, weight in law.items())
                                 / sum(law.values()), Fraction(e**2, 4))


class MultiplicationDialTests(unittest.TestCase):
    def test_every_frame_in_short_protocols_including_impossible_films(self):
        self.assertEqual(TWELVE.orders, (4, 6, 12))
        for strokes in ((), (2,), (None, 2), (None, None, 2), (2, None, None)):
            possible = {run.film for run in bounded_histories(TWELVE, strokes, 0, 1)}
            for frames in product(tuple(product((False, True), repeat=3)), repeat=len(strokes)):
                film = DialFilm(TWELVE.orders, strokes, frames)
                if film in possible:
                    self.assertTrue(product_answers(film, 0).allows(1))
                else:
                    with self.assertRaises(ValueError):
                        product_answers(film)

    def test_all_compatible_cut_products_through_36_against_physical_replays(self):
        for dial in (TWELVE, Dial(8, (0, 1, 2, 4), ((0, 1), (0, 2), (0, 3)))):
            for strokes in ((), (None,), (None, 2, None), (2, None, 3), (None, None, 2, 3)):
                films = {run.film for run in bounded_histories(dial, strokes, 0, 1)}
                for cut in range(len(strokes) + 1):
                    scored = defaultdict(set)
                    for run in bounded_histories(dial, strokes, cut, 36):
                        scored[run.film].add(run.products[cut])
                    for film in films:
                        answers = product_answers(film, cut)
                        counts = scored[film]
                        self.assertEqual({n for n in range(1, 37) if answers.allows(n)}, counts)
                        if not counts:
                            self.assertGreater(answers.common_divisor, 36)
                            continue
                        self.assertEqual(answers.common_divisor, min(counts))
                        self.assertTrue(all(n % answers.common_divisor == 0 for n in counts))
                        for p in (2, 3, 5):
                            low, high = answers.valuations(p)
                            pure = answers.power_exponents(p)
                            for n in counts:
                                exponent = factors(n).get(p, 0)
                                self.assertGreaterEqual(exponent, low)
                                self.assertTrue(high is None or exponent <= high)
                            for e in range(1, 7):
                                predicted = pure is not None and pure[0] <= e and (
                                    pure[1] is None or e <= pure[1])
                                self.assertEqual(predicted, answers.allows(p**e))

    def test_a_merger_and_a_silent_second_tick_read_the_previous_choice(self):
        expected = {2: (True, False, False), 3: (False, True, False), 5: (False,) * 3}
        for m, frame in expected.items():
            run = replay(TWELVE, (None, 2), (m,))
            self.assertEqual(run.film.lamps, ((False,) * 3, frame))
            cut = product_answers(run.film, 1)
            self.assertEqual([a for a in expected if cut.allows(a)], [m])
        quiet = product_answers(replay(TWELVE, (None, 2), (5,)).film, 1)
        self.assertTrue(all(quiet.allows(n) == (gcd(n, 6) == 1) for n in range(1, 100)))
        prefix = product_answers(replay(TWELVE, (None,), (2,)).film)
        self.assertTrue(all(prefix.allows(n) for n in expected))
        # Without a printed second instruction a later merger still rules out earlier 3.
        free = product_answers(replay(TWELVE, (None, None), (2, 2)).film, 1)
        self.assertEqual((free.common_divisor, free.valuations(3)), (1, (0, 0)))
        self.assertTrue(free.allows(1) and free.allows(2))
        first, second = (replay(TWELVE, (None, None), word) for word in ((1, 4), (2, 2)))
        self.assertEqual(first.film, second.film)
        self.assertEqual(first.products[-1], second.products[-1])
        self.assertEqual(product_answers(first.film).common_divisor, 4)
        self.assertEqual((factors(first.multipliers[1])[2], factors(second.multipliers[1])[2]), (2, 1))

    def test_identical_actual_positions_promise_and_arbitrarily_long_suffix(self):
        for suffix in ((), (1, 3, 5), (2, 7, 3) * 20):
            strokes = (None, 2) + (None,) * len(suffix)
            two, fourteen = (replay(TWELVE, strokes, (m,) + suffix) for m in (2, 14))
            self.assertEqual(two.positions, fourteen.positions)
            self.assertEqual(two.film, fourteen.film)
            self.assertNotEqual(factors(two.products[1]), factors(fourteen.products[1]))
        film = replay(TWELVE, (None, 2), (2,)).film
        cut = product_answers(film, 1)
        self.assertEqual(cut.common_divisor, 2)
        for n in range(1, 240):
            self.assertEqual(cut.allows(n), n % 2 == 0 and gcd(n // 2, 6) == 1)
        self.assertEqual(cut.valuations(2), (1, 1))
        self.assertEqual(cut.valuations(3), (0, 0))
        self.assertEqual(cut.valuations(7), (0, None))
        self.assertEqual(cut.power_exponents(2), (1, 1))
        self.assertIsNone(cut.power_exponents(7))
        self.assertEqual(product_answers(film).power_exponents(2), (2, 2))

    def test_resources_have_different_readings_and_costs(self):
        for m in (2, 3, 14):
            self.assertEqual(replay(PARITY_LAMP, (None,), (m,)).film.lamps[0][-1], m % 2 == 0)
            self.assertEqual(replay(NEW_DEPARTURE, (None,), (m,)).film.lamps[0][0], m % 2 == 0)
            self.assertEqual(replay(SEVEN, (None, 2), (m,)).film.lamps[1], (m % 7 == 0,))
            self.assertEqual(calibrate_after_silence(m, 1).multipliers, (m, 2))
        self.assertEqual(calibrate_after_silence(6, 1).multipliers, (6, 1))
        six, twelve = (replay(TWELVE, (None, 2), (m,)) for m in (6, 12))
        self.assertEqual(six.positions[-1], twelve.positions[-1])
        for run, expected in ((six, False), (twelve, True)):
            self.assertEqual(final_lamp_reading(iter(run.film.lamps), latch_ab=True),
                             ((True, True, True), expected))
            self.assertEqual(final_lamp_reading(iter(run.film.lamps), latch_ab=False),
                             ((True, True, True), None))

    def test_prime_instructions_and_the_time_a_new_pointer_is_inserted(self):
        two, five = (replay(TWELVE, (2, 2, None), (m,)) for m in (2, 5))
        self.assertEqual(two.positions, five.positions)
        self.assertEqual(two.film, five.film)
        self.assertEqual((two.products[-1], five.products[-1]), (8, 20))
        self.assertTrue(insert_pointer_after_doubles(2))
        self.assertFalse(insert_pointer_after_doubles(5))
        for m in (2, 5):
            early = replay(PARITY_LAMP, (2, 2, None), (m,))
            self.assertEqual([row[-1] for row in early.film.lamps], [True, True, True])

    def test_off_dial_primes_and_saturation(self):
        strokes = (None, 5, None, 2)
        run = replay(TWELVE, strokes, (2, 3))
        answers = product_answers(run.film, 2)
        self.assertEqual(answers.valuations(5), (1, None))
        for p in (5, 7, 11):
            for e in range(1, 5):
                scaled = replay(TWELVE, strokes, (2 * p**e, 3))
                self.assertEqual(run.film, scaled.film)
                self.assertTrue(answers.allows(scaled.products[2]))
        left, right = (replay(TWELVE, (12,) + (None,) * 9, (m,) * 9) for m in (1, 2))
        self.assertEqual(left.positions, right.positions)
        self.assertEqual(factors(right.products[-1])[2] - factors(left.products[-1])[2], 9)

    def test_visible_thresholds_telescope_and_hidden_valuation_keeps_growing(self):
        tower = Dial(8, (0, 4, 2, 1), ((0, 1), (0, 2), (0, 3)))
        run = replay(tower, (None,) * 6, (1, 2, 3, 4, 2, 2))
        frames = ((False, False, False),) + run.film.lamps
        heights = tuple(sum(row) for row in frames)
        gains = [sum(new and not old for old, new in zip(before, after))
                 for before, after in zip(frames, frames[1:])]
        self.assertEqual(heights, tuple(min(3, factors(n).get(2, 0)) for n in run.products))
        for start in range(len(heights)):
            for end in range(start, len(heights)):
                self.assertEqual(sum(gains[start:end]), heights[end] - heights[start])
        n = 24
        left, right = (replay(TWELVE, (None, 2) * n, (m,) * n) for m in (2, 14))
        self.assertEqual(left.positions, right.positions)
        self.assertEqual((factors(left.products[-1]).get(7, 0), factors(right.products[-1])[7]), (0, n))

    def test_variance_requires_a_law(self):
        for n in range(1, 8):
            for reuse, expected in ((False, Fraction(n, 4)), (True, Fraction(n*n, 4))):
                law = seven_exponent_law(n, reuse)
                self.assertEqual(sum(law.values()), 1)
                self.assertEqual(sum(k * mass for k, mass in law.items()), Fraction(n, 2))
                self.assertEqual(sum((k - Fraction(n, 2))**2 * mass for k, mass in law.items()),
                                 expected)


if __name__ == "__main__":
    unittest.main()
