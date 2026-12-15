"""Prepare one reader's copy of A Split with a History, with the answers held back."""

import argparse
from pathlib import Path
import re
from shutil import copyfile
from subprocess import check_output


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PAPER = "papers/a-split-with-a-history/a-split-with-a-history.md"
EDITIONS = {
    "first": "c111c3e0f58c59170518e3c5d1ab1ffc9d97a19a",
    "revised": "cd7cff483cdebdcc80aae9ffe0bbf73751fba4ff",
}


def unlink(text):
    return re.sub(r"\[([^\]]+)\]\[[^\]]+\]", r"\1", text)


def page(text):
    text = re.sub(r"^\[[^]]+\]: .*$", "", text, flags=re.M)
    return re.sub(r"\[\^[a-z]+\]", "", unlink(text)).strip()


def deal(out, edition):
    if edition == "working":
        paper = (ROOT / PAPER).read_text()
    else:
        paper = check_output(
            ["git", "show", f"{EDITIONS[edition]}:{PAPER}"], cwd=ROOT, text=True
        )
    pages = paper.split("<!-- page break -->")
    notes = re.findall(r"^\[\^[a-z]+\]: (.*)$", paper, re.M)
    if (len(pages) <= 15 or len(notes) != 15
            or not pages[15].strip().startswith("## geometer, compute thyself")):
        raise ValueError("Check the page breaks and one-line footnotes in this edition.")

    out.mkdir()
    (out / "returns").mkdir()
    for name, rows in (
        ("first", map(page, pages[:15])),
        ("footnotes", map(unlink, notes)),
        ("second", map(page, pages[15:])),
    ):
        (out / f"{name}.md").write_text("\n\n".join(rows) + "\n")
    for card in ("invitation.md", "visit.md"):
        copyfile(HERE / "cards" / card, out / card)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="a new directory for this reader")
    parser.add_argument("--edition", choices=[*EDITIONS, "working"], default="revised")
    args = parser.parse_args()
    deal(args.directory, args.edition)
