"""Rebuild the three sets of cards from public replies and count each question."""

import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1])]
import deal


def check(archive):
    plan = json.loads((archive / "plan.json").read_text())
    seats, partners = deal.plan()
    if partners != plan["partners"] or [list(row) for row in seats] != plan["seats"]:
        raise ValueError("Roster or partner change")
    answers = {}
    for s in partners:
        body = (archive / "replies" / (s + ".md")).read_text()
        parts = [section.strip().split("\n\n", 1) for section in body.split("\n## ")[1:]]
        answers[s] = {key.lower(): text for key, text in parts}
        if len(parts) != len(answers[s]) or not all(answers[s].values()):
            raise ValueError(f"Missing or repeated answer at {s}")

    order = {s: [] for s in partners}
    for stage in deal.ROUNDS:
        for s, cards in deal.packets(stage, answers).items():
            order[s].extend(cards)
            body = json.dumps(cards, ensure_ascii=False, indent=2).encode()
            if hashlib.sha256(body).hexdigest() != plan["sha256"][stage][s]:
                raise ValueError(f"Different {stage} cards for {s}. Check source {plan['source']}")
    for s in partners:
        if list(answers[s]) != order[s]:
            raise ValueError(f"Changed answer order at {s}")
    print(sum(map(len, order.values())), "replies in", len(seats), "sessions")
    return seats, partners, answers


def masks(path, partners, answers):
    """Group the answers by referee. Pair a defence with the challenge received."""
    path.mkdir(parents=True, exist_ok=False)
    for name, keys in (("questions", ("field", "question", "cache")),
                       ("decimals", ("point", "printer", "repair")),
                       ("letters", ("letter", "challenge", "defence"))):
        parts = []
        for s in sorted(answers):
            parts.append(f"# {s}")
            for key in keys:
                author = partners[s] if key == "challenge" else s
                parts.append(f"## {key}\n{answers[author][key]}")
        (path / (name + ".md")).write_text("\n\n".join(parts) + "\n")


def report(seats, archive):
    arms = {s: arm for s, m, _, arm in seats}
    families = {s: m for s, m, _, arm in seats}
    groups = [[s for s in arms if arms[s] == a] for a in "ABCD"]
    groups.extend([[s for s in arms if families[s] == m] for m in deal.flight.MODELS])
    groups.append(list(arms))
    print("Supported or yes     A   B   C   D  Sol Luna All")
    for name in ("field", "letter", "decimal"):
        with (archive / "review" / (name + ".csv")).open(newline="") as stream:
            table = list(csv.DictReader(stream))
        if [r["seat"] for r in table] != list(arms) or not all(r["note"] for r in table):
            raise ValueError(f"Check seats and notes in {name}")
        for key in table[0]:
            if key in ("seat", "note", "subject", "change"):
                continue
            allowed = ("N", "Y") if key == "zero" else ("I", "X", "S")
            if any(r[key] not in allowed for r in table):
                raise ValueError(f"Unexpected mark for {key}")
            supported = {r["seat"] for r in table if r[key] == allowed[-1]}
            print(f"{key:19}", *(f"{len(supported.intersection(g)):3}" for g in groups))
        if name == "letter":
            print("Received changes", dict(Counter(row["change"] for row in table)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=HERE)
    parser.add_argument("--masks", type=Path, help="prepare three masked readings in a new folder")
    args = parser.parse_args()
    seats, partners, answers = check(args.archive)
    if args.masks:
        masks(args.masks, partners, answers)
    else:
        report(seats, args.archive)
