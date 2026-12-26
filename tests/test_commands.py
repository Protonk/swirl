"""Exercise the same replay selection and site staging used from the root."""

from contextlib import redirect_stderr, redirect_stdout
import io
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import experiments
from swirl import stage


class ReplaySelection(unittest.TestCase):
    def test_list_default_and_requested_order(self):
        calls = []
        replays = {name: lambda name=name: calls.append(name) for name in ("z", "a")}
        output = io.StringIO()
        with patch.object(experiments, "REPLAYS", replays), redirect_stdout(output):
            experiments.main(["--list"])
            self.assertEqual(output.getvalue().splitlines(), ["z", "a"])
            self.assertEqual(calls, [])
            experiments.main([])
            self.assertEqual(calls, ["z", "a"])
            calls.clear()
            experiments.main(["a", "z", "a"])
            self.assertEqual(calls, ["a", "z", "a"])

    def test_unknown_name_stops_before_first_replay(self):
        error = io.StringIO()
        with patch.object(experiments, "REPLAYS", {"first": lambda: self.fail("started")}), \
                redirect_stderr(error), self.assertRaises(SystemExit) as caught:
            experiments.main(["first", "missing"])
        self.assertEqual(caught.exception.code, 2)
        self.assertIn("missing", error.getvalue())
        self.assertIn("--list", error.getvalue())


class SiteStaging(unittest.TestCase):
    def test_staging_preserves_downloads_and_rewrites_only_published_links(self):
        page = Path("after-you/index.html")
        download = stage.ROOT / "figures" / page
        original = download.read_bytes()
        note = "notes/AFTER-YOU.md#find-the-marks"
        self.assertIn("../../" + note, original.decode())
        with TemporaryDirectory() as directory:
            site = Path(directory) / "upload"
            stage.stage(site)
            published = (site / page).read_text(encoding="utf-8")
            self.assertIn(stage.REPO + note, published)
            self.assertNotIn('href="../../', published)
            self.assertEqual(download.read_bytes(), original)
            for name, source in (("index.html", "site/index.html"),
                                 ("sky/index.html", "figures/ant-sky/offline/one-ant.html"),
                                 ("sky/horizon.jpg", "figures/ant-sky/horizon.jpg")):
                self.assertEqual((site / name).read_bytes(), (stage.ROOT / source).read_bytes())
            with self.assertRaises(FileExistsError):
                stage.stage(site)

    def test_cannot_stage_inside_the_source(self):
        with TemporaryDirectory() as directory, patch.object(stage, "ROOT", Path(directory).resolve()):
            (stage.ROOT / "site").mkdir()
            with self.assertRaisesRegex(ValueError, "outside site"):
                stage.stage(stage.ROOT / "site" / "nested")
