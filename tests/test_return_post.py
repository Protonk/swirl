import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).resolve().parents[1] / "notes" / "return-post" / "replay.py"
spec = importlib.util.spec_from_file_location("return_post_replay", path)
replay = importlib.util.module_from_spec(spec)
spec.loader.exec_module(replay)


class ReturnPost(unittest.TestCase):
    def test_opposite_stopped_slips_make_usable_post(self):
        histories, states, words, *_ = replay.demonstrations()
        self.assertEqual(len(histories), 6)
        self.assertTrue(all(sorted(words) == [195, 195, 305, 305]
                            for words, _ in histories))
        self.assertEqual(states[-1], ((1000, 1800),))
        self.assertEqual(words, (1800,))

    def test_same_opening_all_calls_and_final_slip(self):
        (a, heard), (b, other) = replay.free_start(True), replay.free_start(False)
        self.assertEqual(a[0], b[0])
        self.assertEqual(a[-1], b[-1])
        self.assertEqual(heard, other)
        self.assertEqual(heard, (195, 305, 195, 305, 1800))
        self.assertTrue(any(replay.TABLE in stock for stock in a))
        self.assertFalse(any(replay.TABLE in stock for stock in b))

    def test_import_and_repeated_description(self):
        self.assertEqual(replay.route(((1000, 800),), (("move", (1000, 800)),))[1], (1800,))
        with self.assertRaises(ValueError):
            replay.transition(((305, 195),), "join", (305, 195), (305, 195), guard=False)

    def test_early_visitor_bypasses_table_with_same_final_call(self):
        *_, bypass, words, same, same_words = replay.demonstrations()
        self.assertEqual(bypass[-1], ((1000, 1800),))
        self.assertEqual(words, (1800,))
        self.assertEqual(same[-1], ((610, 390),))
        self.assertEqual(same_words, (195, 195, 305, 305))


if __name__ == "__main__":
    unittest.main()
