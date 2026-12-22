"""Predict at receipt, before the shared aperture can be fitted."""
import unittest

from figures.pointing.forecast import Trial, appointments, check
from swirl.dido import pointing_count_forecast, pointing_forecast


class PointingForecast(unittest.TestCase):
    def test_player_rules(self):
        for pair, expected in [((0, 0), 0), ((0, 3), 1), ((4, 0), 1), ((2, 1), 2)]:
            self.assertEqual(pointing_forecast(pair), expected)
        for count, expected in [(0, 0), (1, 1), (2, 2), (53, 2)]:
            self.assertEqual(pointing_count_forecast(count), expected)
        for reply in [(1,), (1, 2, 3), (-1, 2), (1.2, 3), (True, 3)]:
            with self.assertRaises(ValueError):
                pointing_forecast(reply)
        for count in (-1, 1.2, True):
            with self.assertRaises(ValueError):
                pointing_count_forecast(count)

    def test_fresh_loans_over_the_whole_road(self):
        results, witnesses = check()
        self.assertEqual(results[False], {
            "questions": 130196, "lost": 4304, "which": 121590, "loans": 4302,
            "trials": 8604, "actual 0": 592, "actual 1": 936, "actual 2": 7076,
            "letter correct": 6896, "count correct": 7448, "refreshed correct": 7448,
            "refresh changes": 0, "refresh fixes": 0, "refresh spoils": 0, "always both correct": 7076,
            "letter versus refreshed disagree": 856, "letter only versus refreshed": 96,
            "refreshed only versus letter": 648,
            "disagree": 856, "letter and count correct": 6800,
            "letter only": 96, "count only": 648, "neither rule correct": 1060,
        })
        self.assertEqual(results[True], {
            "questions": 130196, "lost": 38106, "which": 71168, "loans": 20922,
            "trials": 41844, "actual 0": 5708, "actual 1": 7872, "actual 2": 28264,
            "letter correct": 28040, "count correct": 34098, "refreshed correct": 34098,
            "refresh changes": 0, "refresh fixes": 0, "refresh spoils": 0, "always both correct": 28264,
            "letter versus refreshed disagree": 11790, "letter only versus refreshed": 2532,
            "refreshed only versus letter": 8590,
            "disagree": 11790, "letter and count correct": 25508,
            "letter only": 2532, "count only": 8590, "neither rule correct": 5214,
        })
        self.assertEqual(witnesses["letter only"],
                         Trial(1, 85, True, 1, (2, 1, 2), (0, 2), 2, (0, 1), 2))
        self.assertEqual(witnesses["count only"],
                         Trial(1, 171, True, 1, (1, 1, 2), (0, 1), 2, (1, 1), 2))
        self.check_accounting(results)

    def check_accounting(self, results):
        for row in results.values():
            self.assertEqual(row["questions"], row["loans"]+row["lost"]+row["which"])
            self.assertEqual(row["trials"], 2*row["loans"])
            self.assertEqual(row["trials"], sum(row["actual "+str(n)] for n in range(3)))
            self.assertEqual(row["letter correct"], row["letter and count correct"]+row["letter only"])
            self.assertEqual(row["count correct"], row["letter and count correct"]+row["count only"])
            self.assertEqual(row["trials"], row["letter and count correct"]+row["letter only"]+
                             row["count only"]+row["neither rule correct"])

            self.assertEqual(row["refreshed correct"]-row["count correct"],
                             row["refresh fixes"]-row["refresh spoils"])
            self.assertEqual(row["refreshed correct"]-row["letter correct"],
                             row["refreshed only versus letter"]-row["letter only versus refreshed"])

    def test_one_extra_footfall_over_the_whole_road(self):
        results, witnesses = check(1)
        self.assertEqual(results[False], {
            "questions": 130196, "lost": 4304, "which": 121590, "loans": 4302,
            "trials": 8604, "actual 0": 876, "actual 1": 958, "actual 2": 6770,
            "letter correct": 6596, "count correct": 7126, "refreshed correct": 7414,
            "refresh changes": 472, "refresh fixes": 320, "refresh spoils": 32,
            "always both correct": 6770, "disagree": 856,
            "letter versus refreshed disagree": 1168, "letter only versus refreshed": 108,
            "refreshed only versus letter": 926, "letter and count correct": 6500,
            "count only": 626, "letter only": 96, "neither rule correct": 1382,
        })
        self.assertEqual(results[True], {
            "questions": 130196, "lost": 38106, "which": 71168, "loans": 20922,
            "trials": 41844, "actual 0": 7028, "actual 1": 7434, "actual 2": 27382,
            "letter correct": 26798, "count correct": 32692, "refreshed correct": 34386,
            "refresh changes": 4812, "refresh fixes": 2972, "refresh spoils": 1278,
            "always both correct": 27382, "disagree": 11790,
            "letter versus refreshed disagree": 12676, "letter only versus refreshed": 2206,
            "refreshed only versus letter": 9794, "letter and count correct": 24336,
            "count only": 8356, "letter only": 2462, "neither rule correct": 6690,
        })
        self.assertEqual(witnesses["count only"],
                         Trial(1, 85, True, 1, (2, 1, 2), (0, 2), 2, (1, 1), 1))
        self.assertEqual(witnesses["letter only"],
                         Trial(1, 171, True, 1, (1, 1, 2), (0, 1), 2, (0, 2), 2))
        self.check_accounting(results)

    def test_170_before_and_after_waiting(self):
        def example(wait):
            for neighbours, matches, trials in appointments(wait):
                if neighbours and matches == 1 and trials[0].start == 2 and trials[0].mark == 170:
                    return trials
            self.fail("the worked appointment must earn a loan")

        for immediate, delayed in zip(example(0), example(1)):
            self.assertEqual(immediate.question, (1, 0, 2))
            self.assertEqual(delayed.question, immediate.question)
            self.assertEqual(immediate.letter, (0, 1))
            self.assertEqual(delayed.letter, immediate.letter)
            self.assertEqual(immediate.current, 0)
            self.assertEqual(delayed.current, 0)
            self.assertEqual(immediate.at_fit, 0)
            self.assertEqual(delayed.at_fit, 1)
            self.assertEqual(immediate.actual, (0, 1))
            self.assertEqual(delayed.actual, (0, 0))
            self.assertEqual(pointing_forecast(immediate.letter), 1)
            self.assertEqual(pointing_count_forecast(immediate.at_fit), 0)
            self.assertEqual(pointing_forecast(delayed.letter), 1)
            self.assertEqual(pointing_count_forecast(delayed.at_fit), 1)


if __name__ == "__main__":
    unittest.main()
