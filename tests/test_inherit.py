from importlib import import_module
import unittest
from itertools import product

inherit = import_module("notes.without-box.inherit")


class InheritedBox(unittest.TestCase):
    def test_no_arithmetic_table(self):
        for start, count in zip(inherit.starts(), (29, 4)):
            cuts = list(inherit.cuts(inherit.initial(start)))
            self.assertEqual(len(cuts), count)
            self.assertTrue(all(a != b for cut in cuts for _, (a, b) in cut))

    def test_local_contact_and_reuse(self):
        box = inherit.Box((0, 0, 0))
        w, v, _ = [s for _, s in inherit.initial(inherit.starts()[0])]
        with self.assertRaises(ValueError):
            box.lodge(w)
        box.discard()
        with self.assertRaises(ValueError):
            box.contact()
        bit, w = inherit.pay_and_read(box, w)
        self.assertEqual(bit, 1)
        box.lodge(inherit.meet(w, v))
        with self.assertRaises(ValueError):
            box.lodge(w)
        bit, w = box.contact()
        self.assertEqual((bit, w), (0, (7414, 12026)))
        with self.assertRaises(ValueError):
            box.contact()
        self.assertEqual(inherit.pay_and_read(box, w), (0, (19440, 12026)))

    def test_mailbox_replay_is_indistinguishable(self):
        # Old zero replayed before any work versus a new genuine zero.
        replayed = (0,)
        w, v = [s for _, s in inherit.initial(inherit.starts()[1])]
        box = inherit.Box((0, 0, 0))
        box.discard()
        _, w = inherit.pay_and_read(box, inherit.meet(w, v))
        real, _ = inherit.pay_and_read(box, w)
        self.assertEqual(replayed, (real,))
        # A naked mark cannot satisfy the local holder contact.
        with self.assertRaises(ValueError):
            box.contact()

    def test_arbitrary_pending_old_prefix(self):
        for n in range(6):
            for prefix in product((0, 1), repeat=n):
                old = inherit.OldChannel(prefix)
                box = inherit.Box((0, 0, 0))
                box.discard()
                heard = tuple(old.deliver() for _ in prefix)
                self.assertEqual(heard, prefix)
                with self.assertRaises(ValueError):
                    box.contact()
                _, w = inherit.initial(inherit.starts()[0])[0]
                bit, _ = inherit.pay_and_read(box, w)
                self.assertEqual(bit, 1)

    def test_early_visitor_no_working_slip(self):
        words, s = inherit.early_visitor()
        self.assertEqual(words, (15, 23, 46, 72, 118))
        self.assertEqual(s, (72, 118))
        for start in inherit.starts():
            _, w = inherit.initial(start)[0]
            t = inherit.ordinary(w)
            self.assertTrue(t is None or sum(w) % 2 == 1)

    def test_repaired_stops_after_reading(self):
        box = inherit.Box((0, 0, 0))
        box.discard()
        w, v = [s for _, s in inherit.initial(inherit.starts()[1])]
        bit, w = inherit.pay_and_read(box, inherit.meet(w, v))
        self.assertEqual(bit, 1)
        bit, w = inherit.pay_and_read(box, w)
        self.assertEqual((bit, w), (0, (11780, 7251)))
        self.assertIsNone(inherit.ordinary(w))


if __name__ == "__main__":
    unittest.main()
