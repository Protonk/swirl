"""Check what leaves the checkout, including failure before publication."""

from contextlib import redirect_stderr, redirect_stdout
import io
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

from swirl import editions
from swirl.portable import check_page, inline


class Editions(unittest.TestCase):
    def test_generated_files_are_current(self):
        changed = editions.prepare(editions.printers())
        self.assertFalse(list(changed), f"Run python3 -m swirl.editions write for {list(changed)}")

    def test_every_download_in_the_catalogue_carries_its_code(self):
        figures = editions.ROOT / "figures"
        table = (figures / "README.md").read_text(encoding="utf-8").split("## Take one file\n")[1]
        rows = table.split("\n## ", 1)[0].splitlines()
        paths = set()
        for row in rows:
            if row.startswith("| ["):
                link = re.match(r"\| \[.*?\]\(([^)]+)\)", row)
                self.assertIsNotNone(link, row)
                paths.add((figures / urlsplit(link[1]).path).resolve())
        self.assertTrue(paths)
        for path in sorted(paths):
            with self.subTest(page=path):
                check_page(path.read_text(encoding="utf-8"))

    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "index.html"
        (self.root / "one.js").write_text("first();")
        (self.root / "two.js").write_text("second();")
        self.tags = """<script src='one.js'></script>
<script
 type="text/javascript" src="two.js"></script>"""
        self.source.write_text(self.tags)

    def test_quotes_whitespace_and_script_order(self):
        output = inline(self.source, self.tags)
        self.assertLess(output.index("first();"), output.index("second();"))
        with self.assertRaisesRegex(ValueError, "one.js"):
            check_page("<script>second();</script><script>first();</script>", self.source)

    def test_a_file_next_door_cannot_rescue_a_download(self):
        for tag in ("<script defer src='one.js'></script>", "<link href='theme.css' rel='stylesheet'>"):
            with self.subTest(tag=tag), self.assertRaisesRegex(ValueError, "external"):
                check_page(tag)
        with self.assertRaisesRegex(ValueError, "external"):
            inline(self.source, self.tags.replace("src=", "defer src="))

    def test_script_delimiters_in_valid_javascript(self):
        for sample in ("// </script>\nfirst();", "const sample = '<!-- <script>';"):
            (self.root / "one.js").write_text(sample)
            with self.subTest(sample=sample), self.assertRaisesRegex(ValueError, "one.js"):
                inline(self.source, self.tags)

    def test_check_reports_all_changes_and_write_validates_before_replacing(self):
        first, last = self.root / "a.html", self.root / "b.html"
        first.write_bytes(b"old")
        jobs = [(first, lambda: "new", None), (last, lambda: "second", None)]
        with patch.object(editions, "ROOT", self.root), patch.object(editions, "printers", return_value=jobs):
            errors = io.StringIO()
            with redirect_stderr(errors):
                self.assertEqual(editions.main(["check"]), 1)
            for name in ("a.html", "b.html", "swirl.editions write"):
                self.assertIn(name, errors.getvalue())
            self.assertEqual(first.read_bytes(), b"old")
            self.assertFalse(last.exists())
            jobs.append((self.root / "bad.html", lambda: self.tags, None))
            with redirect_stderr(errors), self.assertRaises(SystemExit):
                editions.main(["write"])
            self.assertIn("bad.html", errors.getvalue())
            self.assertEqual(first.read_bytes(), b"old")
            self.assertFalse(last.exists())
            jobs.pop()
            with redirect_stdout(io.StringIO()):
                self.assertEqual(editions.main(["write"]), 0)
                self.assertEqual(editions.main(["check"]), 0)
            self.assertEqual(first.read_bytes(), b"new")
            self.assertEqual(last.read_bytes(), b"second")
