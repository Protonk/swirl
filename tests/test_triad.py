"""Offline checks of the manuscript-to-proof bindings."""

import unittest

from formal import rocq
from papers import printed, triad


class ThreePapers(unittest.TestCase):
    def setUp(self):
        self.books = {label: (triad.ROOT / "papers" / slug / (slug + ".md"))
                      .read_text(encoding="utf-8").split(triad.MARKER)[0]
                      for label, slug in triad.BOOKS.items()}

    def test_sources_and_guide_agree(self):
        goals = triad.synchronize()
        self.assertIn("5+8=13", goals)
        self.assertEqual(len(triad.section_map(self.books)), 21)
        self.assertEqual(set(rocq.notes(rocq.SOURCE.read_text())), set(triad.ROUTES))

    def test_the_proved_rows_reach_print_and_the_lean_goals(self):
        source = self.books["Third Zero"]
        values = rocq.rows(rocq.SOURCE.read_text())
        self.assertEqual(printed.comparison_table(source, values), source)
        goals = printed.goals(self.books)
        self.assertTrue(any("4608) := MoreZero.rows.1" in g for g in goals))
        self.assertTrue(any("4518) := MoreZero.rows.2" in g for g in goals))
        values[0][-1] += 2
        altered = printed.comparison_table(source, values)
        self.assertNotEqual(altered, source)
        self.books["Third Zero"] = altered
        self.assertTrue(any("4610) := MoreZero.rows.1" in g for g in printed.goals(self.books)))
        self.assertEqual(printed.comparison_table(altered, rocq.rows(rocq.SOURCE.read_text())), source)

    def test_both_the_words_and_the_place_of_the_visit_reach_lean(self):
        def claims():
            return [g for g in printed.goals(self.books) if "Complement.printedRow" in g]
        source = self.books["Third Zero"]
        self.assertIn("true [7411] [12026]", claims()[0])
        self.assertIn("false [] [7251,11780]", claims()[1])
        self.books["Third Zero"] = source.replace("Before the fifth call", "Before the fourth call")
        self.assertIn("true [] [7411,12026]", claims()[0])
        self.books["Third Zero"] = source.replace("7251 | 11780", "7251 | 11782")
        self.assertIn("false [] [7251,11782]", claims()[1])
        self.books["Third Zero"] = source.replace("Before the fifth call", "Eventually")
        with self.assertRaisesRegex(ValueError, "place of the visitor"):
            claims()

    def test_the_handoff_includes_the_work_and_the_unused_original(self):
        def claims():
            return [g for g in printed.goals(self.books) if "Delivery.printed" in g]
        source = self.books["Conditions"]
        self.assertIn("59, false", claims()[2])
        self.books["Conditions"] = source.replace("59 | No |", "57 | Yes |")
        self.assertIn("57, true", claims()[2])
        self.books["Conditions"] = source.replace("59 | No |", "59 | Unknown |")
        with self.assertRaisesRegex(ValueError, "remaining work"):
            claims()

    def test_the_initial_supply_and_prior_call_are_part_of_the_goal(self):
        text = self.books["Fifty-Five"].split("## What 1800 can tell Alice")[1]
        goal = printed.earlier_additions(text)
        self.assertIn("s = (500,300)", goal)
        self.assertIn("count 195", goal)
        changed = text.replace("(500,300)", "(1000,800)").replace("additions of 195", "additions of 194")
        altered = printed.earlier_additions(changed)
        self.assertIn("s = (1000,800)", altered)
        self.assertIn("count 194", altered)
        with self.assertRaises(ValueError):
            printed.earlier_additions(text.replace("at least two", "at most two"))

    def test_a_link_cannot_replace_a_proof_dependency(self):
        labels = [f"{k} =\n{' '.join(names)}\nArguments {k} args" for k, names in rocq.USES.items()]
        report = "\n".join(labels)
        rocq.dependencies(report)
        with self.assertRaisesRegex(ValueError, "in_hand to double_delivery"):
            rocq.dependencies(report.replace("double_delivery", "eq_refl"))

    def test_a_reference_in_a_closed_proposition_does_not_count_as_use(self):
        report = "\n".join(f"{k} =\n{' '.join(names)}\n     : {names[0]} = True"
                           for k, names in rocq.USES.items())
        rocq.dependencies(report)
        with self.assertRaisesRegex(ValueError, "work_left to grouping"):
            rocq.dependencies(report.replace("work_left =\ngrouping", "work_left =\ntrivial"))

    def test_an_extra_section_needs_its_own_comparison(self):
        self.books["Conditions"] += "\n## A fourth arrival\n"
        with self.assertRaisesRegex(ValueError, "distinct comparison"):
            triad.section_map(self.books)

    def test_changes_in_print_reach_lean(self):
        before = printed.goals(self.books)
        self.books["Third Zero"] = self.books["Third Zero"].replace("206, 330 | 00", "205, 330 | 10")
        after = printed.goals(self.books)
        changes = [x for x in after if x not in before]
        self.assertEqual(len(changes), 1)
        self.assertIn("[205, 330]", changes[0])
        self.assertIn("[true, false]", changes[0])
        self.assertEqual(list(printed.display("5+8=14")), ["5+8=14"])

    def test_fail_closed_on_unrecognized_math_or_rocq_note(self):
        with self.assertRaisesRegex(ValueError, "delimiters"):
            list(printed.displays("$\n(305,195)+(195,305)=(500,500)\n$"))
        for line in ("5+8=13; sorry", "(21,34)+X=(55,55)", r"2n+r\gec"):
            with self.subTest(line=line), self.assertRaises(ValueError):
                list(printed.display(line))
        with self.assertRaises(ValueError):
            rocq.notes("Theorem no_caption : True.\nProof. trivial. Qed.")
