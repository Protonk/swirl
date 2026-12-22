"""Finite checks for the five-word Agnesi covered-hand listener."""

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest

from swirl import dido, slips


_source = Path(__file__).resolve().parents[1] / "notes/return-road/agnesi.py"
_spec = spec_from_file_location("return_road_agnesi", _source)
agnesi = module_from_spec(_spec)
_spec.loader.exec_module(agnesi)


def _larger_coordinate(pair):
    return 0 if pair[0] > pair[1] else 1


def _meet(a, b):
    """Check from the hidden states whether the prejoin maxima meet."""
    first_a, first_b = sum(a), sum(b)
    state_a, state_b = slips.move(a), slips.move(b)
    chosen = dido.agnesi_extra(first_a, first_b)
    if chosen == 0:
        state_a = slips.move(state_a)
    else:
        state_b = slips.move(state_b)
    return _larger_coordinate(state_a) == _larger_coordinate(state_b)


class AgnesiReplayTests(unittest.TestCase):
    def test_examples_and_reader(self):
        opposite = agnesi.replay((1, 2), (2, 1))
        aligned = agnesi.replay((1, 2), (1, 2))
        self.assertEqual(opposite, (3, 3, 5, 13, 21))
        self.assertEqual(aligned, (3, 3, 5, 13, 20))
        self.assertTrue(dido.agnesi_aligned(opposite))
        self.assertFalse(dido.agnesi_aligned(aligned))
        self.assertIsNone(dido.agnesi_aligned(aligned[:4]))

    def test_h_threshold_and_turning_one_or_both(self):
        pairs = [(p, q) for p in range(1, 9) for q in range(1, 9)
                 if p != q]
        for a in pairs:
            for b in pairs:
                h_a = Fraction(a[1] ** 2, a[0] ** 2 + a[1] ** 2)
                h_b = Fraction(b[1] ** 2, b[0] ** 2 + b[1] ** 2)
                self.assertNotEqual(h_a, Fraction(1, 2))
                self.assertNotEqual(h_b, Fraction(1, 2))
                # The extra move flips the selected slip's larger coordinate,
                # so contact maxima meet when the opening sides differ.
                expected = (h_a > Fraction(1, 2)) != (h_b > Fraction(1, 2))
                self.assertEqual(_meet(a, b), expected)

                # Turning exactly one slip crosses the half threshold and
                # reverses the verdict. Turning both preserves it.
                self.assertNotEqual(_meet((a[1], a[0]), b), expected)
                self.assertNotEqual(_meet(a, (b[1], b[0])), expected)
                self.assertEqual(_meet((a[1], a[0]), (b[1], b[0])), expected)

                words = agnesi.replay(a, b)
                self.assertEqual(len(words), 5)
                self.assertEqual(dido.agnesi_aligned(words), expected)

    def test_four_word_silence_witness(self):
        a, b = (1, 2), (2, 1)
        after_a, after_b = slips.move(a), slips.move(b)
        self.assertEqual((sum(a), sum(b)), (3, 3))
        self.assertEqual((after_a, after_b), ((3, 2), (2, 3)))
        joined = slips.join(after_a, after_b)
        self.assertEqual(joined, (5, 5))
        self.assertIsNone(slips.move(joined))


if __name__ == "__main__":
    unittest.main()
