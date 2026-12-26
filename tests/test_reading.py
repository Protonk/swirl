"""Exercise the reading room with small local files and no network."""

from contextlib import ExitStack, redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from reading import fetch


class ReadingIndexTests(unittest.TestCase):
    def test_edition_links(self):
        names = [line.split()[1] for line in (fetch.ROOM / "SHA256SUMS")
                 .read_text(encoding="utf-8").splitlines()]
        self.assertCountEqual(names, [*fetch.URLS, "it-hath-no-bottom-coda.pdf"])
        index = (fetch.ROOM / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("](cache/", index)
        for url in fetch.URLS.values():
            self.assertIn(url, index)


class ReadingTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.room = Path(tmp.name)
        self.source = self.room / "originals"
        self.source.mkdir()
        self.cache = self.room / "cache"
        self.coda = "it-hath-no-bottom-coda.pdf"
        names = [*fetch.URLS, self.coda]
        lines = []
        for name in names:
            content = name.encode()
            (self.source / name).write_bytes(content)
            lines.append(f"{sha256(content).hexdigest()}  {name}")
        (self.room / "SHA256SUMS").write_text("\n".join(lines), encoding="utf-8")
        stack = ExitStack()
        self.addCleanup(stack.close)
        stack.enter_context(patch.object(fetch, "ROOM", self.room))
        stack.enter_context(patch.object(fetch, "urlopen", side_effect=AssertionError("offline")))

    def invoke(self, *args):
        output = StringIO()
        with redirect_stdout(output):
            code = fetch.main(list(args))
        return code, output.getvalue()

    def test_ten_and_eleven(self):
        self.assertEqual(len(fetch.URLS), 10)
        source = ["--from-dir", str(self.source)]
        self.assertEqual(self.invoke("--available", *source)[0], 0)
        self.assertEqual({f.name for f in self.cache.iterdir()}, set(fetch.URLS))
        self.assertEqual(self.invoke("--available", "--check")[0], 0)
        self.assertEqual(self.invoke("--check")[0], 1)
        self.assertEqual(self.invoke(*source)[0], 0)
        self.assertEqual(self.invoke("--check")[0], 0)

    def test_explicit_replacement(self):
        self.cache.mkdir()
        old = self.cache / self.coda
        old.write_bytes(b"old")
        args = ["--from-dir", str(self.source)]
        status, message = self.invoke(*args)
        self.assertEqual(status, 1)
        self.assertIn("Cached SHA-256 mismatch", message)
        self.assertEqual(old.read_bytes(), b"old")
        supplied = self.source / self.coda
        supplied.write_bytes(b"bad")
        status, message = self.invoke("--replace", *args)
        self.assertEqual(status, 1)
        self.assertIn("Source SHA-256 mismatch", message)
        self.assertEqual(old.read_bytes(), b"old")
        supplied.write_bytes(self.coda.encode())
        self.assertEqual(self.invoke("--replace", *args)[0], 0)
        self.assertEqual(old.read_bytes(), supplied.read_bytes())

    def test_check_is_offline(self):
        status, message = self.invoke("--check")
        self.assertEqual(status, 1)
        self.assertIn("Missing from cache", message)
        self.assertFalse(self.cache.exists())
