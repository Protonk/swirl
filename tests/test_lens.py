"""One call per occupied entrance of the rider, independent of the private waits."""

from collections import Counter
from copy import deepcopy
from unittest import TestCase

from growth.lens.gates import Change, trials
from growth.lens.passages import (CALIBRATE, PERIOD, TRIAL, census, checkpoint,
                                  formations, period, run, table)
from swirl.dido import EntranceClock, exit_forecast, next_delays


class LensTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.room = checkpoint()
        cls.records = run(deepcopy(cls.room), TRIAL+3*PERIOD)
        cls.tape = table(cls.records)
        cls.visits = {(r.wake, r.port): r for r in trials(cls.room)}

    def test_which_pairs_can_substitute_time_for_place(self):
        pairs = formations(deepcopy(self.room))
        self.assertEqual(len(pairs), 13)
        self.assertEqual(pairs[40, 197], (8, 52, 104))
        self.assertEqual({p: v for p, v in pairs.items() if v[2] != 104}, {
            (293, 359): (44, 286, 48), (359, 277): (12, 78, 48), (359, 306): (20, 130, 48)})

    def test_local_clocks_against_arrival_history(self):
        # Reconstruct the observation independently from all the visits at
        # the two entrances. Include simultaneous calls through other inputs.
        room = deepcopy(self.room)
        seen = []
        for _ in range(TRIAL+3*PERIOD-room.time):
            seen.append(dict((a, k) for k, a in room.mail.items() if k != 0))
            room.step()
        for r in self.records:
            town, slot = r.address
            visit = r.knock-self.room.time
            self.assertEqual(seen[visit][r.address], 277)
            previous = next(t for t in range(visit-1, -1, -1)
                            if seen[t].get(r.address) == 359)
            self.assertEqual(visit-previous, r.delay)
            first = next(t for t in range(previous+1, visit+1)
                         if any(h == town and i//24 == slot//24 for h, i in seen[t]))
            self.assertEqual((first+self.room.time, r.address not in seen[first]),
                             (r.decided, r.other))

    def test_every_start_on_fresh_mail(self):
        self.assertEqual(len(self.tape), 36)
        self.assertEqual(Counter(d for d, _ in self.tape),
                         {66: 1, 70: 1, 74: 7, 78: 18, 82: 7, 86: 1, 90: 1})
        for t in range(CALIBRATE, TRIAL+3*PERIOD, PERIOD):
            self.assertEqual(tuple(r.public() for r in period(self.records, t)), self.tape)
        self.assertEqual([len(census(self.tape, n)) for n in range(1, 11)],
                         [7, 11, 15, 19, 23, 27, 31, 33, 35, 36])
        later = [r for r in self.records if r.knock >= TRIAL]
        for i in range(36):
            nine = [r.delay for r in later[i:i+9]]
            self.assertEqual(next_delays(self.tape, nine, later[i+8].other),
                             {later[i+9].delay})
            self.assertEqual(exit_forecast(self.tape, nine, direct=later[i+8].direct),
                             {later[i+9].delay})
        self.assertEqual(next_delays(self.tape, [78]*9), {66, 74})
        self.assertEqual(next_delays(self.tape, [78]*10), set())

    def test_who_knew_before_waking(self):
        for start, answer, first in ((4308, 74, True), (4334, 66, False)):
            window = [r for r in self.records if r.knock >= start][:10]
            self.assertEqual([r.delay for r in window], [78]*9+[answer])
            self.assertEqual([r.knock-start for r in window[:9]], [0,2,3,5,6,7,9,10,11])
            last = window[8]
            self.assertEqual((last.decided, last.other), (start-63, first))
            self.assertEqual((last.address[1], last.knock-last.decided), (668, 74))

    def test_only_the_first_nonempty_knock_counts(self):
        clock = EntranceClock(12)
        clock.hear(14, True)
        clock.hear(18, False)
        self.assertEqual((clock.decided, clock.other), (14, False))

    def test_a_true_reply_can_spoil_the_forecast(self):
        for wake, other, expected in ((4308, True, 74), (4334, False, 66)):
            original, via665, via648 = (self.visits[wake, i] for i in (None, 665, 648))
            self.assertEqual(original.exits, (not other, not other, other))
            self.assertEqual(via665.exits, (False, False, not other))
            self.assertEqual(via648.exits, (True, True, not other))
            for r in (original, via665, via648):
                self.assertEqual(r.appointments[:9],
                                 tuple((n, 78) for n in (0,2,3,5,6,7,9,10,11)))
                self.assertEqual((r.other, r.forecast), (other, expected))
            self.assertEqual(original.appointments[9][1], expected)
            self.assertEqual(via665.appointments[:10], original.appointments[:10])
            self.assertEqual([d for _, d in via648.appointments[9:14]], [None]*4+[82])
            self.assertEqual(via648.appointments[13][0] - via648.appointments[8][0],
                             6 if other else 5)
            self.assertEqual((via665.first_change, via648.first_change), (11, 11))
            self.assertEqual((via665.pair_change, via648.pair_change),
                             (91 if other else 81, 79))

    def test_at_eleven_only_one_intervention_still_marks_the_disputed_input(self):
        for wake, used, displaced in ((4308, 669, 237), (4334, 668, 142)):
            for port, road in ((665, 1592), (648, 577)):
                visit = self.visits[wake, port]
                four, five, eleven = visit.changes
                self.assertEqual(four, Change((), ((0,0,0,port),), ()))
                self.assertEqual(five.exits, (((0,0,0,port), 284), ((0,0,0,used), road)))
                self.assertEqual(visit.diverted, (displaced,))
                if port == 648:
                    self.assertEqual(eleven.exits, five.exits)
                else:
                    self.assertEqual(eleven, Change(
                        (((1,0,0,211), 107), ((1,0,0,215), 1593)), ((0,0,0,1592),), ()))
