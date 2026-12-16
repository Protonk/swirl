"""Draw the three plates, then typeset Penny For Your Thoughts? with pdfLaTeX."""

import argparse
import os
from pathlib import Path
from shutil import copyfile
from subprocess import run
from tempfile import TemporaryDirectory

import reportlab
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas


HOME = Path(__file__).resolve().parent
PAPER = "penny-for-your-thoughts"
INK, GREEN, COPPER = "#172820", "#12594F", "#974322"
GRAY, RULE, WHITE = "#53625E", "#98ABA4", "#FFFFFF"
WIDTH = 468


def label(c, x, y, s, size=10, color=INK, bold=False, align="center"):
    c.setFont("Strong" if bold else "Type", size)
    c.setFillColor(HexColor(color))
    draw = {"left": c.drawString, "center": c.drawCentredString, "right": c.drawRightString}
    draw[align](x, y, s)


def line(c, x1, y1, x2, y2, color=RULE, width=.7, dash=()):
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(width)
    c.setDash(dash)
    c.line(x1, y1, x2, y2)
    c.setDash()


def plate(path, height):
    c = Canvas(str(path), pagesize=(WIDTH, height), invariant=1, initialFontName="Type")
    c.setLineCap(1)
    return c


def clock(path):
    """Intervals end at half marks. The reader supplies the four missing readings."""
    c = plate(path, 133)
    line(c, 9, 100, 459, 100, GRAY, 1)
    for n in range(4):
        x = 18+144*n
        line(c, x, 94, x, 108, INK, 1.3)
        label(c, x, 115, str(n), 11)
    for j in range(3):
        x = 90 + 144*j
        label(c, x, 115, f"{j}.5", 11, GREEN, True)
        line(c, x, 96, x, 108, GREEN, 1)
        c.setFillColor(HexColor(GREEN))
        c.circle(x, 100, 3, fill=1, stroke=0)
        line(c, x, 90, x, 15, RULE, .6, (2, 3))
    for left in (90, 234):
        for dx, word in ((28, "open"), (116, "close")):
            x = left + dx
            label(c, x, 72, word, 9, GRAY)
            line(c, x-15, 48, x+15, 48, INK, .8)
        label(c, left+72, 48, "to", 9, GRAY)
        label(c, left+72, 17, "0", 16, COPPER, True)
    label(c, 7, 20, "On the slips", 9, COPPER, align="left")
    c.save()


def paths(path):
    """A move of paper slips. Dashed trace denotes the slip initially under the coin."""
    c = plate(path, 113)
    for x, head, swap in [(0, "Leave both in place", False), (244, "Exchange them", True)]:
        label(c, x+112, 97, head, 10.5, INK, True)
        for y, word in ((68, "incoming"), (26, "held")):
            label(c, x+53, y-3, word, 9.3, GRAY, align="right")
        for y, word in ((68, "outgoing"), (26, "held")):
            label(c, x+174, y-3, word, 9.3, GRAY, align="left")
        for i, (y, name, color) in enumerate(((26, "b", COPPER), (68, "a", GREEN))):
            end = 94-y if swap else y
            lo, hi = x+80, x+147
            if swap and i:
                line(c, lo, y, hi, end, WHITE, 5)
            line(c, lo, y, hi, end, color, 1.4, () if i else (4, 2.5))
            for pos, level in ((x+69, y), (x+158, end)):
                c.setLineWidth(.9)
                c.setStrokeColor(HexColor(color))
                c.rect(pos-10, level-11, 20, 22)
                label(c, pos, level-4, name, 11, color, True)
    line(c, 234, 12, 234, 106)
    c.save()


def mail(path):
    c = plate(path, 121)
    for i in range(5):
        x = 119 + 79*i
        label(c, x, 108, str(i+1), 9, GRAY, True)
        color = RULE if i % 2 else GREEN
        c.setStrokeColor(HexColor(color))
        c.setLineWidth(.9)
        c.rect(x-23, 65, 46, 29)
        for sign in (-1, 1):
            line(c, x+sign*23, 94, x, 76, color, .9)
            line(c, x+sign*23, 65, x+sign*7, 81, color, .8)
        if i % 2:
            line(c, x-19, 59, x+19, 100, WHITE, 4)
            line(c, x-19, 59, x+19, 100, COPPER, 1.8)
            label(c, x, 43, "lost", 9, COPPER)
        else:
            line(c, x, 60, x, 32)
            label(c, x, 13, ("?", "any", "?")[i//2], 13, GREEN, True)
    label(c, 6, 108, "Interval", 9, GRAY, align="left")
    label(c, 6, 76, "Alice sends", 9, GRAY, align="left")
    label(c, 6, 15, "Dido keeps", 9, GRAY, align="left")
    c.save()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HOME / (PAPER + ".pdf"))
    args = parser.parse_args()
    fonts = Path(reportlab.__file__).parent / "fonts"
    for name, font in (("Type", "Vera.ttf"), ("Strong", "VeraBd.ttf")):
        pdfmetrics.registerFont(TTFont(name, str(fonts / font)))
    with TemporaryDirectory() as directory:
        work = Path(directory)
        for draw in (clock, paths, mail):
            draw(work / (draw.__name__ + ".pdf"))
        copyfile(HOME / (PAPER + ".tex"), work / (PAPER + ".tex"))
        env = dict(os.environ, SOURCE_DATE_EPOCH="1797206400", FORCE_SOURCE_DATE="1")
        for _ in range(2):
            run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", PAPER + ".tex"],
                cwd=work, env=env, check=True)
        warnings = ("Overfull", "Missing character", "LaTeX Warning", "pdfTeX warning")
        for log_line in (work / (PAPER + ".log")).read_text().splitlines():
            if log_line.startswith(warnings):
                raise ValueError(log_line)
        copyfile(work / (PAPER + ".pdf"), args.output)


if __name__ == "__main__":
    main()
