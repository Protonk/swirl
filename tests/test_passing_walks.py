"""The local drawing must open without access to any other files."""
import runpy
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parents[1] / "figures" / "five-returns" / "passing"


class InPassing(unittest.TestCase):
    def test_standalone_drawing(self):
        pack = runpy.run_path(str(HERE / "pack.py"))
        page = pack["OUTPUT"].read_text(encoding="utf8")
        self.assertEqual(page, pack["standalone"]())
        self.assertNotRegex(page, r"<script\b[^>]*\bsrc\s*=")
        self.assertIn('href="data:image/svg+xml;base64,', page)
        # Both dependencies live outside the page's directory.
        for script in ("../roads.js", "../../../site/journeys.js"):
            self.assertIn((HERE / script).read_text(encoding="utf8"), page)
        self.assertLess(page.index("</template>"), page.index("<script>"))
