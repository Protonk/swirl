"""Exercise replay publication without a local proof toolchain."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from formal import check


class ReplayTests(unittest.TestCase):
    def test_missing_tools_do_not_start_a_build(self):
        for tool in ("lake", "node"):
            with self.subTest(tool=tool), patch.object(check.shutil, "which",
                    side_effect=lambda name: None if name == tool else name), \
                    patch.object(check, "generate") as generate, redirect_stderr(StringIO()) as errors:
                self.assertEqual(check.main(["--write"]), 1)
                self.assertIn("missing " + tool, errors.getvalue())
                self.assertNotIn("Traceback", errors.getvalue())
                generate.assert_not_called()

    def test_offline_counts_are_the_replay_requirements(self):
        with patch.object(check, "EXPECTED", {"example": 3456}), redirect_stdout(StringIO()) as output:
            self.assertEqual(check.main(["--coverage"]), 0)
            self.assertEqual(output.getvalue().split(), ["example", "3,456"])
            with patch.object(check, "compare", return_value={"example": 3455}):
                with self.assertRaisesRegex(ValueError, "Incomplete replay"):
                    check.replay("")

    def test_missing_output_names_both_commands(self):
        with TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, "formal/check.py --write.*swirl.editions write"):
                check.check_files(Path(directory), {"missing": b"test"})

    def test_replay_reads_all_candidates_before_any_replacement(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            outputs = {path: b"candidate" for path in check.OUTPUTS.values()}
            for name in ("figures", "formal", "site", "notes/fourth", "swirl"):
                (root / name).mkdir(parents=True)
            for name in outputs:
                (root / name).write_bytes(b"installed")
            (root / "formal/check.cjs").touch()
            driver = root / "formal/check.py"
            # Run an actual separate interpreter to expose accidental imports
            # of the previous bindings or reads of the old receipts.
            script = """from pathlib import Path
import swirl.slips
def replay(ledger):
    assert ledger == 'calls'
    assert swirl.slips.candidate
    assert Path('../site/slips.js').read_bytes() == b'candidate'
    assert Path('../notes/fourth/receipts.json').read_bytes() == b'candidate'
"""
            outputs["swirl/slips.py"] = b"candidate = True"
            driver.write_text("import sys; sys.path.insert(0, '..')\n" + script + "    raise SystemExit(7)\n")
            with self.assertRaises(subprocess.CalledProcessError) as failure:
                check.publish(root, outputs, "calls")
            self.assertEqual(failure.exception.returncode, 7)
            for name in outputs:
                self.assertEqual((root / name).read_bytes(), b"installed")
            driver.write_text("import sys; sys.path.insert(0, '..')\n" + script)
            with redirect_stdout(StringIO()):
                check.publish(root, outputs, "calls")
            for name, data in outputs.items():
                self.assertEqual((root / name).read_bytes(), data)
