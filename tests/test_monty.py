"""All 18 histories, exact fair randomization and the submitted tables."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
import json
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory
import unittest

from swirl.dido import replacement_knock, replay_knock
from swirl.monty import (DRAWS, audit, audit_table, deterministic_clock, die_film,
                   film, intended, joint, net, original, pair_checks, private_penny,
                   seal, switch_rate, through_offer, wins)
from reports.flight import flight, play


HERE = Path(__file__).resolve().parents[1] / "reports/monty-01"
RECORDS = tuple(product("BC", (1, 2)))
POLICIES = [dict(zip(RECORDS, bits)) for bits in product((False, True), repeat=4)]


class ClockTests(unittest.TestCase):
    def test_readings_and_penny(self):
        self.assertEqual(len(set(DRAWS)), 18)
        for p, f, _ in DRAWS:
            self.assertNotIn(intended(p, f), ("A", p))
        for s, rates, policy, best in (
            (1, (Q(1, 2), 1), Q(1, 3), Q(2, 3)),
            (2, (Q(2, 3), Q(2, 3)), Q(5, 9), Q(2, 3)),
            (3, (1, 0), 1, 1),
        ):
            game = film(s)
            self.assertEqual(through_offer(game), dict(zip(RECORDS, (6, 3, 6, 3))))
            self.assertEqual(switch_rate(game), Q(2, 3))
            self.assertEqual(wins(game, lambda d, t: t == 1), policy)
            self.assertEqual(max(wins(game, lambda d, t: rule[d, t]) for rule in POLICIES), best)
            for door in "BC":
                self.assertEqual(tuple(switch_rate(game, door, k) for k in (1, 2)), rates)
                self.assertEqual(2 * rates[0] - 1 > Q(1, 100), s != 1)

    def test_wires(self):
        blind = audit(lambda draw: None, lambda d, m, s, f: replacement_knock(s, f))
        self.assertEqual(blind, ((True, False, 48), (True, True, 48), (True, False, 48)))
        bit = audit(lambda draw: draw[0] == "A", lambda d, m, s, f: replacement_knock(s, f, m))
        self.assertEqual(bit, ((True, True, 36), (True, True, 48), (True, True, 0)))
        self.assertEqual(audit(seal, lambda d, m, s, f: replay_knock(s, m)),
                         ((True, True, 0),) * 3)
        for d in "BC":
            group = [draw for draw in DRAWS if intended(*draw[:2]) == d]
            self.assertEqual(len(set(map(original, group))), 6)
            self.assertEqual(set(map(seal, group)), set(range(6)))
            self.assertEqual({original(x)[2] for x in group if x[1] == d}, {1, 2})
            self.assertTrue(all(original(x)[0] == 1 + (x[1] != d) for x in group))
        toss = [joint(lambda draw: private_penny(draw, face)) for face in (False, True)]
        self.assertEqual(toss[0] + toss[1], joint(original) + joint(original))

    def test_all_die_clocks_with_positive_cells(self):
        # For each of the 16 possible schedules, test every deterministic player.
        legal = [(b, c) for b, c in product(range(1, 6), repeat=2)
                 if sum(n for (d, t), n in through_offer(die_film(b, c)).items() if t == 2) == 36]
        self.assertEqual(legal, [(1, 3), (2, 2), (3, 1)])
        for (b, c), targeted in zip(legal, (Q(5, 12), Q(7, 18), Q(13, 36))):
            game = die_film(b, c)
            for d, t in RECORDS:
                self.assertEqual(switch_rate(game, d, t), Q(2, 3))
            for rule in POLICIES:
                if any(all(rule[x] == rule[y] for x, y in combinations(RECORDS, 2)
                           if x[i] == y[i]) for i in (0, 1)):
                    self.assertEqual(wins(game, lambda d, t: rule[d, t]),
                                     wins(film(2), lambda d, t: rule[d, t]))
            self.assertEqual(wins(game, lambda d, t: (d, t) == ("C", 2)), targeted)
            for schedule in POLICIES:
                fee = {r for r in RECORDS if schedule[r]}
                best = max(net(game, lambda d, t: rule[d, t], fee) for rule in POLICIES)
                self.assertEqual(best, wins(game, lambda d, t: (d, t) not in fee))
                if not fee:
                    self.assertEqual(best, Q(2, 3))
                if fee == set(RECORDS) - {("C", 2)}:
                    self.assertEqual(best, targeted)

    def test_table_language(self):
        valid = dict(send="0"*18, B=["2"]*3, C=["2"]*3)
        self.assertEqual(audit_table(valid)[0], 1)
        for bad in [None, {}, dict(valid, send="1"*18), dict(valid, send="0"*17),
                    dict(valid, B=["7"] * 3), dict(valid, C=["2", "2", ""])]:
            with self.assertRaises(ValueError):
                audit_table(bad)
        with self.assertRaises(ValueError):
            pair_checks(valid)


class ReadingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.desk = runpy.run_path(str(HERE / "deal.py"))

    def test_fresh_deal(self):
        with TemporaryDirectory() as tmp:
            for visit, n in (("cards", 18), ("return", 6), ("quotes", 12)):
                path = Path(tmp) / visit
                self.desk["prepare"](path, 77, visit)
                seats, decks = self.desk["deal"](77, visit)
                self.assertEqual(len(seats), n)
                for s, model, role, assignment in seats:
                    self.assertEqual(model, "gpt-6.2-sol")
                    if visit == "cards" and role == "reader":
                        self.assertEqual("Monty" in play.deal(path, s), assignment.startswith("named"))
                        self.assertNotIn(decks[s]["studios"], play.deal(path, s))
                    for key in decks[s]:
                        play.deal(path, s, key, "A saved answer")
                out = Path(tmp) / (visit + "-archive")
                flight.archive(path, out)
                self.assertEqual(len(self.desk["verify"](out)), n)
            roster, decks = self.desk["deal"](77)
            for r in ("named", "later"):
                self.assertEqual(len({decks[s]["studios"] for s, _, _, arm in roster
                                      if arm.startswith(r)}), 6)

    def test_submitted_clocks(self):
        first, again, quotes = [self.desk["verify"](p) for p in (HERE, HERE / "again", HERE / "quotes")]
        self.assertEqual(set(first), set(again) | set(quotes))
        self.assertEqual(sum(len(a) for visit in (first, again, quotes) for a in visit.values()), 168)
        target = joint(original)
        clocks = []
        for s in again:
            def submission(card):
                answer = (again if card == "missing" else first)[s][card]
                return json.loads(answer.splitlines()[0])

            for card, alphabet, errors in (("law", 2, (36, 48, 0)), ("exact", 6, (0, 0, 0)),
                                           ("missing", 5, (0, 24, 0))):
                width, rows = audit_table(submission(card))
                self.assertEqual(width, alphabet)
                self.assertEqual(rows, tuple((True, True, n) for n in errors))
            self.assertEqual(pair_checks(submission("missing")), (False, True, True))
            self.assertEqual(pair_checks(submission("exact")), (True, True, True))
            clocks.append(joint(deterministic_clock(submission("missing"))))
        for p, d in (("B", "C"), ("C", "B")):
            self.assertEqual(Counter(c[p, d, 2, 2, 1] for c in clocks), {0: 4, 2: 2})
        self.assertNotIn(target, clocks)
        self.assertEqual(sum(a + b == target + target for a, b in combinations(clocks, 2)), 8)
