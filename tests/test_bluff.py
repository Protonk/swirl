"""Check the figures in the offline page without a browser or a chess install."""

from collections import Counter
from fractions import Fraction
from itertools import product
import json
import unittest

from figures import draw_bluff as plate


class InPlainSight(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = plate.read()

    def test_chess_tree(self):
        # First moves, replies, finishes, mating finishes, forcing first moves.
        for case, expected in zip(self.data["chess"]["cases"],
                                  [(40, 1402, 53160, 53, ["Bxf7+"]),
                                   (33, 1320, 41454, 3, [])]):
            tree = case["tree"]
            replies = finishes = mates = 0
            forced = []
            for name, branches in tree.items():
                self.assertTrue(branches)
                covered = 0
                for entry in branches.values():
                    count, wins = entry if isinstance(entry, list) else (entry, {})
                    self.assertGreater(count, 0)
                    replies += 1
                    finishes += count
                    for index, san in wins.items():
                        self.assertIn(int(index), range(count))
                        self.assertTrue(san.endswith("#"))
                    mates += len(wins)
                    covered += bool(wins)
                if covered == len(branches):
                    forced.append(name)
            self.assertEqual((len(tree), replies, finishes, mates, forced), expected)
            _, first, reply, last = case["moves"]
            self.assertIn(last, tree[first][reply][1].values())

        queen, knight = self.data["chess"]["cases"]
        self.assertEqual(list(queen["tree"]["Bxf7+"]), ["Ke7"])
        qf3 = knight["tree"]["Qf3"]
        self.assertEqual((len(qf3), sum(isinstance(x, list) for x in qf3.values())), (41, 3))
        self.assertIsInstance(qf3["Nxf3+"], int)

    def test_river(self):
        saved = self.data["poker"]
        self.assertEqual(saved, json.loads(json.dumps(plate.omaha())))
        house, player = saved["players"]
        cards = saved["board"] + house["hand"] + player["hand"]
        self.assertEqual(len(set(cards)), 13)

        def best(hand):
            self.assertEqual(len(hand["rows"]), 6)
            for row in hand["rows"]:
                self.assertEqual(len(row["ranks"]), 10)
            return [max(row["ranks"]) for row in hand["rows"]]

        target = max(best(house))
        rows = best(player)
        self.assertEqual(target, [5, 14, 13, 12, 11, 9])
        self.assertEqual(max(rows[:5]), [4, 14])
        self.assertEqual(max(rows[::-1][:5]), [6, 12, 3])
        self.assertEqual([r["pair"] for r, rank in zip(player["rows"], rows) if rank > target],
                         [["3c", "Qc"]])

    def test_dividing_the_search(self):
        # Test both orientations. One fair assignment per friend in all cases.
        for hit in "LR":
            for plays, misses in ((["LL", "RR"], 1), (list(map("".join, product("LR", repeat=2))), 1),
                                  (["LR", "RL"], 0)):
                self.assertEqual(sum(hit not in pair for pair in plays), misses)
                for who in (0, 1):
                    self.assertEqual(sum(pair[who] == hit for pair in plays), len(plays) // 2)

    def test_wager(self):
        self.assertEqual(plate.clocks(), self.data["penny"])
        pay = {"11": -1, "10": 2, "01": -3, "00": 0}
        original, hh, tt, ht, th = self.data["penny"]
        self.assertEqual([sum(map(pay.get, slips)) for slips in (original, hh, tt, ht, th)],
                         [0, 0, 0, 1, 1])
        self.assertEqual(Counter(original + original), Counter(hh + tt))
        self.assertEqual(Counter(hh + ht + th + tt), {"11": 5, "10": 8, "01": 3, "00": 8})
        hit = [Fraction(row.count("11"), len(row)) for row in (hh, tt)]
        self.assertEqual((sum(hit) / 2)**2, Fraction(1, 36))
        self.assertEqual(sum(p*p for p in hit) / 2, Fraction(1, 18))


if __name__ == "__main__":
    unittest.main()
