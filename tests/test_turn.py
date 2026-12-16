"""Closed worlds, their covers, and observers who have no launch clock."""

from collections import Counter
from unittest import TestCase

from swirl.dido import gaze_candidates, meeting_penny, read_invitations
from growth.post import PORTS, advance
from growth.turn import (PERIOD, PHASES, TIMES, Pond, boat, current, history, lamp,
                         laps, neighbours, rider, school)


class TurnTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plays = {1: list(history()), -1: list(history(True))}
        cls.films = {sign: play[:PERIOD] for sign, play in cls.plays.items()}

    def test_single_transposition(self):
        p, q = Pond(), Pond(True)
        self.assertEqual(p.letters, q.letters)
        i = 2*PORTS
        self.assertEqual((p.letters[i], p.letters[i+1]), (0, 3))
        self.assertEqual(p.frame().places, tuple(enumerate(PHASES)))
        q.routes[i], q.routes[i+1] = q.routes[i+1], q.routes[i]
        self.assertEqual(p.routes, q.routes)

    def test_changing_any_one_phase(self):
        for crossed, periods in ((False, (5826,5826,2008,1220,224,956,2008)),
                                 (True, (5826,2424,6116,1220,224,956,2008))):
            self.assertEqual(list(neighbours(crossed)), [(t, 0) for t in periods])

    def test_five_house_precursor(self):
        times = (3, 2, 3, 2, 2)
        post = Pond(times=times, phases=(2, 1, 3, 2, 0))
        film = [post.frame()]
        for _ in range(48):
            post.step()
            film.append(post.frame())
        self.assertEqual(film[0], film[-1])
        self.assertEqual(laps(film, times), (2,-2,2,-2,-2))
        self.assertEqual(current(film[:-1], times), (-2,)*5)

    def test_closed_currents(self):
        for sign, frames in self.plays.items():
            film = self.films[sign]
            self.assertEqual(frames[1:].index(frames[0])+1, 1008)
            self.assertEqual(next(i for i, f in enumerate(frames[1:], 1)
                                  if f.anonymous() == frames[0].anonymous()), PERIOD)
            self.assertEqual(current(film), (sign,)*7)
            at_return = [frames[0].places.index(p)+1 for p in frames[PERIOD].places]
            self.assertEqual(at_return, [1,2,3,4] + ([6,7,5] if sign == 1 else [7,5,6]))
            self.assertEqual(Counter(bin(f.through).count("1") for f in film),
                             {0: 14, 1: 48, 2: 84, 3: 76, 4: 50, 5: 52, 6: 12})
            turns = laps(frames)
            self.assertEqual(turns, tuple(sign*w for w in (-3,-3,0,0,3,3,3)))
            words, _ = read_invitations(dict(enumerate(f.places)) for f in film)
            self.assertEqual([len(words[i]) for i in range(7)], [6,6,4,4,4,4,4])
            self.assertEqual(sum(len(words[i])*w for i, w in enumerate(turns)), 0)
            for t, frame in enumerate(film):
                self.assertEqual(frames[PERIOD+t].anonymous(), frame.anonymous())

    def test_one_break_two_returns(self):
        for crossed, cut, seal, home, turn in ((False,104,6,4,-1), (True,186,5,5,1)):
            p = Pond(crossed)
            for _ in range(cut):
                p.step()
            self.assertEqual(p.frame().through, 127 - (1 << home))
            initial = p.letters.index(seal)
            self.assertEqual(initial // PORTS, home)
            frozen = [p.frame()]
            for t in range(32):
                p.letters, _ = advance(p.routes, p.letters, p.volume, frozen=True)
                frozen.append(p.frame())
                if t == 15:
                    self.assertEqual(p.letters.index(seal), initial ^ 1)
            distance = 0
            for f in frozen[1:17]:
                road, phase = f.places[seal-1]
                distance += (phase == TIMES[road]) - (phase == 0)
            self.assertEqual(distance, 7*turn)
            self.assertEqual(frozen[0], frozen[-1])
            self.assertEqual(laps(frozen), (0,)*7)

    def test_panoramas_and_the_blind_house(self):
        a, b = self.films[1], self.films[-1]
        for t in range(PERIOD):
            self.assertEqual(a[t].lamps, b[(328-t) % PERIOD].lamps)
            for house in range(7):
                self.assertEqual(lamp(a[t], house), lamp(b[(82+t) % PERIOD], (2-house) % 7))
        self.assertEqual(sum(lamp(f, 1) for f in a), 97)
        self.assertEqual(boat(a, 1, 0, PERIOD, 0), boat(b, 1, 82, PERIOD, 0))
        # The same report also fits a reflected boat that looks the other way.
        self.assertEqual(boat(a, 0, 0, PERIOD), boat(b, 2, 82, PERIOD, -1))

    def test_the_boat(self):
        tapes = school(self.films)
        short = gaze_candidates(tapes, 45)
        both = [w for w, rows in short.items() if len({name[0] for name, _ in rows}) == 2]
        self.assertEqual(len(both), 2)
        a, b = self.films[1], self.films[-1]
        self.assertEqual(boat(a, 0, 245, 45), boat(b, 0, 321, 45))
        # First house = reference house + starting tick modulo seven.
        long = gaze_candidates(tapes, 46)
        self.assertEqual(len(long), 4704)
        for way, film in self.films.items():
            for t in range(PERIOD):
                for h in range(7):
                    self.assertEqual(long[boat(film, h, t, 46)], [((way, (h-t) % 7), t)])
        for way, counts in ((1, {109,111,112,120}), (-1, {110,113,115,117})):
            self.assertEqual({sum(tapes[way, h]) for h in range(7)}, counts)
        # A counter alone cannot make the same distinction any sooner.
        for width in range(1, PERIOD):
            seen = {1: set(), -1: set()}
            for (way, _), tape in tapes.items():
                sums = seen[way]
                n = sum(tape[:width])
                for outgoing, incoming in zip(tape, tape[width:] + tape[:width]):
                    sums.add(n)
                    n += incoming - outgoing
            self.assertTrue(seen[1] & seen[-1])

    def test_penny_start_any_visit(self):
        for way, film in self.films.items():
            readings = list(rider(film))
            starts = [i for i, (here, _) in enumerate(readings) if here]
            self.assertEqual(len(starts), 16)
            self.assertEqual(sum(b for _, b in readings), 70 if way == 1 else 61)
            for n in range(1, 17):
                faces = {meeting_penny((readings*2)[i:], n) for i in starts}
                self.assertEqual(faces, {0, 1} if n < 16 else {int(way < 0)})
            with self.assertRaises(ValueError):
                meeting_penny(readings)

    def test_the_same_lamp_on_a_larger_circle(self):
        for way, film in self.films.items():
            for k in (2, 3, 5):
                frames = list(history(way < 0, k, PERIOD))
                self.assertEqual(frames[0].anonymous(), frames[-1].anonymous())
                self.assertEqual(current(frames[:-1], TIMES*k), (way,)*(7*k))
                for f, original in zip(frames, film):
                    self.assertEqual(f.lamps, sum(original.lamps << (7*j) for j in range(k)))
                self.assertEqual(sum(here for here, _ in rider(frames[:-1])), 10)
            # Unwrap the residential visits before making any cut.
            house = 2
            visits = Counter()
            for f in film[1:] + film[:1]:
                i, p = f.places[2]
                step = (p == TIMES[i]) - (p == 0)
                house += step
                if step and house % 7 == 1:
                    visits[house] += 1
            self.assertEqual(house, 2)
            self.assertEqual(visits, {1: 10, 8: 6})
