"""The manuscript workflow must be usable without a local TeX installation."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from papers import paper, printed


class PaperTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        template = (paper.ROOT / "TEMPLATE.md").read_text(encoding="utf-8")
        (self.root / "TEMPLATE.md").write_text(template, encoding="utf-8")
        self.index = self.root / "README.md"
        self.index.write_text("Start\n<!-- papers -->\n<!-- /papers -->\nFinish\n")

    def test_new_and_find_without_a_pdf(self):
        manuscript = paper.new(self.root, "Gödel’s Clock?")
        self.assertEqual(manuscript.name, "godels-clock.md")
        self.assertNotIn("Template note", manuscript.read_text())
        self.assertNotIn("one more move", manuscript.read_text())
        self.assertEqual(list(paper.find(self.root, "godel CLOCK")),
                         [(manuscript, "Gödel’s Clock?")])
        self.assertEqual(list(paper.find(self.root, "lunar")), [])
        manuscript.write_text("# A draft\n\n> Does the lamp light?\n")
        self.assertEqual(list(paper.find(self.root, "lamp")), [(manuscript, "A draft")])
        with self.assertRaises(FileExistsError):
            paper.new(self.root, "Godels Clock")
        self.assertIn("lamp", manuscript.read_text())

    def test_catalogue_uses_the_question_and_keeps_surrounding_text(self):
        manuscript = paper.new(self.root, "One Knock")
        manuscript.write_text("# One Knock\n\n> Can I hear it?\n")
        self.assertIn("Draft", paper.catalogue(self.root))
        manuscript.with_suffix(".pdf").touch()
        index = paper.catalogue(self.root)
        self.assertIn("[One Knock](one-knock/one-knock.md)", index)
        self.assertIn("[PDF](one-knock/one-knock.pdf)", index)
        self.assertIn("Can I hear it?", index)
        self.assertTrue(index.startswith("Start\n"))
        self.assertTrue(index.endswith("Finish\n"))
        self.index.write_text(index)
        self.assertEqual(paper.catalogue(self.root), index)

    def test_epigraph_leaves_the_opening_question_in_the_abstract(self):
        manuscript = paper.new(self.root, "The Lamp")
        manuscript.write_text("# The Lamp\n\n**Abstract.** Is it on? I can tell.\n\n> A light.\n")
        index = paper.catalogue(self.root)
        self.assertIn("| Is it on? |", index)
        self.assertNotIn("A light.", index)

    def test_begin_again_prints_the_published_text_even_when_the_draft_changes(self):
        draft = paper.new(self.root, "Begin, again.")
        draft.write_text("# Begin, again.\n\n> New question?\n")
        pdf = draft.with_suffix(".pdf")
        pdf.write_bytes(b"old")
        with self.assertRaisesRegex(ValueError, "missing published source"):
            list(paper.editions([draft]))
        published = draft.with_suffix(".published.md")
        published.write_text("# Begin, again.\n\n> Old question?\n")
        targets = list(paper.editions(paper.manuscripts(self.root)))
        self.assertEqual(targets, [paper.Edition(published, "paper", pdf)])
        self.assertIn("Begin, again. (draft)", paper.catalogue(self.root))
        self.assertIn("[Published source](begin-again/begin-again.published.md)", paper.catalogue(self.root))
        self.assertEqual(list(paper.find(self.root, "old")), [(published, "Begin, again. (published source)")])
        with patch.object(paper, "render", lambda edition: edition.source.read_bytes()):
            with self.assertRaisesRegex(ValueError, "fresh printing differs"):
                paper.verify(targets)
            paper.build(self.root, targets)
            self.assertEqual(pdf.read_bytes(), published.read_bytes())
            paper.verify(targets)

    def test_begin_again_checks_the_supplies_and_permission_to_join(self):
        text = (paper.ROOT / "begin-again" / "begin-again.md").read_text(encoding="utf-8")
        goals = list(printed.begin_again(text))
        self.assertIn("Delivery.originals.map Reach.Piece.slip = [(6,7),(4,3),(6,10)]", goals)
        self.assertTrue(any(g.startswith("Spend.JoinAllowed (21,34) (15,22)") for g in goals))
        self.assertTrue(any(g.startswith("Receipt.ordinary") and "(377,424)" in g and "(801,424)" in g
                            for g in goals))
        # The column sums still agree, but the two slips can no longer join.
        changed = text.replace("(21,34)+(15,22)", "(20,34)+(16,22)")
        self.assertTrue(any(g.startswith("Spend.JoinAllowed (20,34) (16,22)")
                            for g in printed.begin_again(changed)))

    def test_reading_copy_inputs(self):
        for source in paper.manuscripts(paper.ROOT):
            with self.subTest(source=source.name):
                text = source.read_text(encoding="utf-8")
                self.assertNotIn("$", text.splitlines())
                self.assertEqual(text.splitlines().count("$$") % 2, 0)
                self.assertNotIn("{{title}}", text)

    def test_moved_paper_still_answers_to_its_title(self):
        note = paper.new(self.root, "One Bit")
        note.write_text("# One Bit\n\n<!-- moved -->\n\n[PDF](https://example.org/book.pdf)\n")
        self.assertEqual(list(paper.find(self.root, "one bit")), [(note, "One Bit")])
        self.assertEqual(paper.manuscripts(self.root), [])
        self.assertNotIn("One Bit", paper.catalogue(self.root))

    def test_briefings_are_searchable_without_becoming_papers(self):
        manuscript = paper.new(self.root, "An Orbit")
        folder = manuscript.parent / "briefings"
        folder.mkdir()
        (folder / "README.md").write_text("# Catalogue of astrometry\n")
        sheet = folder / "distance.md"
        sheet.write_text("# Measuring light\n\nAstrometry and parallaxes.\n")
        self.assertEqual(list(paper.find(self.root, "astrometry")),
                         [(sheet, "Measuring light (briefing)")])
        self.assertEqual(paper.manuscripts(self.root), [manuscript])
        self.assertIn("[Briefings](an-orbit/briefings/README.md)", paper.catalogue(self.root))

    def test_companion_follows_the_book_and_detects_a_stale_table(self):
        source = paper.new(self.root, "Time")
        source.write_text("# Time\n\n> How late?\n\n<!-- page break -->\n\n## An eclipse\n")
        folder = source.parent / "briefings"
        folder.mkdir()
        first, second = folder / "z.md", folder / "a.md"
        first.write_text("# Clocks\n")
        second.write_text("# Shadows\n")
        index = folder / "README.md"
        rows = "| 1 | Time | [Clocks](z.md) |\n| 2 | An eclipse | [Shadows](a.md) |\n"
        index.write_text(rows)
        self.assertEqual(paper.page_order(source), [first, second])
        book, packet = paper.editions([source])
        self.assertEqual(packet.output, folder / "briefings.pdf")
        self.assertEqual(paper.briefing_text(source), "## Clocks\n\n<!-- page break -->\n\n## Shadows")
        book.output.touch()
        self.index.write_text(paper.catalogue(self.root))
        with self.assertRaisesRegex(ValueError, "missing PDF"):
            paper.check(self.root, [book, packet])
        packet.output.touch()
        with patch.object(paper, "render", return_value=b""), \
             patch.object(paper.subprocess, "run", return_value=paper.subprocess.CompletedProcess(
                 [], 0, stdout="Pages: 3")):
            with self.assertRaisesRegex(ValueError, "expected 2 printed pages"):
                paper.verify([book, packet])
        for broken in (rows.replace("eclipse", "echo"), rows.replace("a.md", "z.md"),
                       rows.replace("| 2 ", "| 3 "), rows.replace("z.md", "gone.md")):
            index.write_text(broken)
            with self.assertRaises(ValueError):
                paper.page_order(source)
            # A draft can be printed alone while its companion is being revised.
            self.assertEqual(list(paper.editions([source])), [book, packet])
            paper.check(self.root, [book])
            with self.assertRaises(ValueError):
                paper.check(self.root, [book, packet])

    def test_print_plan_includes_the_illustrated_edition(self):
        one = paper.new(self.root, "One")
        penny = paper.new(self.root, "Penny For Your Thoughts?")
        penny.with_suffix(".tex").touch()
        with self.assertRaisesRegex(ValueError, "build.py"):
            list(paper.editions([penny]))
        (penny.parent / "build.py").touch()
        targets = list(paper.editions(paper.manuscripts(self.root)))
        self.assertEqual([(e.kind, e.source) for e in targets],
                         [("paper", one), ("illustrated", penny)])

    def test_failed_build_and_fresh_comparison_leave_the_book_alone(self):
        sources = [paper.new(self.root, name) for name in ("One", "Two")]
        targets = list(paper.editions(sources))
        for e in targets:
            e.output.write_bytes(b"old")
        saved = self.index.read_bytes()
        with patch.object(paper, "render", side_effect=[b"new", ValueError("missing font")]):
            with self.assertRaisesRegex(ValueError, "missing font"):
                paper.build(self.root, targets)
        with patch.object(paper, "render", side_effect=[b"old", b"new"]):
            with self.assertRaisesRegex(ValueError, "two.pdf"):
                paper.verify(targets)
        self.assertEqual([e.output.read_bytes() for e in targets], [b"old", b"old"])
        self.assertEqual(self.index.read_bytes(), saved)
