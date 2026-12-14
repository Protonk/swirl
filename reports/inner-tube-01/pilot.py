"""Deal the two independent readings, exchange letters, then return challenges."""

import argparse
import hashlib
import json
from pathlib import Path
import shlex
import shutil
import sys

HERE = Path(__file__).resolve().parent
DESK = HERE.parent / "flight"
sys.path.insert(0, str(DESK))
import flight

SEATS = {"01": "02", "02": "01"}
ROUNDS = {
    "first": "field desk two three midnight gate letter",
    "swap": "challenge",
    "last": "defence clock",
}


def run(work, action):
    chunks = (HERE / "cards.md").read_text().split("\n## ")[1:]
    cards = dict(chunk.strip().split("\n\n", 1) for chunk in chunks)
    data = flight.stimuli()
    warmup = flight.packet(data, "identity", "000")
    warmup["papers"] = data["topics"]["identity"]["text"]
    if "Who can install it?" not in warmup["papers"]:
        raise ValueError("Check the clock reminder against the reading.")
    answers = {seat: {} for seat in SEATS}
    hashes = {}
    for stage, names in ROUNDS.items():
        desk = work / stage
        if action == stage:
            desk.mkdir()
            shutil.copyfile(DESK / "play.py", desk / "play.py")
        hashes[stage] = {}
        for seat, other in SEATS.items():
            order = names.split()
            if stage == "first" and seat == "02":
                order = ["deal", "topic", "read"] + order
            inserts = warmup if stage == "first" else answers[other]
            prompts = {name: cards[name].format_map(inserts) for name in order}
            path = desk / seat
            packet = json.dumps(prompts, ensure_ascii=False, indent=2).encode()
            if action == stage:
                path.mkdir()
                (path / "cards.json").write_bytes(packet)
                print("python3", shlex.quote(str(desk / "play.py")), seat)
                continue
            if (path / "cards.json").read_bytes() != packet:
                raise ValueError(f"Check the packet for {stage} {seat}.")
            hashes[stage][seat] = hashlib.sha256(packet).hexdigest()
            for name in order:
                reply = (path / (name + ".md")).read_text().strip()
                if not reply:
                    raise ValueError(f"Empty answer at {seat} {name}.")
                answers[seat][name] = reply
        if action == stage:
            return

    out = work / "replies"
    out.mkdir()
    (out / "packets.json").write_text(json.dumps(hashes, indent=2) + "\n")
    for seat, replies in answers.items():
        body = [f"# Reader {seat}", "[Report](../README.md) · [Common cards](../cards.md#field)"]
        for name, reply in replies.items():
            body += [f"## {name.title()}", reply]
        (out / (seat + ".md")).write_text("\n\n".join(body) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=[*ROUNDS, "archive"])
    parser.add_argument("work", type=Path)
    args = parser.parse_args()
    try:
        run(args.work.resolve(), args.action)
    except (ValueError, OSError) as error:
        parser.error(str(error))
