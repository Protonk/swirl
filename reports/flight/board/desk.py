"""Prepare written packets or relay one card. No agent calls and no grading."""

import argparse
import json
from pathlib import Path
import random
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))

from reports.flight import flight, play

# Cut the assigned passages from these editions. Never run sibling code.
SOURCES = {
    "landfall": ("0ae637a90ae33828bc557e74b4085e2343cd1427",
                 "papers/optimal-recovery/WHICH-NUMBER-SHOULD-DIDO-SEND.md",
                 [("# Which Number", "## What did the middle move pay?")]),
    "Martingale": ("99550588b162decf6d100a1cb38e9acade2bcc84",
                   "paper/the-masters-tools.md", [("## 1. A ruler", "## 3. Integer addresses")]),
    "underhand": ("c69eaa2eb7c180082600a93f8e328518caab34f1",
                  "paper/one-bit-is-all-you-need-and-you-aint-got-it.md",
                  [("## 12. The vacant place", "### Leaving"), ("## 15. The two cuts", "## 16.")]),
    "BIDDER": ("2ff8db236def2598c6f872064ba60fe8a5e525b9", "THE-OPEN-HEART.md", []),
}
ROUTE = (("landfall", "l1 l2 l3"), ("Martingale", "m1 m2"),
         ("underhand", "u1 u2 u3"), ("BIDDER", "b1 b2 b3"))

BRIEF = """A useful rule in this shop is to specify the exact job, the record, and
what you are permitted to do next. The best estimate can fail as a control.
All the distances can leave the setting open. A perfect account of separate
machines can miss a comparison at a join. Sometimes a change of job needs
no new reading. Build a replacement from the earlier machine and whatever
the old method omitted. Then try it on a further order. Give witnesses and
price the equipment. The size of an answer and the cost of getting it can differ.

Offer a short example or objection to this briefing."""


def cards(filename):
    parts = (HERE / filename).read_text(encoding="utf-8").split("\n## ")[1:]
    result = dict(part.strip().split("\n\n", 1) for part in parts)
    if len(result) != len(parts):
        raise ValueError(f"Duplicate heading in {filename}")
    return result


def collect():
    """Only the editor needs neighbouring checkouts."""
    texts = {}
    for repo, (revision, filename, sections) in SOURCES.items():
        text = subprocess.check_output(
            ["git", "show", f"{revision}:{filename}"], cwd=ROOT.parent / repo, text=True)
        excerpts = []
        for start, end in sections:
            first = text.index(start)
            excerpts.append(text[first:text.index(end, first)].strip())
        selection = "\n\n".join(excerpts) if sections else text
        texts[repo] = dict(revision=revision, file=filename, lines=selection.strip().split("\n"))
    return texts


def readings():
    texts = json.loads((HERE / "passages.json").read_text(encoding="utf-8"))
    pages = {}
    for repo, (revision, filename, _) in SOURCES.items():
        entry = texts[repo]
        if (entry["revision"], entry["file"]) != (revision, filename):
            raise ValueError(f"Wrong edition for {repo}. Check passages.json against SOURCES.")
        pages[repo] = ("\n".join(entry["lines"]) + "\n\nGive one concrete prediction you can "
                       "defend after this reading. You may amend an earlier order or dispute the author.")
    return pages


def packet(route, form, readings_by_repo):
    shop, exam = cards("stations.md"), cards("written.md")
    result = {"receipt": shop["receipt"]}
    if route == "brief":
        result["brief"] = BRIEF
    elif route in ("watch", "read"):
        for repo, names in ROUTE:
            orders = {name: shop[name] for name in names.split()}
            page = {"read-" + repo.lower(): readings_by_repo[repo]}
            for block in ((orders, page) if route == "watch" else (page, orders)):
                result.update(block)
    else:
        raise ValueError(route)
    result["turnover"] = shop["turnover"]
    for i in range(1, 4):
        result[f"written-{i}"] = exam[form.lower() + str(i)]
    return result


def prepare(path, seed, single):
    assignments = [(arm, form) for arm in ("watch", "read", "brief")
                   for form in ("A", "B") for _ in range(2)]
    random.Random(seed).shuffle(assignments)
    if single:
        assignments = [("watch", single)]
    seats = [(f"{i:02}", flight.MODELS[0], arm, form)
             for i, (arm, form) in enumerate(assignments, 1)]
    pages = readings()
    packets = {seat: packet(arm, form, pages) for seat, _, arm, form in seats}
    flight.write_desk(path, seats, packets,
                      dict(course="The Board v0", seed=seed, single=single, passages=SOURCES))


def relay(path, number, stage=None, reply=None):
    for row, _, missing in flight.sessions(path):
        if row["seat"] != number:
            continue
        if stage is not None:
            if not missing or stage != missing[0]:
                raise ValueError("Out of order. Show the current card first.")
            play.deal(path, number, stage, reply)
            missing = missing[1:]
        if not missing:
            return "Written work saved. Keep this Sol session for the live Astra board."
        body = json.loads((path / number / "cards.json").read_text(encoding="utf-8"))
        return f"Facilitator only · {number} {missing[0]}\n\n" + body[missing[0]]
    raise ValueError("Unknown seat")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("collect", help="print passages from pinned neighbouring checkouts")
    prep = actions.add_parser("prepare")
    prep.add_argument("path", type=Path)
    prep.add_argument("--seed", type=int, default=20261221)
    prep.add_argument("--single", choices=("A", "B"))
    for name in ("show", "save"):
        command = actions.add_parser(name)
        command.add_argument("path", type=Path)
        command.add_argument("seat")
        if name == "save":
            command.add_argument("stage")
    args = parser.parse_args()
    try:
        if args.action == "collect":
            print(json.dumps(collect(), ensure_ascii=False, indent=2))
        elif args.action == "prepare":
            prepare(args.path, args.seed, args.single)
            print("Prepared written cards only. The facilitator relays each card.")
        elif args.action == "show":
            print(relay(args.path, args.seat))
        else:
            print(relay(args.path, args.seat, args.stage, sys.stdin.read()))
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
