"""Prepare, monitor and archive a Swirl reading session. Uses only local files."""

import argparse
import csv
import hashlib
import json
from pathlib import Path
import random
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
# Each bit reverses one order, respectively deal/topic, A/B, wait/pairs.
ALL = [format(i, "03b") for i in range(8)]
EVEN = ["000", "011", "101", "110"]
ODD = [bits for bits in ALL if bits not in EVEN]
SOL = {"star": ALL, "identity": EVEN, "tape": ODD, "machines": EVEN}
LUNA = {"star": ALL + ["000", "111", "001", "110"],
        "identity": [x for x in ALL if x not in ("000", "111")],
        "tape": [x for x in ALL if x not in ("001", "110")],
        "machines": [x for x in ALL if x not in ("010", "101")]}
MODELS = ("gpt-6.2-sol", "gpt-6-luna")


def roster(sol, luna, seed):
    rng = random.Random(seed)
    seats = []
    for model, template, count in zip(MODELS, (SOL, LUNA), (sol, luna)):
        block = [(model, topic, bits) for topic, codes in template.items() for bits in codes]
        while count > 0:
            rng.shuffle(block)
            seats.extend(block[:count])
            count -= len(block)
    rng.shuffle(seats)
    return [(str(i).zfill(2), *row) for i, row in enumerate(seats, 1)]


def stimuli():
    data = json.loads((HERE / "cards.json").read_text(encoding="utf-8"))
    opening = json.loads((HERE / "opening.json").read_text(encoding="utf-8"))
    data["deal"] += "\n\n" + opening["deal"]
    for route, topic in data["topics"].items():
        topic["question"] = opening["questions"][route]
        topic["text"] = "\n\n".join(
            (ROOT / "papers" / slug / (slug + ".md")).read_text(encoding="utf-8").strip()
            for slug in ["dido-deals"] + topic["papers"])
    return data


def packet(data, route, bits):
    topic = data["topics"][route]
    order = ("AB", "BA")[int(bits[1])]
    cards = {name: data[name] for name in ["topic", "deal", "read", "wait", "pairs", "exit"]}
    cards["topic"] += "\n\n" + topic["question"]
    cards["read"] += "\n\n" + topic["text"]
    cards["transfer"] = data["transfer"].format(
        order="\n\n".join(data[letter] for letter in order), test=topic["test"])
    names = ["topic", "deal"] if bits[0] == "1" else ["deal", "topic"]
    names += ["read", "transfer"]
    names += ["pairs", "wait"] if bits[2] == "1" else ["wait", "pairs"]
    if route == "star":
        names.append("exit")
    return {name: f"Aim for at most {data['words'][name]} words.\n\n{cards[name]}" for name in names}


def reminders(requests, seats, seed):
    """Keep the same seats when a reader gets a passage again in a later game."""
    library = json.loads((HERE / "repeats.json").read_text(encoding="utf-8"))
    plan = {}
    for request in requests:
        name, _, form = request.partition("=")
        if name not in library or name in plan or form not in ("source", "local", "split"):
            raise ValueError("Choose a distinct named passage with =source, =local or =split.")
        passage = library[name]
        if not passage["local"].strip() or not passage["source"].strip():
            raise ValueError(f"Empty passage {name}")
        assignments = {}
        for model in MODELS:
            group = [seat for seat, family, topic, _ in seats
                     if family == model and topic == passage["topic"]]
            random.Random(f"{seed}/{name}/{model}").shuffle(group)
            for i, seat in enumerate(group):
                assignments[seat] = ("omit", "source", "local")[i % 3] if form == "split" else form
        if not assignments:
            raise ValueError(f"No matching readers for {name}")
        plan[name] = dict(passage, seats=assignments)
    return plan


def repeat(cards, passage, form):
    """Insert one checked reminder just before the specified line."""
    stages = list(cards)
    earlier, later = passage["from"], passage["to"]
    anchor = passage["before"]
    if stages.index(earlier) >= stages.index(later):
        raise ValueError("A reminder must follow its first appearance.")
    if cards[earlier].count(passage["source"]) != 1 or cards[later].count(anchor) != 1:
        raise ValueError("Check the exact source and destination of the reminder.")
    if form != "omit":
        cards[later] = cards[later].replace(anchor, passage[form] + "\n\n" + anchor, 1)


def prepare(path, sol, luna, seed, repeats=()):
    if min(sol, luna) < 0 or not sol + luna:
        raise ValueError("Request at least one reader and nonnegative counts.")
    data = stimuli()
    seats = roster(sol, luna, seed)
    notes = reminders(repeats, seats, seed)
    packets = {}
    for number, _, route, bits in seats:
        cards = packet(data, route, bits)
        for passage in notes.values():
            if number in passage["seats"]:
                repeat(cards, passage, passage["seats"][number])
        packets[number] = cards
    plan = dict(sol=sol, luna=luna, seed=seed)
    if notes:
        plan["reminders"] = notes
    write_desk(path, seats, packets, plan)


def source_revision():
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                       encoding="utf-8").strip()
    except subprocess.CalledProcessError as exc:
        raise ValueError("Cannot record HEAD. Prepare from a Git checkout with a commit.") from exc


def write_desk(path, seats, packets, plan):
    """Use the same one-card desk and archive format for a custom reading."""
    revision = source_revision()
    path.mkdir(parents=True, exist_ok=False)
    shutil.copyfile(HERE / "play.py", path / "play.py")
    with (path / "roster.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["seat", "model", "topic", "order", "sha256"])
        for number, model, route, bits in seats:
            (path / number).mkdir()
            body = json.dumps(packets[number], ensure_ascii=False, indent=2).encode()
            (path / number / "cards.json").write_bytes(body)
            writer.writerow([number, model, route, bits, hashlib.sha256(body).hexdigest()])
    (path / "plan.json").write_text(json.dumps(dict(plan, source=revision), indent=2) + "\n", encoding="utf-8")


def sessions(path):
    with (path / "roster.csv").open(encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            seat = path / row["seat"]
            packet_bytes = (seat / "cards.json").read_bytes()
            if hashlib.sha256(packet_bytes).hexdigest() != row["sha256"]:
                raise ValueError(f"{seat.name} has changed cards")
            replies = {}
            missing = []
            for stage in json.loads(packet_bytes):
                answer = seat / (stage + ".md")
                if not answer.exists():
                    missing.append(stage)
                elif missing or not answer.read_text(encoding="utf-8").strip():
                    raise ValueError(f"Unexpected or empty reply at {seat.name} {stage}")
                else:
                    replies[stage] = answer.read_text(encoding="utf-8").strip()
            yield row, replies, missing


def status(path):
    done = 0
    for row, replies, missing in sessions(path):
        next_stage = missing[0] if missing else "done"
        print(row["seat"], row["model"], row["topic"], len(replies), next_stage)
        done += not missing
    print(f"{done} complete")


def archive(path, out):
    rows = list(sessions(path))
    unfinished = [row["seat"] for row, _, missing in rows if missing]
    if unfinished:
        raise ValueError("Missing answers at " + ", ".join(unfinished))
    out.mkdir(parents=True, exist_ok=False)
    for filename in ("roster.csv", "plan.json"):
        shutil.copyfile(path / filename, out / filename)
    replies = out / "replies"
    replies.mkdir()
    for row, answers, _ in rows:
        number = row["seat"]
        log = path / number / "readings.jsonl"
        if log.exists():
            shutil.copyfile(log, replies / f"{number}-readings.jsonl")
        body = [f"# Reader {number}", f"{row['model']} · {row['topic']} · [Report](../README.md)"]
        for stage, answer in answers.items():
            body += [f"## {stage.title()}", answer]
        (replies / (number + ".md")).write_text("\n\n".join(body) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="action", required=True)
    prep = subs.add_parser("prepare", help="Create a new reading desk", description="Create a new reading desk")
    prep.add_argument("path", type=Path, help="Desk directory")
    prep.add_argument("--sol", type=int, default=20)
    prep.add_argument("--luna", type=int, default=30)
    prep.add_argument("--seed", type=int, default=20261214)
    prep.add_argument("--repeat", action="append", default=[], metavar="NAME=FORM",
                      help="Use a reminder from repeats.json with source, local or split.")
    subs.add_parser("status", help="List the next card for each seat", description="List the next card for each seat").add_argument("path", type=Path, help="Desk directory")
    collect = subs.add_parser("archive", help="Copy completed replies and reading logs", description="Copy completed replies and reading logs")
    collect.add_argument("path", type=Path, help="Desk directory")
    collect.add_argument("out", type=Path, help="New archive directory")
    args = parser.parse_args()
    try:
        if args.action == "prepare":
            prepare(args.path, args.sol, args.luna, args.seed, args.repeat)
        elif args.action == "status":
            status(args.path)
        else:
            archive(args.path, args.out)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
