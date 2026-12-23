import unittest
import importlib.util
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "notes" / "fifty-five" / "replay.py"
spec = importlib.util.spec_from_file_location("fifty_five_replay", path)
replay = importlib.util.module_from_spec(spec)
spec.loader.exec_module(replay)


class FiftyFive(unittest.TestCase):
    def test_one_use_and_bypass_have_same_delivery_and_stock(self):
        one, bypass, _, _, _ = replay.demonstrations()
        self.assertEqual(one.table_uses, 1)
        self.assertEqual(bypass.table_uses, 0)
        self.assertEqual(one.final, ((30, 55), (110, 195)))
        self.assertEqual(one.final, bypass.final)
        self.assertEqual(one.speech, (195,))
        self.assertEqual(one.speech, bypass.speech)
        self.assertEqual(one.states[1], ((30, 55), (55, 30), (55, 55)))

    def test_two_uses_and_zero_use_route_on_same_six_slips(self):
        _, _, two, mixed, none = replay.demonstrations()
        self.assertEqual(mixed.table_uses, 1)
        self.assertEqual(two.final, mixed.final)
        self.assertEqual(two.speech, mixed.speech)
        self.assertEqual(two.initial, replay.OPENING6)
        self.assertEqual(two.table_uses, 2)
        self.assertEqual(none.table_uses, 0)
        self.assertEqual(two.final, ((110, 195), (195, 110)))
        self.assertEqual(two.final, none.final)
        self.assertEqual(two.speech, (195, 195))
        self.assertEqual(two.speech, none.speech)

    def test_guarded_non_table_join_is_refused(self):
        with self.assertRaises(ValueError):
            replay.run((replay.A, replay.E),
                       (("join", replay.A, replay.E),), guard=True)


if __name__ == "__main__":
    unittest.main()
