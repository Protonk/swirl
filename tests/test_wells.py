"""What can one receiver recover from a timed echo?"""
from pathlib import Path
import runpy
import unittest

from swirl.dido import echo_contacts


class Wells(unittest.TestCase):
    def test_two_routes_one_age(self):
        # The first return through mark 43 in the two seated papers.
        self.assertEqual(echo_contacts(4, 0), 2)
        self.assertEqual(echo_contacts(4, 2), 1)

    def test_admissible_receipts(self):
        # All positive paths fitting the 192-beat shutter, with any
        # nonnegative tally, even beyond the player’s forty relays.
        for distance in range(1, 97):
            for tally in range(193 - 2*distance):
                self.assertEqual(echo_contacts(2*distance+tally, tally), distance)
        for bad in [(4, None), (4, -2), (7, 2), (4, 4), (4, 6), (2.5, 0)]:
            with self.assertRaises(ValueError):
                echo_contacts(*bad)

    def test_portable_copy(self):
        here = Path(__file__).resolve().parents[1] / "figures" / "wells"
        pack = runpy.run_path(str(here / "pack.py"))
        self.assertEqual(pack["OUTPUT"].read_text(encoding="utf8"), pack["standalone"]())
