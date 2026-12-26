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
    cards = json.loads((seat / "cards.json").read_text(encoding="utf-8"))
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
                   "replacing the middle line. If a line equals SWIRL_REPLY_END, change both delimiters first or redirect a file instead. It will give you the next card.\n"
                   f"python3 {shlex.quote(str(desk / 'play.py'))} {number} {name} <<'SWIRL_REPLY_END'\n"
                   "your answer\nSWIRL_REPLY_END\n")
    return instruction + "\n" + cards[name] + "\n\n" + instruction


def read_reply(label):
    if sys.stdin.isatty():
        print(f"Enter {label}, then send EOF (Ctrl-D on Unix or Ctrl-Z then Enter on Windows).",
              file=sys.stderr)
    return sys.stdin.read()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", help="Seat from the invitation")
    parser.add_argument("stage", nargs="?", help="Current card to answer on stdin. Omit to show it.")
    args = parser.parse_args()
    try:
        print(deal(HERE, args.number, args.stage, read_reply("your answer") if args.stage else None))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
