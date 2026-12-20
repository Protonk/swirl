"""The investigator may compare slips. The reader gets only two integers."""

from itertools import islice, product
import unittest

from swirl.after_you import join, move, receipt, replies, spell, write
from swirl.dido import read_letter, read_marks
from swirl.letterpress import BITS, EXTRA, OUTPUT, readings, standalone

LEFT, RIGHT = (3, 5), (5, 3)


def gap(slip):
    return abs(slip[0] - slip[1])


def words(limit):
    for n in range(limit + 1):
        for letters in product("01", repeat=n):
            yield "".join(letters)


class SlipTests(unittest.TestCase):
    def test_after_you(self):
        for opening in LEFT, RIGHT:
            self.assertEqual(list(islice(replies(opening), 3)), [8, 13, 21])
        self.assertEqual(list(replies(join(LEFT, RIGHT))), [])
        for other, expected in ((LEFT, 32), (RIGHT, 34)):
            together = join(move(LEFT), other)
            self.assertEqual(list(islice(replies(together), 2)), [21, expected])
        self.assertIsNone(move(join(move(LEFT), move(RIGHT))))

    def test_one_mark_passes_between_the_plain_gaps(self):
        plain, marked = RIGHT, LEFT
        self.assertIsNone(move((1, 1)))
        self.assertIsNone(move(join(plain, join(marked, (1, 1)))))
        for i in range(1, 101):
            plain = move(plain)
            marked = write("+" if i == 1 else ".", marked)
            self.assertLess(gap(plain), gap(marked))
            self.assertLess(gap(marked), gap(move(plain)))

    def test_make_paper_from_openings(self):
        quiet = join(LEFT, RIGHT)
        scaled = LEFT
        for _ in range(7):
            scaled = join(scaled, LEFT)
        slip = LEFT
        for mark in spell("01101"):
            if mark == "+":
                scaled = join(scaled, quiet)
            scaled = move(scaled)
            slip = write(mark, slip)
            self.assertEqual(scaled, tuple(x * 8 for x in slip))

    def test_lost_positions(self):
        self.assertEqual(write("+.."), (26, 16))
        self.assertEqual(write("+.."), write(".++"))
        self.assertEqual(write("+..", RIGHT), write(".++", RIGHT))
        # A final plus lets two different histories cancel at the join.
        self.assertIsNone(move(join(write("+."), write(".+", RIGHT))))
        self.assertNotEqual(write("+."), write(".+"))

    def test_all_spaced_histories_through_sixteen(self):
        sums, gaps = set(), set()
        for n in range(17):
            for t in product(".+", repeat=n):
                strokes = "".join(t)
                if "++" in strokes or strokes.endswith("+"):
                    continue
                pair = write(strokes)
                self.assertEqual(pair[::-1], write(strokes, RIGHT))
                if n >= 2:
                    self.assertEqual(read_marks(8, 8 + sum(pair)), strokes)
                self.assertNotIn(sum(pair), sums)
                self.assertNotIn(gap(pair), gaps)
                sums.add(sum(pair))
                gaps.add(gap(pair))


class LetterTests(unittest.TestCase):
    def test_without_the_private_receipt(self):
        for my_extra, other, their_extra, total in ((0, "11", 1, 60), (2, "00", 3, 157)):
            a = write(spell("0") + "." * my_extra, LEFT)
            b = write(spell(other) + "." * their_extra, RIGHT)
            joint = join(a, b)
            self.assertEqual(joint, (301, 487))
            kept = receipt(a)
            self.assertEqual(kept, (total, total))
            self.assertIsNone(move(kept))
            self.assertEqual(read_letter(kept[0], next(replies(joint))), other)

    def test_the_same_number(self):
        a = write(spell("0"), LEFT)
        b = write(spell("1") + ".", RIGHT)
        self.assertEqual((a, b), ((23, 37), (107, 66)))
        answer = next(replies(join(a, b)))
        self.assertEqual(answer, 233)
        self.assertEqual(read_letter(sum(a), answer), "1")
        self.assertEqual(read_letter(sum(b), answer), "0")

    def test_every_pair_in_the_browser_plus_empty_letters(self):
        hands = [(word, extra, write(spell(word) + "." * extra))
                 for word in words(BITS) for extra in range(EXTRA + 1)]
        for (x, i, a), (y, j, b) in product(hands, repeat=2):
            public = next(replies(join(a, b[::-1])), None)
            self.assertEqual(public is None, (x, i) == (y, j))
            if public is not None:
                self.assertEqual(read_letter(sum(a), public), y)
                self.assertEqual(read_letter(sum(b), public), x)

    def test_later_work_does_not_erase_the_first_letter(self):
        for first, later in product(words(5), repeat=2):
            posted = write(spell(first), RIGHT)
            evolved = write(spell(later), posted)
            self.assertNotEqual(posted, evolved)
            answer = next(replies(join(LEFT, evolved)))
            self.assertEqual(read_letter(sum(LEFT), answer), first)
        long = "1001" * 100
        current = write(spell(long) + "." * 300)
        self.assertEqual(read_letter(8, sum(current) + 8), long)

    def test_no_guess_from_silence_or_bad_readings(self):
        for pair in ((0, 60), (60, None), (60, True), (60, 40), (60, 61),
                     (60, 60 + sum(write("..."))), (60, 60 + sum(write(".+")))):
            with self.assertRaises(ValueError):
                read_letter(*pair)
        with self.assertRaises(ValueError):
            spell("2")

    def test_offline_edition(self):
        expected = {sum(write(spell(w) + "." * i)): (w, spell(w) + "." * i)
                    for w in words(BITS) if w
                    for i in range(EXTRA + 1)}
        self.assertEqual(readings(), expected)
        self.assertEqual(len(expected), (2**(BITS+1)-2)*(EXTRA+1))
        page = OUTPUT.read_text(encoding="utf-8")
        self.assertEqual(page, standalone())
        self.assertNotIn("<script src=", page)
        self.assertNotIn("<link rel=", page)
