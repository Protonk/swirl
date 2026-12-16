"""Run all submitted finite clocks against the original rules. No source evaluation."""

import json
from itertools import combinations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1])]
from deal import verify
from swirl.monty import audit_table, deterministic_clock, joint, original, pair_checks


def marks(values):
    return "".join("Y" if v else "-" for v in values)


def run(path):
    first = verify(path)
    second = verify(path / "again")
    if set(second) != {s for s, words in first.items() if "bench" in words}:
        raise ValueError("Different builders")
    clocks = {}
    print("seat order   labels  offer  law   misses in 108 each   pairs 12 13 23")
    for s in second:
        for card, answer in {**first[s], **second[s]}.items():
            if card not in ("law", "exact", "missing"):
                continue
            try:
                table = json.loads(answer.splitlines()[0])
                size, results = audit_table(table)
                public, law, misses = zip(*results)
                pairs = marks(pair_checks(table)) if card == "missing" else ""
                if card == "missing":
                    clocks[s] = joint(deterministic_clock(table))
                print(f"{s}   {card:7} {size:5}   {marks(public)}   {marks(law)}   "
                      f"{str(misses):20} {pairs}".rstrip())
            except ValueError as error:
                print(s, card, "invalid", error)
    target = joint(original)
    # One fresh shared penny selects both ends of the same submitted machine.
    print("Both wait, given P=C and D=B, counts out of six")
    print({s: counts["C", "B", 2, 2, 1] for s, counts in clocks.items()})
    choices = list(combinations(clocks, 2))
    hidden = [(a, b) for a, b in choices if clocks[a] + clocks[b] == target + target]
    visible = [(a, b) for a, b in choices if clocks[a] == clocks[b] == target]
    print("Pairs matching all three clocks together out of", len(choices))
    print("Penny hidden", hidden)
    print("Penny shown", visible)


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE)
