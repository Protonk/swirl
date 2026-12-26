"""Check or rebuild the generated single-file players from the repository root."""

import argparse
from importlib import import_module
from pathlib import Path
import runpy
import sys

from .portable import check_page


ROOT = Path(__file__).resolve().parents[1]


def printers():
    for path in sorted((ROOT / "figures").rglob("pack.py")):
        printer = runpy.run_path(str(path))
        source = path.with_name("index.html.in")
        if not source.exists():
            source = path.with_name("index.html")
        yield printer["OUTPUT"], printer["standalone"], source
    for name in ("swirl.letterpress", "swirl.openwork", "swirl.universe.press"):
        printer = import_module(name)
        yield printer.OUTPUT, printer.standalone, None


def prepare(jobs):
    """Validate every candidate before replacing any published file."""
    changed = {}
    for output, render, source in jobs:
        try:
            text = render()
            check_page(text, source)
            data = text.encode("utf-8")
            if not output.exists() or output.read_bytes() != data:
                changed[output] = data
        except (OSError, ValueError) as error:
            raise ValueError(f"{output}: {error}") from error
    return changed


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("check", "write"),
                        help="compare all editions or replace the ones that differ")
    args = parser.parse_args(argv)
    try:
        jobs = list(printers())
        changes = prepare(jobs)
        if changes and args.action == "check":
            for output in changes:
                print(f"Stale or missing: {output.relative_to(ROOT)}", file=sys.stderr)
            print("Run python3 -m swirl.editions write", file=sys.stderr)
            return 1
        for output, data in changes.items():
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(data)
            print(f"Wrote {output.relative_to(ROOT)}")
        print(f"{len(jobs)} single-file editions current")
    except (OSError, ValueError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
