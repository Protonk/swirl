"""Calibrate Dido using the two possible visit counts without telling her which."""

from unittest import TestCase

from swirl.dido import meeting_penny
from growth.appointments import adaptive, fixed, play, words
from growth.turn import PERIOD, history, rider


class PennyTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = list(words())

    def test_an_actual_rider(self):
        for sign in (1, -1):
            for copies in (1, 2):
                readings = list(rider(list(history(sign < 0, copies, 3*PERIOD))[:-1]))
                visits = [t for t, (home, _) in enumerate(readings[:PERIOD]) if home]
                for s, k, start, word in self.rows:
                    if (s, k) != (sign, copies):
                        continue
                    live = readings[visits[start]:]
                    for n in range(1, 2*len(visits)+1):
                        self.assertEqual(meeting_penny(live, n), word[n-1])
                    for n in range(160):
                        self.assertEqual(word[n], word[n % (2*len(visits))])

    def test_three_reads(self):
        self.assertEqual(len(self.rows), 52)
        self.assertFalse(adaptive(self.rows, 2, 320))
        self.assertFalse(adaptive(self.rows, 3, 24))
        self.assertTrue(adaptive(self.rows, 3, 25))
        schedules = set()
        heads = set()
        for sign, k, start, word in self.rows:
            verdict, dates = play(word)
            self.assertEqual(verdict, sign)
            schedules.add(dates)
            if not any(word[i-1] for i in dates):
                heads.add(k)
        self.assertEqual(heads, {1, 2})
        self.assertEqual(schedules, {(1,6,16), (1,6,11), (1,15,25), (1,15,16)})

    def test_commit_before_the_first_look(self):
        self.assertEqual(list(fixed(self.rows, 3, 160)), [])
        self.assertEqual(list(fixed(self.rows, 4, 31)), [(1,15,30,31), (1,16,30,31)])
        heads = {"HHHH", "HHHT", "HHTH", "THHH", "THHT", "THTT", "TTHT"}
        for sign, _, _, word in self.rows:
            observed = "".join("HT"[word[i-1]] for i in (1,16,30,31))
            self.assertEqual(observed in heads, sign == 1)
