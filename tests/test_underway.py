"""The stations have only their own inputs. All schedules and labels stay here."""

from itertools import product
import unittest

from notes.underway import controls, replay
from swirl import dido, slips, underway as way


class Underway(unittest.TestCase):
    def test_two_controls_and_the_changed_resident(self):
        audit = controls.check()
        self.assertEqual([c[0][0] is None for c in audit["four_contacts"]],
                         [True, False, True, False])
        self.assertEqual(audit["changed_76"][0], (123, 76))

    def test_fixed_crossings_use_the_same_wiring(self):
        for r, seated, operand, leaving in [
            ((76, 47), (3, 2), (3, 2), (149, 76)),
            ((47, 76), (3, 5), (1, 2), (147, 76)),
        ]:
            stock = dict(resident=r, lead=(1, 2), helper=(1, 2),
                         waiting=slips.move((70, 4)))
            ends = replay.outcomes(stock)
            expected = dict(joined=slips.join(r, seated), leaving=leaving)
            self.assertEqual(ends, {tuple(sorted(expected.items())): 1 if r[0] == 76 else 2})
            self.assertEqual(way.run(stock, way.CRADLE), expected)
            self.assertEqual(slips.move(slips.join(stock["waiting"], operand)), leaving)

    def test_every_enabled_order_and_both_orientations(self):
        for k, rev in product((6, 7, 12, 34, 35, 901), (False, True)):
            for swapped in (False, True):
                initial = replay.deal(k, rev)
                if swapped:
                    initial["one"], initial["two"] = initial["two"], initial["one"]
                self.assertEqual(initial["walking"], (7, 9))
                self.assertEqual(len(initial), 7)
                end = way.run(initial)
                self.assertEqual(set(end), {"joined", "leaving"})
                self.assertEqual(replay.outcomes(initial),
                                 {tuple(sorted(end.items())): 42 if rev else 92})
                d, x = 2*k+8, 3 if rev else 5
                self.assertEqual(end["leaving"], (2*d-x, d))
                self.assertEqual(replay.reflections(end), (x, x))
                self.assertEqual(way.CHECKED_CROSS.fire(end), way.CROSS_AGAIN.fire(end))

    def test_a_delayed_return_releases_nothing(self):
        before = dict(resident=(47, 76), lead=(1, 2), helper=(1, 2), waiting=(70, 74))
        stock = replay.play(before, "offer")
        back = stock.pop("back")
        self.assertEqual(way.run(stock), stock)
        stock["back"] = back
        paid = replay.play(stock, "displace")
        self.assertEqual(paid, dict(left=(47, 76), waiting=(70, 74),
                                    retry=(3, 2), operand=(1, 2)))
        # The traveller can join early. There is no appointment to strike yet.
        early = replay.play(paid, "equip")
        self.assertIsNone(way.STATIONS["knock"].fire(early))
        self.assertEqual(replay.play(early, "retry"), replay.play(paid, "retry", "equip"))
        self.assertEqual(way.run(early), dict(joined=(50, 81), leaving=(147, 76)))

    def test_no_spare_no_departure_and_no_duplicate_helper(self):
        for rev in (False, True):
            stock = replay.deal(reverse=rev)
            helper = stock.pop("helper")
            waiting = way.run(stock)
            self.assertNotIn("leaving", waiting)
            waiting["helper"] = helper
            if not rev:
                waiting["operand"] = (1, 2)
                with self.assertRaises(ValueError):
                    way.STATIONS["displace"].fire(waiting)
                del waiting["operand"]
            self.assertIn("leaving", way.run(waiting))

    def test_first_miss_leaves_all_seven_papers(self):
        stock = replay.embark((30, 1), (33, 1), (3, 35))
        waiting = way.run(stock)
        self.assertEqual(waiting, dict(a=(30, 31), b=(33, 34), passed=(38, 35),
                                       walking=(7, 9), bridge=(3, 2),
                                       lead=(1, 2), helper=(1, 2)))
        self.assertEqual(way.run(waiting), waiting)
        # A new paid visitor. The previous worker keeps its missed slip.
        result = way.run(dict(waiting, visitor=(3, 34)))
        self.assertEqual(result, dict(joined=(43, 81), leaving=(147, 76), passed=(38, 35)))
        self.assertEqual(replay.supply(), {"waiting": 2388, "both": 32})

    def test_unchanged_words_do_not_suffice(self):
        stock = replay.embark((29, 2), (33, 1), (3, 34))
        self.assertEqual(way.run(stock),
                         dict(l=(40, 76), r=(3, 5), missed=(146, 76)))
        self.assertIsNone(way.CHECKED_CROSS.fire(way.run(stock)))

    def test_the_two_147s(self):
        good = way.run(replay.deal())
        other = way.run(replay.imitation())
        self.assertEqual(good["leaving"], other["leaving"])
        self.assertEqual(replay.reflections(good), (5, 5))
        self.assertEqual(replay.reflections(other), (3, 5))
        self.assertEqual(way.CHECKED_CROSS.fire(good),
                         dict(resident=(124, 81), leaving=(147, 76)))
        self.assertIsNone(way.CHECKED_CROSS.fire(other))
        self.assertEqual(way.CROSS_AGAIN.fire(other)["resident"], (123, 81))
        self.assertEqual(way.run(replay.imitation(), way.WITH_RETURN), other)

    def test_both_survivors_go_back_to_work(self):
        for k, rev in product((6, 8, 34, 35, 36, 37, 1009), (False, True)):
            stock = way.run(replay.deal(k, rev), way.WITH_RETURN)
            self.assertEqual(set(stock), {"resident", "seat"})
            desk = stock["resident"], stock["seat"]
            x, y = map(max, desk)
            self.assertEqual((x, y), (3*k+18, 6*k+21) if rev else (3*k+22, 10*k+30))
            self.assertIsNone(way.RETURN.fire(stock))
            self.assertEqual(2*x < y, not rev)
            self.assertEqual(2*x < y < 3*x, not rev and k < 36)
            # Only the bench supplies a further visitor to exercise the desk.
            opened, _ = dido.side_offer(desk, (y-x, y))
            self.assertIsNotNone(dido.room_across(opened))

    def test_crossing_papers_and_the_limit_of_the_converse(self):
        for height in range(6, 15):
            for other in range(6, 15):
                pair = replay.crossed(replay.deal(height), replay.deal(other, True))
                for result in pair:
                    self.assertEqual("joined" in result, height == other)
        # These two joints are indistinguishable, yet one originated
        # from two workers erasing 6 and 4. A switch defeats attribution.
        a, b = replay.deal(), replay.imitation()
        for opening in (a, b):
            self.assertEqual(replay.play(opening, "first", "second", "meeting")["joint"],
                             (63, 65))
        self.assertEqual(replay.crossed(a, b), (way.run(a), way.run(b)))

    def test_no_promise_about_the_three_variable_papers(self):
        # Generate every pair of live workers with distinct calls through
        # 12, and both orientations of every visitor who can open them.
        firsts = [(a, b) for a in range(1, 12) for b in range(1, 13-a) if a != b]
        seen = set()
        for a, b in product(firsts, repeat=2):
            x, y = sorted((sum(a), sum(b)))
            if x == y:
                continue
            for s in ((y-x, y), (y, y-x)):
                rest = way.run(replay.embark(a, b, s))
                if "joined" not in rest:
                    continue
                yes = dido.same_reflection(rest["joined"], rest["leaving"])
                seen.add(yes)
                self.assertEqual(yes, min(s) == 3)
                if yes:
                    self.assertEqual((a[1], b[1]), (1, 1))
                    self.assertIsNotNone(way.CHECKED_CROSS.fire(rest))
        self.assertEqual(seen, {True, False})
