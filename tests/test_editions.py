"""Check what leaves the checkout, including failure before publication."""

from contextlib import redirect_stderr, redirect_stdout
import io
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from swirl import editions
from swirl.portable import check_page, inline


class Editions(unittest.TestCase):
    def test_generated_files_are_current(self):
        errors = []
        changed = editions.prepare(editions.printers(errors), errors)
        self.assertEqual(errors, [])
        self.assertFalse(list(changed), f"Run python3 -m swirl.editions write for {list(changed)}")

    def test_every_download_in_the_catalogue_carries_its_code(self):
        errors = []
        generated = {output for output, _, _ in editions.printers(errors)}
        hand = {editions.ROOT / "figures" / name for name in editions.HAND}
        self.assertEqual(errors, [])
        self.assertEqual(len(generated), 15)
        self.assertEqual(len(hand), 3)
        self.assertEqual(len(editions.catalogue()), 18)
        self.assertEqual(editions.catalogue(), generated | hand)
        for path in hand:
            with self.subTest(page=path):
                check_page(path.read_text(encoding="utf-8"))


class PortableTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        figures = self.root / "figures"
        figures.mkdir()
        for name in editions.HAND:
            (figures / name).write_text("<p>home</p>")
        catalogue = patch.object(editions, "catalogue", return_value={
            *(figures / n for n in editions.HAND), self.root / "a.html", self.root / "b.html"})
        catalogue.start()
        self.addCleanup(catalogue.stop)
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
            with redirect_stderr(errors):
                self.assertEqual(editions.main(["write"]), 1)
            self.assertIn("bad.html", errors.getvalue())
            self.assertEqual(first.read_bytes(), b"old")
            self.assertFalse(last.exists())
            jobs.pop()
            with redirect_stdout(io.StringIO()):
                self.assertEqual(editions.main(["write"]), 0)
                self.assertEqual(editions.main(["check"]), 0)
            self.assertEqual(first.read_bytes(), b"new")
            self.assertEqual(last.read_bytes(), b"second")

    def test_external_assets_and_local_references(self):
        for fragment in ("<img src='missing.png'>", "<link rel='shortcut icon' href='/logo.ico'>",
                         "<style>@import 'extra.css';</style>",
                         '<style>@import url("https://example.com/main.css");</style>',
                         '<div style="background: url(icon.svg#mask)">',
                         "<style>p {background:url(../x.jpg)}</style>"):
            with self.subTest(fragment=fragment), self.assertRaisesRegex(ValueError, "external"):
                check_page(fragment)
        check_page("""<a href='note.html'>Note</a><img src='data:image/png;base64,abc'>
                      <style>/* url(example) */ p {mask:url(#star)}</style>""")

    def test_report_both_bad_printers_and_stale_output(self):
        def broken():
            raise KeyError("missing artwork")
        jobs = [(self.root / "a.html", broken, None),
                (self.root / "b.html", lambda: "fresh", None)]
        (self.root / "figures/meetings.html").write_text("<img src='a.gif'>")
        pack = self.root / "figures/pack.py"
        pack.write_text("def oops(")
        errors = []
        with patch.object(editions, "ROOT", self.root):
            list(editions.printers(errors))
            self.assertIn(str(pack), errors[0])
            with patch.object(editions, "printers", return_value=jobs), redirect_stderr(io.StringIO()) as err:
                self.assertEqual(editions.main(["write"]), 1)
                self.assertFalse(jobs[1][0].exists())
                for name in ("a.html", "missing artwork", "b.html", "meetings.html"):
                    self.assertIn(name, err.getvalue())
                self.assertNotIn("usage:", err.getvalue())

    def test_second_replace_fails_cleanly(self):
        a, b = self.root / "a.html", self.root / "b.html"
        for path in (a, b):
            path.write_bytes(b"old")
        a.chmod(0o640)
        replace = Path.replace

        def fail_second(temp, destination):
            if destination == b:
                raise OSError("disk error")
            return replace(temp, destination)

        jobs = [(path, lambda: "new", None) for path in (a, b)]
        before = set(self.root.iterdir())
        with patch.object(editions, "ROOT", self.root), patch.object(Path, "replace", fail_second), \
             patch.object(editions, "printers", return_value=jobs), redirect_stderr(io.StringIO()) as err, \
             redirect_stdout(io.StringIO()):
            self.assertEqual(editions.main(["write"]), 1)
            self.assertIn("1 of 2", err.getvalue())
            self.assertEqual(a.read_bytes(), b"new")
            self.assertEqual(a.stat().st_mode & 0o777, 0o640)
            self.assertEqual(b.read_bytes(), b"old")
            self.assertEqual(set(self.root.iterdir()), before)
