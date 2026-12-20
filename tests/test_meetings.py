"""The referee can follow every slip. Dido gets one local replacement."""

from functools import lru_cache, reduce
from itertools import combinations, islice, product
import unittest

from swirl.after_you import join, move, replies
from swirl.dido import read_456, read_meeting
from swirl.meetings import LEFT, RIGHT, at_456, crossing, endings, play, receiver
from swirl.tables import arrive, sit


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a+b
    return a


def exit_at(depth):
    e = fib(2*depth+6)
    y = fib(2*depth+5)
    return 3*e, e+2*y


def all_readings(movers, device):
    """Release helpers with the travellers. Explore all interleavings up to the
    ear, including a helper's late first move. Carry the true exit only to score.
    """
    helpers = device.inlets + (device.ear,)
    ports = set(map(sum, helpers))
    ear = sum(device.ear)
    a, b = 5, 8
    while b <= ear:
        assert b not in ports
        a, b = b, a+b

    @lru_cache(None)
    def visit(live, waiting, actual):
        results = set()
        for i, slip in enumerate(live):
            if i and live[i-1] == slip:
                continue
            e = sum(slip)
            if e > ear:  # Past every possible contact, all further moves commute.
                continue
            tables = dict(waiting)
            first = tables.get(e)
            fresh = arrive(slip, tables)
            truth = actual
            if first and e == ear:
                result, = fresh
                results.add((actual, next(replies(result))))
                continue
            rest = live[:i] + live[i+1:]
            if first and e not in ports and fresh:
                assert actual is None
                truth = (e, "RR" if first[0] > first[1] else "LL")
                # The only remaining tables are the receiver's. As checked
                # above, bare travellers will miss all of them forever.
                assert set(tables) == ports
                rest = tuple(s for s in rest if s in helpers)
            rest += fresh
            results.update(visit(tuple(sorted(rest)), tuple(sorted(tables.items())), truth))
        return results or {(actual, None)}

    start = tuple((e, None) for e in sorted(ports | {8}))
    results = visit(tuple(sorted(movers + helpers)), start, None)
    visit.cache_clear()
    return results


class SuccessionTests(unittest.TestCase):
    def test_an_arrival_is_a_replacement_and_a_contact(self):
        tables = {8: None}
        self.assertIsNone(sit(RIGHT, tables))
        self.assertEqual(tables, {8: (8, 5)})
        self.assertIsNone(sit(LEFT, tables))
        self.assertEqual(tables, {21: None})
        for slip in (RIGHT, RIGHT):
            for _ in range(3):
                slip = sit(slip, tables)
        self.assertEqual(slip, (63, 47))
        self.assertEqual(tables, {})
        with self.assertRaises(ValueError):
            sit((8, 8), {})
        with self.assertRaises(ValueError):
            sit(LEFT, {8: (8, 5), 21: None})

    def test_all_orders_through_twelve(self):
        for total in range(13):
            for right in range(total+1):
                left = total-right
                expected = set()
                for d in range(min(right, left)+1):
                    e = fib(6+2*d)
                    if right-d >= 2:
                        expected.add((e, exit_at(d)))
                    if left-d >= 2:
                        expected.add((e, exit_at(d)[::-1]))
                    if total - 2*d < 2:
                        expected.add((e, None))
                self.assertEqual(endings(right, left), expected, (right, left))

    def test_each_pair_can_reverse_its_arrivals_independently(self):
        for count in range(1, 8):
            heard = set()
            histories = set()
            for choices in product((RIGHT, LEFT), repeat=count):
                tables = {8: None}
                tape, seated = [], []
                for depth, first in enumerate(choices):
                    for who in (first, first[::-1]):
                        slip = who
                        while slip:
                            tape.append(sum(slip))
                            slip = sit(slip, tables)
                        if who == first:
                            seated.append(tables[fib(6+2*depth)])
                    self.assertEqual(tables, {fib(8+2*depth): None})
                heard.add(tuple(tape))
                histories.add(tuple(seated))
            self.assertEqual(len(heard), 1)
            self.assertEqual(len(histories), 2**count)

    def test_two_opposite_pairs_can_leave_nobody_to_speak(self):
        self.assertIn((55, None), endings(2, 2))
        self.assertIsNone(play("RLLR", receiver(1)))
        for answer in (None, True, 0, 2350):
            with self.assertRaises(ValueError):
                read_456(answer)
            with self.assertRaises(ValueError):
                read_meeting(receiver(2), answer)


class ReceiverTests(unittest.TestCase):
    def test_all_pairwise_crossings(self):
        paths = []
        for i in range(17):
            n = 2*i + 6
            path = list(islice(replies(exit_at(i)), 60))
            for k, word in enumerate(path, 1):
                self.assertEqual(word, 2*fib(n+k) + fib(n)*fib(k+2))
                self.assertLess(fib(n+k+2), word)
                self.assertLess(word, fib(n+k+3))
            paths.append(path)
        for i, j in combinations(range(len(paths)), 2):
            w = crossing(i, j)
            self.assertEqual(set(paths[i]) & set(paths[j]), {w})
            self.assertEqual(paths[j][2*i+2] - paths[i][2*j+2], fib(2*(j-i)))

    def test_the_first_reply_at_456_in_every_order(self):
        results = all_readings((RIGHT,)*3 + (LEFT,), at_456())
        self.assertEqual(results, {((8, "RR"), 2388), ((21, "RR"), 2389)})
        self.assertEqual([read_456(play(s, at_456())) for s in ("RRRL", "RLRR")], [0, 1])

    def test_one_unit_releases_a_different_guest(self):
        for depth in (0, 1):
            tables = at_456().lay()
            for helper in ((1193, 1195), (1193, 1196)):
                tables[sum(helper)] = None
                self.assertIsNone(sit(helper, tables))
            slip = exit_at(depth)
            while 456 in tables:
                slip = sit(slip, tables)
            result = sit(slip, tables)
            self.assertEqual(result, [(6144, 5971), (6146, 5974)][depth])
            self.assertEqual(set(tables), {2389-depth})

    def test_reversing_the_guest_at_456(self):
        for depth in (0, 1):
            tables = {456: None}
            sit((282, 174), tables)
            slip = exit_at(depth)
            while 456 in tables:
                slip = sit(slip, tables)
            self.assertEqual((slip, tables), [(None, {1194: None}), ((1194, 1195), {})][depth])

    def test_four_and_six_with_every_helper_order(self):
        for total in (4, 6):
            device = receiver(total//2-1)
            for right in range(total+1):
                left = total-right
                results = all_readings((RIGHT,)*right + (LEFT,)*left, device)
                for truth, reply in results:
                    if reply is None:
                        self.assertIsNone(truth)
                        self.assertEqual(right, left)
                    else:
                        depth, side = read_meeting(device, reply)
                        self.assertEqual(truth, (fib(6+2*depth), side))
                self.assertEqual({a for a, _ in results}, {
                    (e, "RR" if a[0] > a[1] else "LL") if a else None
                    for e, a in endings(right, left)})

    def test_both_sides_and_material_through_depth_32(self):
        for limit in range(33):
            device = receiver(limit)
            self.assertEqual(len(device.inlets), limit+1)
            self.assertEqual(len(device.lay()), limit+2)
            for helper in device.inlets:
                x = sum(helper)
                gap = helper[1]-helper[0]
                self.assertTrue(0 < 8*gap < x)
                # Prepare the helper in batches of identical slips.
                a, b = (3*(gap//2), 5*(gap//2))
                if gap % 2:
                    a, b = join((a, b), join(LEFT, move(LEFT)))
                pad = (x-a-b)//2
                self.assertGreaterEqual(pad, 0)
                self.assertEqual(join((a, b), (pad, pad)), helper)
            for depth in range(limit+1):
                for side in ("RR", "LL"):
                    reply = play("RL"*depth + side, device)
                    self.assertEqual(read_meeting(device, reply), (depth, side))


class ReturnTests(unittest.TestCase):
    def test_split_preserves_the_two_columns(self):
        for i in range(6, 46):
            e, y = fib(i), fib(i-1)
            guests = (e-y, y), (y, e-y)
            for first, second in (guests, guests[::-1]):
                tables = {e: None}
                self.assertEqual(arrive(first, tables, split=True), ())
                free = arrive(second, tables, split=True)
                self.assertEqual(tables, {e: None})
                self.assertEqual(reduce(join, free, (e, e)), (2*e+y,)*2)
                a, b, outgoing = free
                self.assertEqual(move(move(a)), (e, y))
                self.assertEqual(move(b), (y, e))
                self.assertGreater(sum(outgoing), e)

    def test_all_three_orders_return_the_workshop(self):
        a, b, outgoing = (3, 2), (5, 3), (5, 8)
        for order in ("AAB", "ABA", "BAA"):
            table = {8: None}
            hand = {"A": a, "B": b}
            for key in order:
                fresh = arrive(hand[key], table, split=True)
                if len(fresh) == 1:
                    hand[key], = fresh
            self.assertEqual(fresh, (a, b, outgoing))
            self.assertEqual(table, {8: None})
