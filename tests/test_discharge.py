import unittest

from growth import discharge as d


class SixDoors(unittest.TestCase):
    def test_permutation_and_fixed_mark_linearity(self):
        for live in (True, False):
            for mark in range(64):
                for word in range(64):
                    after, sent = d.gate(mark, word, live)
                    self.assertEqual(mark ^ after, sent if live else 0)
                    self.assertEqual(d.gate(after, sent, live, undo=True), (mark, word))
                    if not live:
                        for i in range(6):
                            alone = d.gate(mark, 1 << i, False)[1]
                            self.assertEqual(d.gate(mark, word ^ (1 << i), False)[1],
                                             sent ^ alone)

    def test_back_through_seams_and_belt(self):
        post = d.Ink(255, (0, 2, d.BELT-1))
        post.head = d.BELT-1
        post.mail = {0: 63, d.CENTRE: 1, d.SIDE-1: 11}
        post.ink = {0: 0}
        initial = post.mail.copy(), post.ink.copy(), post.head
        sent = [post.step() for _ in range(90)]
        for expected in reversed(sent):
            self.assertEqual(post.step(undo=True), expected)
        self.assertEqual(initial, (post.mail, post.ink, post.head))

    def test_control(self):
        self.assertEqual(d.audit(77, 16, False), (None, (16285, 9199, 0)))
        self.assertEqual(d.audit(77, 16), (20, (16027, 30313, 39319)))
        for k, gap in ((0, 1), (255, 64)):
            self.assertEqual(d.audit(k, gap, False)[1][2], 0)

    def test_waiting_one_more(self):
        for gap in range(1, 65):
            advance = 4 if gap < 30 else (11 if gap < 34 else 2)
            t = gap + advance
            self.assertEqual(d.audit(77, gap, steps=t+1)[0], t, gap)
        for gap, word, mark in [(33, 9, 51), (34, 1, 59)]:
            p = d.mounted(gap)
            for _ in range(gap+2):
                p.step()
            self.assertEqual(p.mail[d.CENTRE+2], word)
            self.assertEqual(p.ink[d.CENTRE+2], mark)


class Witness(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = d.census()

    def test_all_512_belts(self):
        self.assertEqual(len(self.rows), d.STEPS)
        self.assertEqual(self.rows[0], list(d.record(d.STEPS)))
        self.assertEqual(self.rows[0], list(d.record(d.BELT-1)))
        self.assertEqual([d.mistakes(self.rows, t) for t in (146, 147, 148)],
                         [[16], [], [17]])
        self.assertEqual([t for t in range(d.STEPS)
                          if not d.mistakes(self.rows, t)
                          and len({r[t][3] for r in self.rows}) > 1], [147])
        self.assertEqual([i for i, r in enumerate(self.rows) if r[147][3]],
                         [i for i in range(1, 17) if i != 8])

    def test_exception_and_silence(self):
        self.assertEqual([t for t, row in enumerate(self.rows[8]) if row[2]], list(range(96, 136)))
        silent, late = self.rows[0], self.rows[17]
        self.assertTrue(all(a[0] == b[0] and not a[0][0] for a, b in zip(silent, late)))
        self.assertFalse(silent[148][3])
        self.assertTrue(late[148][3])

    def test_two_roads(self):
        base, changed = self.rows[16], list(d.record(16, True))
        self.assertTrue(all(x[0] == y[0] for x, y in zip(base, changed)))
        self.assertEqual([t for t, row in enumerate(base[:148]) if row[0][0]], [104])
        self.assertEqual(base[147][1:], (12, True, True))
        self.assertEqual(changed[147][1:], (8, True, False))
        self.assertTrue(all(x[1] == y[1] for x, y in zip(base[:147], changed)))
        post = d.mounted(16)
        for _ in range(145):
            self.assertNotIn(d.OTHER, post.mail)
            post.step()
        self.assertIn(d.OTHER, post.mail)

    def test_the_bit_being_read(self):
        # A alone can be the first departure to disagree. Once the first
        # difference has occurred we make no claim of identical histories.
        self.assertEqual(d.first_departure(16), (221, 32, 16))
        other = list(d.record(16, steps=222, flip_a=True))
        self.assertEqual(other[147][1:], (12, False, True))
        self.assertEqual(other[221][0][:2], (16, 16))
        self.assertEqual(d.first_departure(8), (136, 8, 4))
        self.assertEqual(d.first_departure(15), (140, 4, 2))
