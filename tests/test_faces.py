"""The investigator has the plates. Even the players' complete diaries can agree."""

from fractions import Fraction
from unittest import TestCase

from growth.lens.faces import VACANT, forecast, isolated, opening, plates, reach
from growth.post import PORTS
from swirl.clocks import walk


def desk(post, i):
    if i >= PORTS*post.volume:
        return i, post.letters[i], post.routes[i]
    start = i//PORTS*PORTS
    group = slice(start, start+PORTS)
    return i, post.letters[group], post.routes[group]


class FaceTests(TestCase):
    def test_same_clock_on_different_places(self):
        post = reach(opening(), 51)
        self.assertEqual((post.letters[603], post.letters[613]), (153, 17))
        view = plates(post)
        self.assertEqual(view.lengths, ((6, 48), (54,), (6, 48)))
        self.assertEqual(view.hands(), (1, 2, 3, 6))
        six, = (set(c) for c in post.circuits() if 603 in c)
        self.assertEqual(len(six), 6)
        self.assertEqual([post.letters[i] for i in six if post.letters[i]], [153])
        post.step()
        self.assertEqual((post.letters[995], post.letters[1006]), (127, 17))
        post.step()
        self.assertEqual(post.letters.index(17), 1693)
        new, = (set(c) for c in post.circuits() if post.letters.index(17) in c)
        self.assertEqual(len(new), 6)
        self.assertEqual([post.letters[i] for i in new if post.letters[i]], [17])
        self.assertTrue(new.isdisjoint(six))
        self.assertTrue(six | new <= set(view.middle))
        self.assertEqual(list(walk(2))[-1], (Fraction(54, 48), 1))

    def test_two_launches_do_not_exhaust_the_possibilities(self):
        self.assertEqual(990//PORTS, 997//PORTS)
        for p, guess, length, hands in ((opening(), 6, 54, (1,2,3,6)),
                                        (opening(sign=-1), 2, 70, (1,2)),
                                        (opening(swap=VACANT), 6, 58, (1,2))):
            self.assertEqual(forecast(p), guess)
            view = plates(p)
            self.assertEqual(view.lengths, ((6,length-6), (length,), (6,length-6)))
            self.assertEqual(view.hands(), hands)

    def test_no_names_at_the_first_junction(self):
        a, b = opening(), opening(sign=-1)
        for _ in range(52):
            _, x, u = desk(a, 613)
            _, y, v = desk(b, 613)
            self.assertEqual(list(map(bool, x)), list(map(bool, y)))
            self.assertEqual(u, v)
            a.step()
            b.step()

    def test_even_both_archives_and_all_three_diaries(self):
        a, b = opening(), opening(swap=VACANT)
        self.assertEqual(a.letters, b.letters)
        self.assertFalse(any(a.letters[i] for i in VACANT))
        self.assertEqual(tuple(i for i, (x,y) in enumerate(zip(a.routes, b.routes))
                               if x != y), VACANT)
        for t in range(53):
            for port in (613, 1006):
                self.assertEqual(desk(a, port), desk(b, port))
            for seal in (17, 127, 153):
                self.assertEqual(desk(a, a.letters.index(seal)),
                                 desk(b, b.letters.index(seal)))
            if t == 52:
                first, second = (next(set(c) for c in p.circuits() if 1006 in c)
                                 for p in (a, b))
                self.assertEqual(second, first | {711, 422, 37, 324})
                self.assertEqual({i for i in first if a.routes[i] != b.routes[i]}, {321})
                slots = (321, 711, 422, 37, 324)
                self.assertEqual([a.routes[i] for i in slots], [1588, 422, 37, 324, 711])
                self.assertEqual([b.routes[i] for i in slots], [711, 422, 37, 324, 1588])
            a.step()
            b.step()
        self.assertNotEqual(desk(a, 613), desk(b, 613))

    def test_powers_and_two_squares(self):
        p = reach(opening(seed=25), 61)
        self.assertEqual(isolated(p, 1317), ((36,), (4,32)))
        self.assertEqual(isolated(p, 148), ((18,32), (50,)))
        self.assertEqual((Fraction(32,18), Fraction(50,18)),
                         (Fraction(4,3)**2, Fraction(5,3)**2))
        self.assertEqual(isolated(reach(opening(seed=4), 92), 539),
                         ((2**4,), (2**3, 2**3)))
