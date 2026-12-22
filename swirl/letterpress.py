"""Print an offline two-player edition. Run python3 -m swirl.letterpress."""

from itertools import product
import json
from pathlib import Path

from .after_you import spell, write
from .dido import read_letter, read_marks

OUTPUT = Path(__file__).resolve().parents[1] / "figures/after-you/index.html"
BITS = 4
EXTRA = 8


def readings():
    """Print Dido's answers for every attainable total, before anyone plays."""
    book = {}
    for size in range(1, BITS + 1):
        for bits in product("01", repeat=size):
            for extra in range(EXTRA + 1):
                total = sum(write(spell(bits) + "." * extra))
                # Only the difference matters. Use an ordinary opening as reference.
                book[total] = (read_letter(8, 8 + total), read_marks(8, 8 + total))
    return book


def standalone():
    root = OUTPUT.parent
    page = (root / "desk.html.in").read_text(encoding="utf-8")
    data = dict(bits=BITS, extra=EXTRA, book=readings())
    return (page.replace("/* STYLE */", (root / "desk.css").read_text(encoding="utf-8"))
            .replace("/* SLIPS */", (root.parents[1] / "site" / "slips.js").read_text(encoding="utf-8"))
            .replace("/* READINGS */", "const edition = " + json.dumps(data) + ";")
            .replace("/* PLAYER */", (root / "desk.js").read_text(encoding="utf-8")))


if __name__ == "__main__":
    OUTPUT.write_text(standalone(), encoding="utf-8")
