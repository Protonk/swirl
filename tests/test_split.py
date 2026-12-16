"""Replays for A Split with a History. Run python3 -m unittest -v tests.test_split."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import unittest

from swirl.dido import DoorKeeper
from growth.return_flow import program
from growth.returns import appointments


def entrances_at_exits(rounds):
    """Martingale §12d. Read the entrance labels across the four exits."""
    wires = list(range(4))
    for alice, dido in rounds:
        for _ in range(2):
            if alice:
                wires[0], wires[1] = wires[1], wires[0]
                wires[2], wires[3] = wires[3], wires[2]
            if dido:
                wires[1], wires[2] = wires[2], wires[1]
    wires[0], wires[1] = wires[1], wires[0]
    return wires


def circuits(rounds):
    """The investigator can count all the circuits."""
    wires = entrances_at_exits(rounds)
    unseen = set(wires)
    count = 0
    while unseen:
        count += 1
        place = next(iter(unseen))
        while place in unseen:
            unseen.remove(place)
            place = wires[place]
    return count


def letter(rounds):
    """A blank letter leaves the first door. Only the third stamps it."""
    exits = entrances_at_exits(rounds)
    door = 0
    stamped = False
    for _ in range(4):
        door = exits.index(door)
        if door == 0:
            return stamped
        if door == 2:
            stamped = True
    raise AssertionError("the letter did not come home")


def survey(rounds):
    """Close the paths for one trip after each round, before the next one."""
    return tuple(letter(rounds[:end]) for end in range(1, len(rounds) + 1))


def divisions(rounds):
    """What Must Be Put Right. Leave a gap open or insert a divider."""
    counts = [1]
    for alice, dido in rounds:
        if alice and dido:
            counts.append(1)
        else:
            counts[-1] += 1
    return counts


def strip(rounds):
    left, right = Fraction(0), Fraction(1)
    keep_right = False
    for alice, dido in rounds:
        crease = (left + right) / 2
        if alice and dido:
            keep_right = not keep_right
        if keep_right:
            left = crease
        else:
            right = crease
    return crease, (left + right) / 2


def ledger(exchange):
    """Copy eight starts on one route. Never feed a rehearsal back into it."""
    ages = {1, 2, 3, 5, 6, 7, 8, 20}
    alice, dido = DoorKeeper(False), DoorKeeper(True)
    dido_first = False
    trips = appointments(Fraction(8, 5))
    rows = []
    for age in range(max(ages) + 1):
        here, there = next(trips)  # True means Eve in the keepers' API.
        if age in ages:
            assert not dido_first
            request = not there if exchange and not here else there
            deputy = DoorKeeper(True)
            deputy.face = dido.face
            reply = deputy.visit(request, dido_first)[0]
        a = alice.visit(here, dido_first)[0]
        b = dido.visit(there, dido_first)[0]
        if age in ages:
            rows.append((not here, not request, a, reply))  # Yes means companion.
        dido_first = a == b
    return rows


class SplitTests(unittest.TestCase):
    def test_every_play_through_seven_rounds(self):
        for length in range(1, 8):
            for rounds in product([(0, 0), (0, 1), (1, 0), (1, 1)], repeat=length):
                counts = divisions(rounds)
                mark, centre = strip(rounds)
                self.assertEqual(program(*counts).receipt.value, mark)
                self.assertEqual(program(*counts, 2).receipt.value, (mark + centre) / 2)
                self.assertEqual(circuits(rounds), 1 if centre > mark else 3)
                self.assertEqual(letter(rounds), centre > mark)

    def test_a_surveyor_builds_from_the_mail(self):
        for length in range(1, 8):
            for address in product((False, True), repeat=length):
                previous = (False,) + address[:-1]
                copy = [(old != new, True) for old, new in zip(previous, address)]
                self.assertEqual(survey(copy), address)

    def test_a_visitor_changes_one_order(self):
        original, copy = [(False, False)], [(False, True)]
        self.assertEqual(survey(original), survey(copy))
        for rounds in (original, copy):
            _, dido = rounds[0]
            rounds[0] = True, dido
        self.assertEqual((letter(original), letter(copy)), (False, True))

    def test_exchange_the_last_fold_and_the_turn(self):
        # Dido consents throughout. Test the operation on the switches,
        # reading the result by post and independently on Landfall's ruler.
        for length in range(2, 10):
            for settings in product((False, True), repeat=length):
                original = [(answer, True) for answer in settings]
                rounds = original.copy()
                before = survey(rounds)
                for expected in (before[:-2] + before[-2:][::-1], before):
                    if rounds[-1][0]:
                        rounds[-2] = (not rounds[-2][0], True)
                    self.assertEqual(survey(rounds), expected)
                    previous_mark = program(*divisions(rounds[:-1])).receipt.value
                    mark = program(*divisions(rounds)).receipt.value
                    continued = program(*divisions(rounds), 2).receipt.value
                    self.assertEqual(mark > previous_mark, expected[-2])
                    self.assertEqual(continued > mark, expected[-1])
                self.assertEqual(rounds, original)

    def test_the_exchange(self):
        old, new = ledger(False), ledger(True)
        self.assertEqual(len(old), 8)
        self.assertEqual(Counter((x, y) for x, y, a, b in old),
                         Counter({p: 2 for p in product([False, True], repeat=2)}))
        for x, y in product([False, True], repeat=2):
            replies = [(a, b) for u, v, a, b in old if (x, y) == (u, v)]
            for faces in zip(*replies):
                self.assertEqual(set(faces), {False, True})
        for x, y, a, b in old:
            self.assertEqual(a == b, x and y)
        for x, y, a, b in new:
            self.assertEqual(a == b, x and not y)
        self.assertEqual([row[2:] for row in old], [row[2:] for row in new])
        for i, j in combinations(range(4), 2):
            self.assertEqual(Counter((row[i], row[j]) for row in old),
                             Counter((row[i], row[j]) for row in new))
        self.assertNotEqual(Counter(row[1:] for row in old), Counter(row[1:] for row in new))

    def test_what_the_last_circuit_misses(self):
        old, new = [[row[:2] for row in ledger(swap)] for swap in (False, True)]
        self.assertEqual(circuits(old), 3)
        self.assertEqual(circuits(new), 3)
        self.assertNotEqual(program(*divisions(old)).receipt, program(*divisions(new)).receipt)
        self.assertNotEqual(circuits(old[:1]), circuits(new[:1]))
