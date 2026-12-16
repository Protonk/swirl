"""Small controls for what a billion-hop run can certify. No compiler required."""

from copy import deepcopy
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
from unittest import TestCase

from growth.endurance import EQUAL_KNOCKS, MIXED_KNOCKS, equal_answer, inventory
from growth.post import Post
from growth.survey import compare_state, read_state


class DeliveryTests(TestCase):
    def test_the_first_three_returns(self):
        p = Post(4, 25, equal=True)
        routes, tags = p.routes[:], p.letters[:]
        occupied = list(map(bool, tags))
        for t in range(1, 49):
            p.step()
            self.assertEqual(list(map(bool, p.letters)) == occupied, t % 4 == 0)
            self.assertEqual(p.routes == routes, t % 8 == 0)
            self.assertEqual(p.routes == routes and p.letters == tags, t == 48)
            if t == 4:
                self.assertEqual(p.letters, tags)
            if t == 8:
                # How the labels permute on the occupied slots in one block.
                move = {a: b for a, b in zip(tags, p.letters) if a}
                self.assertEqual(sum(move[a] == a for a in move), 366)
                self.assertEqual(sum(move[move[a]] == a != move[a] for a in move), 12)
                self.assertEqual(sum(move[move[move[a]]] == a != move[a] for a in move), 6)

    def test_holding_the_switches_fools_the_inventory_and_rewind(self):
        self.assertEqual(6 * 4**3 * EQUAL_KNOCKS, 1_000_012_800)
        self.assertEqual(6 * 32**3 * MIXED_KNOCKS, 1_000_144_896)
        expected = equal_answer(EQUAL_KNOCKS)
        self.assertEqual(expected.tick, 8)
        frozen = Post(4, 25, equal=True, frozen=True)
        start = deepcopy(frozen)
        for _ in range(8):
            frozen.step()
        inventory(frozen.routes, frozen.letters, 384)
        self.assertEqual(frozen.routes, expected.routes)
        self.assertEqual(list(map(bool, frozen.letters)), list(map(bool, expected.letters)))
        self.assertEqual(sum(a != b for a, b in zip(expected.letters, frozen.letters)), 18)
        with self.assertRaisesRegex(AssertionError, r"tags\[9\] expected 95, found 75"):
            compare_state("frozen", expected, frozen.routes, frozen.letters)
        for _ in range(8):
            frozen.step(reverse=True)
        compare_state("rewind", start, frozen.routes, frozen.letters)

    def test_same_exits_and_occupied_places_after_using_tomorrows_routes(self):
        p = Post(4, 25, equal=True)
        before = deepcopy(p)
        p.step()
        # Deliberate error. Use the post-exchange table a knock early.
        wrong = [0] * len(p.letters)
        for i, j in enumerate(p.routes):
            wrong[j] = before.letters[i]
        self.assertEqual(list(map(bool, wrong)), list(map(bool, p.letters)))
        inventory(p.routes, wrong, 384)
        with self.assertRaisesRegex(AssertionError, "tags"):
            compare_state("early", p, p.routes, wrong)

    def test_inventory_catches_missing_duplicate_and_out_of_range(self):
        inventory([2, 0, 1], [0, 1, 0], 1)
        for exits, tags in (([1, 1, 2], [1, 0, 2]), ([3, 1, 2], [1, 0, 2]),
                            ([0, 1, 2], [1, 0, 1]), ([0, 1, 2], [1, 0, 0]),
                            ([0, 1, 2], [1, 0, 3]), ([0, 1, 2], [1, 2])):
            with self.subTest(exits=exits, tags=tags), self.assertRaises(AssertionError):
                inventory(exits, tags, 2)

    def test_native_snapshot_has_two_complete_unsigned_arrays(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "state"
            data = struct.pack("<4I", 0, 2**32-1, 2**31, 0)
            path.write_bytes(data)
            exits, tags = read_state(path, 2)
            self.assertEqual(list(exits), [0, 2**32-1])
            self.assertEqual(list(tags), [2**31, 0])
            for broken in (data[:-1], data + b"x"):
                path.write_bytes(broken)
                with self.assertRaises(ValueError):
                    read_state(path, 2)
