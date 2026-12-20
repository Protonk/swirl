"""Print the offline six-ticket game from the actual post. No second simulator."""

from itertools import islice, product
import json
from pathlib import Path

from ..dido import road_from_receipts
from .post import World, run
from .shear import SCALE, THRESHOLD


OUTPUT = Path(__file__).resolve().parents[2] / "figures/three-clocks/index.html"


def record(meeting, films):
    """Share a switch-by-switch strip between all visits with identical local work."""
    before = meeting.before
    a, b, _ = before.desk
    left, right = before.row(a), before.row(b)
    payer = meeting.payer
    key = left[0] + right[0] + (str(before.desk.index(payer)) if payer else "-")
    frames = []
    for i, gate in meeting.repair:
        if payer == a:
            left = gate.bits
        else:
            right = gate.bits
        frames.append([left + right, i + 3 * (payer == b)])
    frames.append([left + right, None])  # Cross both vacant links.
    for i, gate in meeting.joined:
        frames.append([gate.bits, i])
    if films.setdefault(key, frames) != frames:
        raise ValueError("the same local opening gave two different films")
    lo, hi = meeting.sample.speed()
    return dict(desk=before.desk, signs=before.signs(), road=before.direct,
                letters=meeting.letters, low=int(lo * SCALE), high=int(hi * SCALE),
                bright=meeting.bright, payer=payer, film=key, ticket=meeting.ticket,
                next=meeting.after.desk, final=meeting.after.signs())


def edition():
    films, rolls, verdicts = {}, {}, {}
    for signs, direct, live, cycle in product(product("+-", repeat=3), (3, 4), (0, 1), (0, 1)):
        opening = "".join(signs)
        post = run(World.start(opening, direct), live=live, cycle=cycle)
        key = f"{opening}/{direct}/{live}/{cycle}"
        visits = [record(m, films) for m in islice(post, 12)]
        rolls[key] = visits
        tape = "".join(m["ticket"] for m in visits[:6])
        verdicts[tape] = road_from_receipts(tape)
    return dict(films=films, rolls=rolls, verdicts=verdicts, scale=SCALE, threshold=float(THRESHOLD))


def standalone():
    folder = OUTPUT.parent
    page = (folder / "desk.html.in").read_text(encoding="utf-8")
    data = edition()
    rolls = data.pop("rolls")
    # Keep a line per opening in the print.
    script = ["const edition = " + json.dumps(data, separators=(",", ":")) + ";",
              "edition.rolls = {};"]
    for key, visits in rolls.items():
        payload = json.dumps(visits, separators=(",", ":"))
        script.append(f'edition.rolls["{key}"] = {payload};')
    return (page.replace("/* STYLE */", (folder / "desk.css").read_text(encoding="utf-8"))
                .replace("/* FILMS */", "\n".join(script))
                .replace("/* PLAYER */", (folder / "desk.js").read_text(encoding="utf-8")))


if __name__ == "__main__":
    OUTPUT.write_text(standalone(), encoding="utf-8")
