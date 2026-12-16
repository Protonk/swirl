"""Check the small station against the full moving post, with no cut at the exit."""

from copy import deepcopy
from itertools import product
from unittest import TestCase

from growth.lens.message import Result, check_marker, live_message, play, program
from growth.lens.passages import LEADER, run
from growth.lens.street import (ANNA, COMPANION, LAG, PHASES, READER, RESIDENT, STEP,
                                WEST, certify_street, checkpoint, company,
                                entrance, launch, transitions)
from growth.lens.surgery import inspect
from growth.packets import packet_blocks
from growth.post import PORTS
from swirl.dido import CompanyReader, CompanionHand


class StreetTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.start = checkpoint()
        cls.rows = transitions(cls.start)

    def test_preparation_by_the_previous_mail(self):
        _, blocks = packet_blocks()
        self.assertEqual((blocks[1].period, blocks[1].shift), (2*STEP, 8))
        self.assertEqual(blocks[1].permutation[LEADER], LEADER)
        certify_street(self.start)
        fresh = transitions(self.start, fresh=True)
        for (odd, phase, carry), result in self.rows.items():
            with self.subTest(odd=odd, phase=phase, carry=carry):
                self.assertEqual(fresh[odd, phase, carry], self.rows[1, phase, carry])
                if phase is None or (odd, phase) in ((0,2), (1,4)):
                    expected = None
                elif carry:
                    expected = COMPANION
                else:
                    expected = RESIDENT if (odd, phase) == (0,4) else None
                self.assertEqual(result.following, expected)
                self.assertEqual(result.left, int(phase is not None)+carry-int(expected is not None))

    def test_the_old_question_changes_before_the_reader_comes(self):
        # The only resident is in town 150. The reader gets there at 4616.
        ref = run(deepcopy(self.start), 4348)
        for phase, expected in zip(PHASES, ((4268,True), (4270,True), (4271,False), (4271,False))):
            records = run(launch(self.start, [None]*20 + [phase]), 4348)
            self.assertEqual([(r.knock,r.address,r.delay,r.direct) for r in records],
                             [(r.knock,r.address,r.delay,r.direct) for r in ref])
            ninth, tenth = records[-2:]
            self.assertEqual((ninth.knock, ninth.decided, ninth.other), (4345,*expected))
            self.assertEqual(tenth.delay, 66)

    def test_empty_and_occupied_can_sound_the_same_forever(self):
        for odd, phase in ((0, 2), (1, 4)):
            for incoming in (False, True):
                blank = self.rows[odd, None, incoming]
                filled = self.rows[odd, phase, incoming]
                self.assertEqual(blank.company, filled.company)
                self.assertEqual(blank.calls, filled.calls)
                self.assertIsNone(blank.following)
                self.assertIsNone(filled.following)
                self.assertEqual(blank.left+1, filled.left)
        self.assertEqual(self.rows[0, 4, False].following, RESIDENT)

    def test_the_final_road_charges_six_places_per_companion(self):
        for (odd, phase, carry), row in self.rows.items():
            trace = inspect(self.start, WEST+odd, phase, carry)
            after = int(row.following is not None)
            length = STEP + LAG*(after-carry)
            self.assertEqual(trace.final.lengths(), (length, (LAG,)*(1+carry-after)))
            calls = sum(i < PORTS*self.start.n**3 for _,i in trace.walked)
            self.assertEqual(calls, 18+4*(after-carry))
            self.assertEqual(trace.arrival-STEP, 1+LAG*after)
            self.assertEqual(trace.walked, trace.final.through)
            self.assertEqual(sum(1 if c.action == "join" else -1 for c in trace.cuts),
                             after-carry)

    def test_same_company_different_surgery(self):
        self.assertEqual(self.rows[0,4,False].calls, self.rows[0,4,True].calls)
        a, b = (inspect(self.start, WEST, 4, bit) for bit in (False, True))
        self.assertEqual([cut.knock for cut in a.cuts], [4,7,13])
        self.assertEqual([cut.knock for cut in b.cuts], [4,7,10,19])
        # A transient twelve-place circle cannot be priced as a single six.
        other = inspect(self.start, WEST+1, 0, True)
        self.assertIn((20, (12,)), [cut.lengths for cut in other.cuts])

    def test_one_behind_the_wrong_letter(self):
        early = inspect(self.start, WEST+1, 4, True, lag=1)
        self.assertTrue(early.trapped)
        self.assertIsNone(early.arrival)
        self.assertEqual(early.walked[-6:], early.walked[-12:-6])
        self.assertIn(set(early.walked[-6:]), [set(c) for c in early.final.circles])

    def test_smallest_hands_with_no_station_count(self):
        for waits, whole, shift in ((False, 18, 4), (True, 26, 6)):
            size = CompanionHand(waits=waits).places
            for n in range(1, size+1):
                yes = {(whole*k+shift) % n for k in range(1,n+1)}
                no = {whole*k % n for k in range(1,n+1)}
                self.assertEqual(yes.isdisjoint(no), n == size)

    def test_the_end_is_a_visit(self):
        check_marker(self.rows)
        for n in range(7):
            words = [''.join(bits) for bits in product('01', repeat=n)]
            for alice, dido in product(words, repeat=2):
                # Dido has the later station if they both vote in a round.
                expected = alice.rfind('1') > dido.rfind('1')
                reader = CompanyReader()
                answers = [reader.visit(call)
                           for row in play(self.rows, program(alice, dido))
                           for call in row.calls]
                self.assertEqual(answers, [None]*(36*n+25) + [expected]*11)

    def test_writers_can_take_their_dates_from_the_old_mail(self):
        for alice, dido, expected in (("101", "010", True), ("101", "101", False)):
            word = program(alice, dido)
            self.assertEqual(live_message(self.start, word), Result(expected, 134, 192))
            self.assertEqual(live_message(self.start, word, local=True),
                             Result(expected, 494, 712))

    def test_whole_post(self):
        # Exercise every row on the same street, including a final vacant section.
        word = (0, 2, 4, 0, 0, 2, 2, 0, 4, 4, 2, 4, 4, 2, 4, None,
                4, 0, None, None, None)
        room = launch(self.start, word)
        with_anna = launch(self.start, word, anna=True)
        control = deepcopy(self.start)
        visits, knocks = CompanionHand(), CompanionHand(waits=True)
        carry = None
        covered = set()
        for j, phase in enumerate(word):
            key = (j%2, phase, carry is not None)
            covered.add(key)
            row = self.rows[key]
            heard, calls = [], []
            for t in range(STEP):
                self.assertTrue(all(room.mail[k] == a for k, a in control.mail.items()))
                self.assertTrue(all(with_anna.mail[k] == a for k,a in room.mail.items()))
                self.assertEqual(with_anna.edits, room.edits)
                self.assertFalse(company(with_anna, ANNA))
                slot = with_anna.mail[ANNA][1]
                if slot == 668:
                    self.assertEqual((visits.read(), knocks.read()), (key[2], key[2]))
                if t == 1+LAG*(carry is not None):
                    self.assertEqual(with_anna.mail[ANNA], entrance(WEST+j))
                if j or t:  # launch at 1045 one step before the first 668
                    knocks.tick()
                    if slot < PORTS*room.n**3:
                        visits.tick()
                if t in (0, LAG):
                    entering = [k for k,a in room.mail.items() if a == entrance(WEST+j)]
                    expected = [READER] if t == 0 else [] if carry is None else [carry]
                    self.assertEqual(entering, expected)
                bit = company(room, READER)
                if bit is not None:
                    calls.append(bit)
                    if bit:
                        heard.append(t)
                room.step()
                with_anna.step()
                control.step()
            self.assertEqual(tuple(calls), row.calls)
            self.assertEqual(tuple(heard), row.company)
            if row.following != COMPANION:
                carry = RESIDENT+j if row.following == RESIDENT else None
        self.assertEqual(covered, set(self.rows))
