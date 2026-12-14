"""One reading desk. The facilitator copies this script beside the prepared cards."""

import argparse
import json
from pathlib import Path
import shlex
import sys

HERE = Path(__file__).resolve().parent


def deal(desk, number, stage=None, answer=None):
    if not number.isdigit():
        raise ValueError("Use the seat number from the invitation.")
    seat = desk / number
    cards = json.loads((seat / "cards.json").read_text())
    for name in cards:
        target = seat / (name + ".md")
        if not target.exists():
            break
    else:
        return "DONE. End this session."
    if stage is not None:
        if stage != name:
            raise ValueError("Out of turn. Omit the card name to see the current card.")
        if not answer or not answer.strip():
            raise ValueError("Give a public answer. Uncertainty is welcome.")
        with target.open("x", encoding="utf-8") as stream:
            stream.write(answer.strip() + "\n")
        return deal(desk, number)
    instruction = (f"Card {name}. Save your own public response using this shell command, "
                   "replacing the middle line. It will give you the next card.\n"
                   f"python3 {shlex.quote(str(desk / 'play.py'))} {number} {name} <<'END'\n"
                   "your answer\nEND\n")
    return instruction + "\n" + cards[name] + "\n\n" + instruction


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number")
    parser.add_argument("stage", nargs="?")
    args = parser.parse_args()
    try:
        print(deal(HERE, args.number, args.stage, sys.stdin.read() if args.stage else None))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
