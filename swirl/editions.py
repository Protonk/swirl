"""Compare generated players with their sources and check hand-edited downloads."""

import argparse
from importlib import import_module
from pathlib import Path
import re
import runpy
from tempfile import NamedTemporaryFile
import sys
from urllib.parse import urlsplit

from .portable import check_page


ROOT = Path(__file__).resolve().parents[1]
HAND = ("meetings.html", "bluff.html", "tabanrng.html")


def catalogue():
    figures = ROOT / "figures"
    text = (figures / "README.md").read_text(encoding="utf-8")
    _, marker, table = text.partition("## Take one file\n")
    if not marker:
        raise ValueError("missing Take one file table")
    rows = table.split("\n## ", 1)[0]
    paths = set()
    for row in rows.splitlines():
        if row.startswith("| ["):
            link = re.match(r"\| \[.*?\]\(([^)]+)\)", row)
            if not link:
                raise ValueError(f"missing player link in {row}")
            url = urlsplit(link[1])
            if url.scheme == "https":
                continue
            paths.add((figures / url.path).resolve())
    return paths


def printers(errors):
    for path in sorted((ROOT / "figures").rglob("pack.py")):
        try:
            printer = runpy.run_path(str(path))
            source = path.with_name("index.html.in")
            if not source.exists():
                source = path.with_name("index.html")
            yield printer["OUTPUT"], printer["standalone"], source
        except (Exception, SystemExit) as error:
            errors.append(f"{path}: {error}")
    for name in ("swirl.letterpress", "swirl.openwork", "swirl.universe.press"):
        try:
            printer = import_module(name)
            yield printer.OUTPUT, printer.standalone, None
        except (Exception, SystemExit) as error:
            errors.append(f"{name}: {error}")


def prepare(jobs, errors):
    """Validate every candidate before replacing any published file."""
    changed = {}
    for output, render, source in jobs:
        try:
            text = render()
            check_page(text, source)
            data = text.encode("utf-8")
            if not output.exists() or output.read_bytes() != data:
                changed[output] = data
        except (Exception, SystemExit) as error:
            errors.append(f"{output}: {error}")
    return changed


def replace(output, data):
    output.parent.mkdir(parents=True, exist_ok=True)
    file = NamedTemporaryFile(dir=output.parent, delete=False)
    temporary = Path(file.name)
    try:
        with file:
            file.write(data)
        temporary.chmod(output.stat().st_mode & 0o777 if output.exists() else 0o644)
        temporary.replace(output)
    finally:
        temporary.unlink(missing_ok=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("check", "write"),
                        help="check all downloads or replace stale generated pages only")
    args = parser.parse_args(argv)
    errors = []
    jobs = list(printers(errors))
    changes = prepare(jobs, errors)
    hand = {ROOT / "figures" / name for name in HAND}
    for path in sorted(hand):
        try:
            check_page(path.read_text(encoding="utf-8"))
        except (ValueError, OSError) as error:
            errors.append(f"{path}: {error}")
    outputs = {path for path, _, _ in jobs}
    try:
        listed = catalogue()
        for name in sorted(listed ^ (outputs | hand)):
            errors.append(f"Catalogue and printers disagree about {name}")
    except (ValueError, OSError) as error:
        errors.append(f"figures/README.md: {error}")
    if errors or (args.action == "check" and changes):
        for error in errors:
            print(error, file=sys.stderr)
        for output in changes:
            print(f"Stale or missing: {output}", file=sys.stderr)
        if changes:
            print("Run python3 -m swirl.editions write", file=sys.stderr)
        return 1
    for done, (output, data) in enumerate(changes.items()):
        try:
            replace(output, data)
        except OSError as error:
            print(f"{output}: {error}. Replaced {done} of {len(changes)} files.", file=sys.stderr)
            return 1
        print(f"Wrote {output.relative_to(ROOT)}")
    print(f"{len(jobs)} generated editions current. Checked resources in {len(hand)} hand-edited pages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
