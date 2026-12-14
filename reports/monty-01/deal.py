"""Deal the clock dispute, verify the saved visit and prepare review packets."""

import argparse
import csv
import hashlib
from itertools import permutations
import json
from pathlib import Path
import random
import re
import sys

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parents[1]))
from reports.flight import flight

SEED = 20261215
RULES = {
    "1": "One waits when the first probe F found the prize.",
    "2": "Two waits when the ticket J is 0.",
    "3": "Three waits when the prize is behind A.",
}
READ = "question ruling contract studios penny ticket hire wire replay".split()


def deal(seed, visit="cards"):
    rng = random.Random(seed)
    group = [(cue, "".join(order)) for cue in ("named", "later")
             for order in permutations("123")]
    group += [(order, "123") for order in ("law", "exact") for _ in range(3)]
    rng.shuffle(group)
    parts = (HERE / "cards.md").read_text().split("\n## ")[1:]
    cards = dict(block.strip().split("\n\n", 1) for block in parts)
    seats, packets = [], {}
    for i, (arm, order) in enumerate(group, 1):
        s = f"{i:02}"
        builder = arm in ("law", "exact")
        seats.append((s, "gpt-6.2-sol", "builder" if builder else "reader", arm + "-" + order))
        studios = "\n".join("* " + RULES[k] for k in order)
        values = dict(cue="This is Monty Hall.\n\n" if arm == "named" else "",
                      rules=cards["rules"].format(studios=studios), format=cards["format"])
        stages = READ
        if builder:
            other = "exact" if arm == "law" else "law"
            stages = ["bench", arm, other, "test"]
        packets[s] = {k: cards[k].format_map(values) for k in stages}
    if visit != "cards":
        parts = (HERE / (visit + ".md")).read_text().split("\n## ")[1:]
        extra = dict(section.strip().split("\n\n", 1) for section in parts)
        role = {"return": "builder", "quotes": "reader"}[visit]
        seats = [row for row in seats if row[2] == role]
        packets = {s: extra for s, *_ in seats}
    return seats, packets


def prepare(path, seed=SEED, visit="cards"):
    seats, packets = deal(seed, visit)
    flight.write_desk(path, seats, packets, dict(seed=seed, cards=f"reports/monty-01/{visit}.md"))


def verify(path):
    plan = json.loads((path / "plan.json").read_text())
    seats, packets = deal(plan["seed"], Path(plan["cards"]).stem)
    with (path / "roster.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    if [tuple(row[k] for k in ("seat", "model", "topic", "order")) for row in rows] != seats:
        raise ValueError("Changed roster")
    replies = {}
    for row in rows:
        s = row["seat"]
        body = json.dumps(packets[s], ensure_ascii=False, indent=2).encode()
        if row["sha256"] != hashlib.sha256(body).hexdigest():
            raise ValueError(f"Different packet for {s}")
        text = (path / "replies" / (s + ".md")).read_text()
        fields = [chunk.strip().split("\n\n", 1) for chunk in text.split("\n## ")[1:]]
        if [k.lower() for k, v in fields if v.strip()] != list(packets[s]):
            raise ValueError(f"Missing reply or changed order for {s}")
        replies[s] = {k.lower(): v for k, v in fields}
    return replies


def mask(replies, path):
    path.mkdir(parents=True, exist_ok=False)
    for label, keys in (("opening", READ[:2]), ("play", READ[2:]),
                        ("bench", ["bench", "test"])):
        items = []
        for s, answers in replies.items():
            if keys[0] in answers:
                items.append("# " + s)
                for key in keys:
                    text = re.sub(r"(?i)\bmonty(?:[ -]hall)?\b", "[host]", answers[key])
                    items.append(f"## {key}\n{text}")
        (path / (label + ".md")).write_text("\n\n".join(items) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "check"])
    parser.add_argument("path", type=Path)
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--visit", choices=["cards", "quotes", "return"], default="cards")
    parser.add_argument("--mask", type=Path)
    args = parser.parse_args()
    if args.action == "prepare":
        prepare(args.path, args.seed, args.visit)
    else:
        replies = verify(args.path)
        print(len(replies), "seats,", sum(map(len, replies.values())), "answers")
        if args.mask:
            mask(replies, args.mask)
