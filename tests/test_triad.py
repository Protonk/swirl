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
        self.assertEqual(len(triad.section_map(self.books)), 13)
        self.assertEqual(set(rocq.notes(rocq.SOURCE.read_text())), set(triad.ROUTES))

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
        for line in ("5+8=13; sorry", "(21,34)+X=(55,55)", r"2n+r\gec"):
            with self.subTest(line=line), self.assertRaises(ValueError):
                list(printed.display(line))
        with self.assertRaises(ValueError):
            rocq.notes("Theorem no_caption : True.\nProof. trivial. Qed.")
