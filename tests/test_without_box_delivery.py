from importlib import import_module
from itertools import permutations
from unittest import TestCase

replay = import_module("notes.without-box.delivery")


class ArithmeticDelivery(TestCase):
    def test_three_original_contacts(self):
        rows = list(replay.runs(replay.ORIGINALS))
        self.assertEqual([r.words for r in rows],
                         [(36, 56), (36, 56), (23, 36, 59, 108, 173)])
        cuts = list(replay.runs(replay.ORIGINALS, 36))
        self.assertEqual(cuts[2].stock, (("X", (6, 7)), ("YZ", (23, 36))))
        self.assertEqual(cuts[0].stock, (("XYZ", (36, 20)),))
        self.assertEqual(cuts[1].stock, cuts[0].stock)

    def test_prejoined_arms(self):
        table = ("AB", replay.meet(replay.ARMS[0][1], replay.ARMS[1][1]))
        self.assertEqual(table[1], (56, 56))
        rows = list(replay.runs(replay.ORIGINALS + (table,), 204))
        self.assertEqual([r.words for r in rows],
                         [(36, 56, 204), (36, 56, 204), (23, 36, 59, 108, 173)])
        self.assertEqual(rows[-1].stock, (table, ("XYZ", (173, 108))))

    def test_open_arms_bypass_table_and_one_original(self):
        rows = list(replay.runs(replay.ORIGINALS + replay.ARMS, 204))
        hits = [r for r in rows if 204 in r.words]
        bypass = [r for r in hits if not any(s[-1] == (56, 56) for s in r.steps)]
        self.assertEqual((len(rows), len(hits), len(bypass)), (1087, 13, 3))
        self.assertCountEqual([r.words for r in hits], [(36, 56, 204)] * 12 + [(125, 204)])
        self.assertEqual(sum(r.stock == (("ABXYZ", (204, 112)),) for r in hits), 12)
        full = [r for r in bypass if r.words == (36, 56, 204)]
        self.assertEqual(len(full), 2)
        self.assertTrue(all(r.stock == (("ABXYZ", (204, 112)),) for r in full))
        self.assertEqual(list(replay.runs(full[0].stock))[0].words, (316,))
        other = next(r for r in bypass if r.words == (125, 204))
        self.assertEqual(other.stock, (("Y", (4, 3)), ("ABXZ", (131, 204))))
        next_rows = list(replay.runs(other.stock))
        self.assertEqual(len(next_rows), 1)
        self.assertEqual(next_rows[0].words, (335,))
        self.assertEqual(next_rows[0].stock, (("ABXYZ", (339, 207)),))

    def test_relay_needs_each_real_pair(self):
        first = ((21, 35), (35, 21))
        second = ((3, 313), (313, 3))
        self.assertEqual(list(replay.relay((36, 56), [first, second])), [
            ((204, 316), (204, 316)), ((1152, 1784), (1152, 1784)),
        ])
        with self.assertRaises(ValueError):
            replay.serve((36, 56), second)
        with self.assertRaises(ValueError):
            replay.serve((59, 36), first)

    def test_tables_wait_together_without_a_release_signal(self):
        guest = ("Z", (36, 56))
        tables = tuple((letter, replay.meet((3, b-3), (b-3, 3)))
                       for letter, b in zip("ABC", (56, 316, 1784)))
        for order in permutations(tables):
            rows = list(replay.runs((guest,) + order))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0].words, (204, 316, 1152, 1784, 6504, 10072))
            self.assertEqual(rows[0].stock, (("ABCZ", (6504, 10072)),))
        row, = replay.runs((guest, tables[0], tables[2]))
        self.assertEqual(row.words, (204, 316))
        self.assertCountEqual(row.stock, [tables[2], ("AZ", (204, 316))])

    def test_the_next_call_can_have_the_same_parity(self):
        for d in range(3, 31, 3):
            for e in range(3*d+1, 4*d):
                if e % 3 == 0:
                    continue
                stock = (("X", (2*d, e-d)), ("Y", (e-2*d, d)), ("Z", (2*d, e)))
                n = 3*e + 2*d
                rows = list(replay.runs(stock, n))
                self.assertEqual([r.words for r in rows], [(n,), (n,), (2*e+d, n)])
                b = n + 2*e
                after = [sum(r.stock[-1][1]) for r in rows]
                self.assertEqual(after, [b, b, b+d])
                self.assertEqual(after[0] % 2 == after[-1] % 2, d % 2 == 0)
                self.assertTrue(all(replay.ordinary(r.stock[-1][1]) for r in rows))
                self.assertEqual(replay.serve((n, b), ((3, b-3), (b-3, 3)))[1],
                                 (n + 3*b, n + 5*b))
