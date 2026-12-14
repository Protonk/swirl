"""Three visits with the same twenty readers. Use an unused scratch directory."""

import argparse
import json
from pathlib import Path
import random
import sys

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parents[1]))
from reports.flight import flight

ROUNDS = ("first", "swap", "last")
SEED = 20261214


def plan():
    rng = random.Random(SEED)
    group = [(model, arm) for model, arms in zip(flight.MODELS,
             ("AAABBCCDDD", "AABBBCCCDD")) for arm in arms]
    rng.shuffle(group)
    seats = [(f"{i:02}", model, "tube", arm) for i, (model, arm) in enumerate(group, 1)]
    sides = [[s for s, m, _, _ in seats if m == family] for family in flight.MODELS]
    rng.shuffle(sides[1])
    partners = dict(zip(*sides))
    partners.update({b: a for a, b in partners.items()})
    return seats, partners


def packets(stage, answers):
    sections = (HERE / "cards.md").read_text().split("\n## ")[1:]
    cards = dict(section.strip().split("\n\n", 1) for section in sections)
    data = flight.stimuli()
    inserts = flight.packet(data, "tape", "000")
    inserts["papers"] = data["topics"]["tape"]["text"]
    inserts["paper"] = (flight.ROOT / "papers/who-carries-the-one/who-carries-the-one.md").read_text().strip()
    brief = (HERE / "brief.md").read_text().strip()
    seats, partners = plan()
    result = {}
    for seat, _, _, arm in seats:
        if stage == "first":
            order = "field letter question cache point printer repair".split()
            if arm in "BD":
                order = ["deal", "topic", "read"] + order
            inserts["brief"] = brief + "\n\n" if arm in "CD" else ""
        else:
            order = ["challenge" if stage == "swap" else "defence"]
            inserts = answers[partners[seat]]
        result[seat] = {key: cards[key].format_map(inserts) for key in order}
    return result


def run(work, action):
    seats, partners = plan()
    answers = {s: {} for s in partners}
    hashes = {}
    for stage in ROUNDS:
        path = work / stage
        decks = packets(stage, answers)
        if action == stage:
            flight.write_desk(path, seats, decks, dict(seed=SEED, stage=stage, partners=partners))
            return
        rows = list(flight.sessions(path))
        if [row["seat"] for row, _, _ in rows] != [s for s, *_ in seats]:
            raise ValueError("Changed roster")
        hashes[stage] = {}
        for row, cards, missing in rows:
            s = row["seat"]
            if missing:
                raise ValueError(f"{stage} seat {s} still owes {missing}")
            actual = json.loads((path / s / "cards.json").read_text())
            if list(actual.items()) != list(decks[s].items()):
                raise ValueError(f"Prompt changed at {stage} {s}")
            hashes[stage][s] = row["sha256"]
            answers[s].update(cards)
    out = work / "archive"
    (out / "replies").mkdir(parents=True, exist_ok=False)
    record = json.loads((work / "first/plan.json").read_text())
    del record["stage"]
    record.update(seats=seats, sha256=hashes)
    (out / "plan.json").write_text(json.dumps(record, indent=2) + "\n")
    for s, m, _, arm in seats:
        other = partners[s]
        parts = [f"# Reader {s}", f"{m} · {arm} · [Partner {other}]({other}.md#letter) · [Report](../README.md)"]
        for key, value in answers[s].items():
            parts.extend([f"## {key.title()}", value])
        (out / "replies" / (s + ".md")).write_text("\n\n".join(parts) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=[*ROUNDS, "archive"])
    parser.add_argument("work", type=Path)
    args = parser.parse_args()
    run(args.work, args.action)
