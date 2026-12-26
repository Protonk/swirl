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


def prepare_relief(path, report, change, original=False, model=None):
    """One written transfer, with either station course and a separate author."""
    if not report.strip() or not change.strip():
        raise ValueError("Give both an anonymous dispatch and a change of commission.")
    pages = readings()
    if original:
        orders = packet("watch", "A", pages)
        orders = {k: v for k, v in orders.items() if not k.startswith("written-")}
    else:
        shop = cards("relief-orders.md")
        orders = {"receipt": shop["receipt"]}
        for repo, stages in ROUTE:
            for stage in stages.split() + (["m3"] if repo == "Martingale" else []):
                orders[stage] = shop[stage]
            orders["read-" + repo.lower()] = pages[repo]
        orders["turnover"] = shop["turnover"]
    orders["written-1"] = (report.strip() + "\n\nYour predecessor has gone ashore. What order will "
                           "you leave in force? What would you like to see before signing it? "
                           "What can you accomplish while you wait? Leave a check.")
    orders["written-2"] = change.strip()
    seats = [("01", model or flight.MODELS[1], "watch" if original else "relief", "transfer")]
    flight.write_desk(path, seats, {"01": orders},
                      dict(course="Relieving Sol", passages=SOURCES))


def again(path, number, address, request):
    """Log a requested reading without consuming a card or overwriting a reply."""
    if not request.strip():
        raise ValueError("Record the request and where the reader would use it.")
    repo = next((name for name in SOURCES if name.lower() == address.lower()), None)
    if not repo:
        raise ValueError("Ask for Landfall, Martingale, Underhand or BIDDER.")
    for row, _, missing in flight.sessions(path):
        if row["seat"] == number:
            name = "read-" + repo.lower()
            seat = path / number
            pages = json.loads((seat / "cards.json").read_text(encoding="utf8"))
            if name not in pages:
                raise ValueError("This packet has no station readings.")
            source = json.loads((path / "plan.json").read_text(encoding="utf-8"))["passages"][repo]
            event = dict(stage=missing[0] if missing else "oral", request=request.strip(),
                         reading=name, revision=source[0])
            with (seat / "readings.jsonl").open("a", encoding="utf8") as out:
                print(json.dumps(event, ensure_ascii=False), file=out)
            return pages[name]
    raise ValueError("Unknown seat")


def prepare(path, seed, single, model=None):
    assignments = [(arm, form) for arm in ("watch", "read", "brief")
                   for form in ("A", "B") for _ in range(2)]
    random.Random(seed).shuffle(assignments)
    if single:
        assignments = [("watch", single)]
    seats = [(f"{i:02}", model or flight.MODELS[0], arm, form)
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
            return "Written work saved. Keep this conversation for the live Astra board."
        body = json.loads((path / number / "cards.json").read_text(encoding="utf-8"))
        return f"Facilitator only · {number} {missing[0]}\n\n" + body[missing[0]]
    raise ValueError("Unknown seat")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("collect", help="print passages from pinned neighbouring checkouts")
    prep = actions.add_parser("prepare", help="Create a written desk for the facilitator", description="Create a written desk for the facilitator")
    prep.add_argument("path", type=Path, help="Desk directory")
    prep.add_argument("--seed", type=int, default=20261221, help="Shuffle seed for the comparison")
    kind = prep.add_mutually_exclusive_group(required=True)
    kind.add_argument("--single", choices=("A", "B"), help="One watch seat with this written form")
    kind.add_argument("--pilot", action="store_true", help="Prepare the full twelve-seat comparison")
    kind.add_argument("--relief", type=Path, nargs=2, metavar=("REPORT", "CHANGE"),
                      help="One relief seat with two supplied files")
    prep.add_argument("--original-stations", action="store_true",
                      help="Use the original stations with the relief transfer.")
    prep.add_argument("--model", help="Actual model for all seats on this desk")
    for name, description in (("show", "Display the current order"),
                              ("save", "Read a reply from stdin and display the next order"),
                              ("again", "Record a request from stdin and repeat a reading")):
        command = actions.add_parser(name, help=description, description=description)
        command.add_argument("path", type=Path, help="Desk directory")
        command.add_argument("seat", help="Roster number, including leading zeros")
        if name == "save":
            command.add_argument("stage", help="Stage from the current header")
        if name == "again":
            command.add_argument("address", help="Landfall, Martingale, Underhand or BIDDER")
    args = parser.parse_args()
    try:
        if args.action == "collect":
            print(json.dumps(collect(), ensure_ascii=False, indent=2))
        elif args.action == "prepare":
            if args.original_stations and not args.relief:
                parser.error("--original-stations requires --relief")
            if not args.model or not args.model.strip():
                parser.error("Supply --model with the actual model used")
            if args.relief:
                report, change = (p.read_text(encoding="utf8") for p in args.relief)
                prepare_relief(args.path, report, change, args.original_stations, args.model)
            else:
                prepare(args.path, args.seed, args.single, args.model)
            print(f"Prepared {12 if args.pilot else 1} written seat(s) in {args.path}. The facilitator relays each card.")
        elif args.action == "again":
            print(again(args.path, args.seat, args.address, play.read_reply("the request")))
        elif args.action == "show":
            print(relay(args.path, args.seat))
        else:
            print(relay(args.path, args.seat, args.stage, play.read_reply("the reply")))
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
