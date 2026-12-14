"""The manuscript workflow must be usable without a local TeX installation."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from papers import paper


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

    def test_reading_copy_inputs(self):
        for source in paper.manuscripts(paper.ROOT):
            with self.subTest(source=source.name):
                text = source.read_text(encoding="utf-8")
                self.assertNotIn("$", text.splitlines())
                self.assertEqual(text.splitlines().count("$$") % 2, 0)
                self.assertNotIn("{{title}}", text)
