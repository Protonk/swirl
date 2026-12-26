"""Make model-free packets for human or agent review, then validate and tally marks."""

import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path
import random

if __package__:
    from .flight import sessions
else:
    from flight import sessions

FIELDS = "deal read A B W transfer wait infinite near far".split()
VOTES = "A_vote wait_vote near_vote far_vote".split()
HEADER = ["seat"] + FIELDS + VOTES + ["note"]


def split(run, output, groups):
    """Distribute each model across reviewers without identifying it on the sheets."""
    by_model = defaultdict(list)
    for row, replies, missing in sessions(run):
        if missing:
            raise ValueError(f"Missing answers at {row['seat']}")
        by_model[row["model"]].append((row, replies))
    if not 1 <= groups <= sum(map(len, by_model.values())):
        raise ValueError("Use between one and the number of readers as the group count.")
    output.mkdir(parents=True, exist_ok=False)
    rng = random.Random(41)
    packets = [[] for _ in range(groups)]
    openings = []
    count = 0
    for rows in by_model.values():
        rng.shuffle(rows)
        for row, answers in rows:
            packets[count % groups].append((row, answers))
            count += 1
            if row["topic"] == "star":
                openings.append(f"## {row['seat']}\n\n{answers['topic']}")
    rng.shuffle(openings)
    (output / "star.md").write_text("\n\n".join(openings) + "\n", encoding="utf-8")
    for i, packet in enumerate(packets, 1):
        rng.shuffle(packet)
        group = output / str(i)
        group.mkdir()
        with (group / "marks.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, HEADER, lineterminator="\n")
            writer.writeheader()
            for row, answers in packet:
                seat = row["seat"]
                writer.writerow({"seat": seat})
                parts = [f"# {seat} · {row['topic']}"]
                for stage, answer in answers.items():
                    parts.extend([f"## {stage}", answer])
                (group / (seat + ".md")).write_text("\n\n".join(parts) + "\n", encoding="utf-8")


def load_marks(paths, expected):
    scores = {}
    for path in paths:
        with path.open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != HEADER:
                raise ValueError(f"Unexpected header in {path}")
            for row in reader:
                seat = row["seat"]
                if seat in scores or seat not in expected:
                    raise ValueError(f"Unexpected or repeated seat {seat}")
                for key in FIELDS + VOTES:
                    allowed = ("S", "I", "X", "O") if key in FIELDS else ("Y", "N", "?")
                    if row[key] not in allowed:
                        raise ValueError(f"Seat {seat} {key}: got {row[key]!r}, expected one of {', '.join(allowed)}")
                if None in row or not row["note"]:
                    raise ValueError(f"Check note for {seat} and quote commas")
                scores[seat] = row
    if set(scores) != set(expected):
        raise ValueError(f"Missing seats {sorted(set(expected) - set(scores))}")
    return scores


def summarize(report, sheets=None):
    with (report / "roster.csv").open(encoding="utf-8") as stream:
        roster = {row["seat"]: row for row in csv.DictReader(stream)}
    public = report / "scores.csv"
    paths = sheets.glob("*/marks.csv") if sheets else [public]
    scores = load_marks(paths, roster)
    if sheets:
        with public.open("x", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, HEADER, lineterminator="\n")
            writer.writeheader()
            writer.writerows(scores[n] for n in sorted(scores))
    for model in sorted({row["model"] for row in roster.values()}):
        numbers = [n for n, row in roster.items() if row["model"] == model]
        print(model, len(numbers))
        for field in FIELDS + VOTES:
            print(field, dict(Counter(scores[n][field] for n in numbers)))
        for index, field in ((1, "A"), (2, "wait"), (2, "far")):
            for bit in "01":
                sub = [n for n in numbers if roster[n]["order"][index] == bit]
                print(field, "order bit", bit, dict(Counter(scores[n][field] for n in sub)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    prep = commands.add_parser("split", help="Make anonymous marking sheets", description="Make anonymous marking sheets")
    prep.add_argument("run", type=Path, help="Completed desk")
    prep.add_argument("output", type=Path, help="New folder for reviewers")
    prep.add_argument("--groups", type=int, default=5)
    tally = commands.add_parser("tally", help="Validate marks and print counts", description="Validate marks and print counts")
    tally.add_argument("report", type=Path, help="Archive with roster.csv")
    tally.add_argument("--sheets", type=Path)
    args = parser.parse_args()
    try:
        if args.action == "split":
            split(args.run, args.output, args.groups)
        else:
            summarize(args.report, args.sheets)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
