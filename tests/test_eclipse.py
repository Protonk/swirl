"""Keep the published ride in step with Freehand and the Klein bottle."""
from pathlib import Path
import runpy
import unittest


class Eclipse(unittest.TestCase):
    def test_portable_copy(self):
        here = Path(__file__).resolve().parents[1] / "figures" / "eclipse"
        pack = runpy.run_path(str(here / "pack.py"))
        self.assertEqual(pack["OUTPUT"].read_text(encoding="utf8"), pack["standalone"]())
