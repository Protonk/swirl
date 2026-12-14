"""Prepare one cold reading and one after Swirl. Use flight.py to archive."""

import argparse
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parents[1]))
from reports.flight import flight


def prepare(path):
    sections = (HERE / "cards.md").read_text().split("\n## ")[1:]
    cards = dict(section.strip().split("\n\n", 1) for section in sections)
    data = flight.stimuli()
    inserts = flight.packet(data, "identity", "000")
    inserts["papers"] = data["topics"]["identity"]["text"]
    warm = {key: cards.pop(key).format_map(inserts) for key in ("deal", "topic", "read")}
    if next(iter(cards)) != "question":
        raise ValueError("Save the first question before the ruling.")
    model = "gpt-6.3-astra"
    seats = [("01", model, "proton", "cold"), ("02", model, "proton", "Swirl")]
    flight.write_desk(path, seats, {"01": cards, "02": {**warm, **cards}},
                      {"cards": "reports/proton-01/cards.md"})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    prepare(parser.parse_args().path)
