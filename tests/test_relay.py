"""Price measurements on the running post against the investigator's three maps."""

from collections import Counter
from copy import deepcopy
from itertools import product
from math import gcd
from unittest import TestCase

from growth.lens.faces import VACANT, opening, plates, reach, trades
from growth.lens.relay import Relay
from growth.post import PORTS, Post
from swirl.dido import CircuitHand


def weigh(log, charge):
    # Try changing what counts as a step without changing any journey.
    sizes = []
    elapsed = 0
    for h in log:
        elapsed += charge(h)
        if h.mark:
            sizes.append(elapsed)
            elapsed = 0
    return tuple(sizes)


class RelayTests(TestCase):
    def test_two_laps(self):
        cases = ((opening(),              6, 42, 122, 204,  8, 7),
                 (opening(sign=-1),       2, 58, 152, 285, 12, 12),
                 (opening(swap=VACANT),   2, 46, 129, 223, 10, 11))
        for p, hand, middle, back, done, riders, moves in cases:
            reach(p, 51)
            control = reach(deepcopy(p), 52)
            view = plates(p)
            relay = Relay(p)
            answer, log = relay.measure()
            self.assertEqual(p.tick, back)
            self.assertEqual(answer, hand)
            self.assertEqual(weigh(log, lambda h: 1), (6, middle, 6))
            self.assertEqual(len({h.seal for h in log}), riders)
            self.assertEqual(sum(h.board != h.start for h in log), moves)
            self.assertEqual(tuple(h.start for h in log), view.middle)
            for h in log:
                reach(control, control.tick+h.waited)
                self.assertEqual(control.letters[h.board], h.seal)
                self.assertEqual(control.routes[h.board], h.stop)
                self.assertEqual(view.maps[1][h.start], h.stop)
                if h.board != h.start:
                    self.assertLess(h.start, PORTS*p.volume)
                    self.assertEqual(h.start//PORTS, h.board//PORTS)
                control.step()
            self.assertEqual(control.tick, back)
            reading = relay.paint(answer)
            self.assertTrue(view.works(reading, answer))
            self.assertEqual(p.tick, done)
            reach(control, done)
            self.assertEqual((p.letters,p.routes), (control.letters,control.routes))

    def test_waiting_for_mail_is_not_a_step_on_the_road(self):
        r = Relay(reach(opening(), 51))
        _, log = r.measure()
        self.assertEqual(weigh(log, lambda h: h.waited+1), (6,56,8))
        self.assertEqual(weigh(log, lambda h: h.start < PORTS*64), (4,32,4))
        # Without a transfer, the original rider revisits one mark three times.
        p = reach(opening(), 52)
        self.assertEqual([i for i in range(1, 19)
                          if reach(p, 52+i).letters[995] == 17], [6,12,18])
        with self.assertRaises(TimeoutError):
            Relay(reach(opening(), 51)).measure(69)

    def test_no_addresses_or_dates_needed_by_the_hand(self):
        for a,b,c in product(range(1, 11), repeat=3):
            for first, second in (("before","after"), ("after","before")):
                hand = CircuitHand()
                for gap, mark in ((a,first), (b,second), (c,"home")):
                    for _ in range(gap-1):
                        self.assertIsNone(hand.tick(None))
                    size = hand.tick(mark)
                    self.assertEqual(size, gcd(gcd(a,b),c) if mark == "home" else None)

    def test_every_double_appointment_on_one_street(self):
        # Try each letter that takes part in trades on consecutive knocks.
        p = opening()
        receipts, refusals = {}, Counter()
        for t in range(128):
            later = deepcopy(p)
            later.step()
            next_pairs = {i for pair in trades(later) for i in pair}
            for pair in trades(p):
                for i in pair:
                    if p.routes[i] not in next_pairs:
                        continue
                    try:
                        relay = Relay(deepcopy(p), i)
                        size, log = relay.measure()
                    except ValueError as e:
                        refusals[str(e)] += 1
                        continue
                    plates_at_t = plates(p, i)
                    self.assertEqual(plates_at_t.hands()[-1], size)
                    self.assertEqual(plates_at_t.middle, tuple(h.start for h in log))
                    self.assertTrue(plates_at_t.works(relay.paint(size, 2048), size))
                    receipts[t,i] = size, len(log)
            p = later
        self.assertEqual(receipts, {(17,366): (2,28), (31,418): (2,30),
                                    (51,613): (6,54), (51,1172): (2,206),
                                    (72,1325): (6,138)})
        self.assertEqual(refusals, {"missing a partner on the lap": 13,
                                    "another exchange or a repeated mark": 15,
                                    "the second partner also traded last time": 4})
