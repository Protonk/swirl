"""Independent checks of the two clocks and the listener's information."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import islice, product
import unittest

from swirl import tabanrng as taba
from swirl.clocks import walk
from swirl.dido import hear_answers, history_from_waits


class TabanrngTests(unittest.TestCase):
    def test_against_multiplication(self):
        # The bin uses integer powers of Eve's exact mantissa, no logarithm.
        for bins in (1, 7, 16):
            for (v, carry), row in zip(walk(200), taba.ticks(200, bins=bins)):
                step = v**bins
                index = (step.numerator // step.denominator).bit_length()-1
                self.assertEqual(row, (carry, index))

    def test_first_choices(self):
        tape = list(islice(taba.appointments(taba.answers()), 43))
        self.assertEqual([t for t, _ in tape[:10]], [2,3,5,7,12,17,29,41,53,94])
        self.assertEqual(tape[-1], (79335, 0))
        for t, bit in tape:
            # floor(t log2(3/2)) from the size of the exact power.
            self.assertEqual(bit, (3**t).bit_length() - (3**(t-1)).bit_length() - 1)

    def test_every_prefix_and_its_reflection(self):
        for bits in product((0, 1), repeat=9):
            r = taba.witness(bits)
            dated = list(taba.appointments(bits))
            self.assertEqual(tuple(islice(taba.read_witness(r), 9)), bits)
            for t, bit in dated:
                self.assertEqual(bit, int(r*t)-int(r*(t-1)))
            self.assertEqual(taba.witness([1-v for v in bits]), 1-r)
            self.assertEqual([t for t, _ in dated],
                             [t for t, _ in taba.appointments(1-v for v in bits)])
            # For a word of length nine the tenth *date* is already fixed.
            times = {t for t, _ in taba.appointments(bits+(0,))}
            stop = max(times)
            probes = []
            def hear(t):
                if t > stop:
                    return None
                probes.append(t)
                return t in times
            seen = list(hear_answers(hear, bits[0]))
            self.assertEqual([(t, b) for t, b, _ in seen], dated)
            self.assertEqual(len(probes), 8)
            self.assertEqual(probes, [2*v[0]-u[0] for u,v in zip(dated,dated[1:])])

    def test_silence_is_observed(self):
        # Both have the question at 3. One next knocks at 4, one at 5.
        self.assertEqual(list(hear_answers(lambda t: None, 1)), [(2,1,2)])
        self.assertEqual(list(hear_answers(lambda t: False if t==4 else None, 1)),
                         [(2,1,2), (3,0,4)])
        self.assertEqual(list(hear_answers(lambda t: True if t==4 else None, 1)),
                         [(2,1,2), (3,1,4)])

    def test_late_arrival(self):
        for word in product((0,1), repeat=10):
            times = [t for t,_ in taba.appointments(word)]
            for n, (a,b,c) in enumerate(zip(times, times[1:], times[2:]), 2):
                # Dido's units need not be the launch clock's units.
                answer = history_from_waits(Fraction(b-a, 7), Fraction(c-b, 7))
                if word[n-2] == word[n-1]:
                    self.assertIsNone(answer)
                else:
                    self.assertEqual(answer, bytes(v ^ word[0] for v in word[:n]))
        with self.assertRaises(ValueError):
            history_from_waits(7, 5)

    def test_one_lost_knock_invents_a_past(self):
        real = list(islice(taba.appointments(taba.answers()), 8))
        self.assertEqual([t for t, _ in real[-4:]], [12, 17, 29, 41])
        other = history_from_waits(5, 24)  # erase tick 29
        self.assertEqual(len(other), 9)
        self.assertEqual([t for t,_ in taba.appointments(other + bytes([0]))][-3:],
                         [24, 29, 53])

    def test_last_three_knocks_of_the_long_run(self):
        bits = bytes(islice(taba.answers(), 65090))
        a,b,c = [t for t,_ in islice(taba.appointments(bits), 65087, 65090)]
        self.assertEqual(history_from_waits(b-a, c-b), bytes(v ^ bits[0] for v in bits[:-1]))

    def test_no_credit_for_future_answers(self):
        bits = iter((1, 0, 0, 1))
        self.assertEqual(list(taba.ticks(4, word=bits)), [(0,0), (1,0), (0,0), (1,0)])
        self.assertEqual(next(bits), 0)
        with self.assertRaises(ValueError):
            list(taba.ticks(5, word=[1,0]))
        with self.assertRaises(ValueError):
            list(taba.ticks(3, word=[1,0], bins=2))
        self.assertEqual(list(taba.ticks(0, word=[])), [])
        self.assertEqual(list(islice(taba.read_witness(Fraction(1, 2)), 4)), [1,0,0,0])

    def test_disjoint_words(self):
        self.assertEqual(taba.pairs([1]+[0]*14+[1]+[1]*15), {(128,1):1})
        self.assertEqual(taba.pairs([1]+[0]*14+[1]+[1]*15, 1), {(0,3):1})
        self.assertEqual(taba.pairs([1]*15), {})

    def test_against_independent_dials(self):
        # Directly read turn and sector at each date, including exact ties.
        for x,y in [(Fraction(3,7), Fraction(5,11)), (Fraction(1,2), Fraction(8,15))]:
            for k in range(1, 18):
                def first(turn):
                    def reading(v):
                        return int(v), int((v*k + turn) % k)
                    return next((i for i in range(1, 24) if reading(i*x)!=reading(i*y)), None)
                self.assertEqual(taba.dial_dates(taba.read_witness(x), taba.read_witness(y), k, 23),
                                 (first(0), first(Fraction(1,2))))

    def test_agreeing_past(self):
        trial = taba.trial()
        a, b = trial['eve'], trial['shared']
        self.assertEqual(a[:44], b[:44])
        self.assertNotEqual(a[44], b[44])
        self.assertEqual(taba.witness(a, through=190536), taba.witness(b, through=190536))
        # A second one-sector dial cannot expose the crossing of its rotated seam.
        self.assertEqual(taba.dial_dates(a, b, 1, 190537), (190537,190537))
        self.assertEqual(taba.dial_dates(a, b, 2, 190537), (134936,67468))
        self.assertEqual(taba.dial_dates(a, b, 16, 190537), (16867,103702))
        self.assertEqual(taba.dial_dates(a, b, 16, 16866), (None,None))
        for k in range(2, 17):
            dates = taba.dial_dates(a, b, k, 190537)
            self.assertEqual(taba.dial_dates(a,b,2*k,190537)[0], min(dates))
        for word in trial.values():
            self.assertEqual(len(taba.pairs(c for c,_ in taba.ticks(65536, word=word))), 17)

    def test_the_early_date(self):
        trial = taba.trial()
        for name, answer in (('eve', 0), ('shared', 1)):
            dates = taba.opening(trial[name], 269872)
            heard = {t for t, _ in dates}
            self.assertEqual((269872 in heard), bool(answer))
            read = list(hear_answers(lambda t: t in heard if t <= 269872 else None, 1))
            self.assertEqual(read[-1], (190537, answer, 269872))
            self.assertEqual(len(read), 45)

    def test_sibling_counts_change_with_the_census(self):
        # Follow the underlying rotation directly on the 840ths. Keep
        # both the stride and the tick as long as a child stays in view.
        census = Counter()
        address = {p: () for p in range(420, 560)}
        for t in range(5, 14):
            carries = {p: (t*p)//840 - ((t-1)*p)//840 for p in address}
            choices = defaultdict(set)
            for p, bit in carries.items():
                choices[address[p]].add(bit)
            for p, bit in carries.items():
                if len(choices[address[p]]) == 2:
                    address[p] += (bit,)
                if len(address[p]) < 3:
                    census[address[p]] += 1
        self.assertTrue(all(len(a) >= 3 for a in address.values()))
        self.assertEqual(census, {(0,):168, (1,):168, (0,0):120, (0,1):120,
                                  (1,0):105, (1,1):105})
