"""Try every legal change away from the bell. No inversion counts here."""

from itertools import product
import unittest

from swirl.dido import agreement_after_silence


def quiet_successors(word, door):
    for i in range(len(word)):
        if i == door:
            continue
        predecessor, successor = word[i - 1], word[(i + 1) % len(word)]
        if predecessor != successor and word[i] != predecessor:
            yield word[:i] + (predecessor,) + word[i + 1:]


class BellTests(unittest.TestCase):
    def test_silent_records(self):
        for door in range(3):
            # Carry the answer from the instant of the cut, even after
            # two settings have led to the same present switch sequence.
            possible = set()
            for a, b, c in product((0, 1), repeat=3):
                word = tuple(x for t in (a, b, c) for x in (t, 1 - t, t))
                possible.add((a == b == c, word))
            for ticks in range(14):
                with self.subTest(door=door, ticks=ticks):
                    answers = {a for a, _ in possible}
                    if not answers:
                        with self.assertRaises(ValueError):
                            agreement_after_silence(door, ticks)
                        break
                    expected = answers.pop() if len(answers) == 1 else None
                    self.assertIs(agreement_after_silence(door, ticks), expected)
                    possible = {(a, new) for a, old in possible
                                for new in quiet_successors(old, door)}
            else:
                self.fail("fourteen quiet ticks without exhausting the orders")

    def test_record_format(self):
        for door, ticks in ((-1, 0), (3, 0), (0, -1), (1, 8.5)):
            with self.assertRaises(ValueError):
                agreement_after_silence(door, ticks)
