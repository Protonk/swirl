"""The investigator's opponent, using only the generated slip moves.

The listener receives a final spoken word. The investigator may retain
the actual ordered inputs, joins, other words, and silence for scoring.
"""
from itertools import combinations, product
from pathlib import Path
import sys
from typing import NamedTuple, Optional, Tuple

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from swirl.slips import join, move

Slip = Tuple[int, int]
STOCK = ((5, 2), (4, 3), (4, 3))


class History(NamedTuple):
    first: Slip
    first_word: Optional[int]
    after_first: Slip
    partner: Slip
    final: Slip
    reply: Optional[int]
    successor: Optional[Slip]


def play(a, b, partner, *, stepped=True):
    first = join(a, b)
    after_first = move(first) if stepped else first
    if after_first is None:
        raise ValueError("the first join is at rest")
    final = join(after_first, partner)
    successor = move(final)
    return History(first, sum(first) if stepped else None, after_first,
                   partner, final, sum(final) if successor is not None else None,
                   successor)


def stock_histories():
    for i, j in combinations(range(3), 2):
        k = next(k for k in range(3) if k not in (i, j))
        for stepped in (False, True):
            yield play(STOCK[i], STOCK[j], STOCK[k], stepped=stepped)


def counterfeit_histories():
    """First slips sum seven; final partner entries independently 1..7."""
    slips = [(x, 7-x) for x in range(1, 7)]
    for a, b in product(slips, repeat=2):
        if join(a, b)[0] == join(a, b)[1]:
            continue
        for partner in product(range(1, 8), repeat=2):
            yield play(a, b, partner)


def moved_rivals():
    """Fresh mirrored and unmirrored first joins, always moved once."""
    for kept, first in ((8, ((4, 3), (4, 3))), (9, ((5, 2), (4, 3)))):
        for side in ("left", "right"):
            a, b = first if side == "left" else tuple(s[::-1] for s in first)
            yield (kept, side), move(join(a, b))


def receive(after_first, helper, turns=2):
    """Really join the fresh partner, then attempt the paid replacements.

    A stopped slip produces no word. The caller must not infer an elapsed
    silent tick from this investigator's retained report.
    """
    slip = join(after_first, helper)
    words = []
    for _ in range(turns):
        after = move(slip)
        if after is None:
            break
        words.append(sum(slip))
        slip = after
    return tuple(words), slip


def check():
    from swirl.dido import read_nine, read_nine_probe

    genuine = play((5, 2), (4, 3), (4, 3))
    false = play((4, 3), (4, 3), (5, 3))
    print("Whole stock and counterfeit:", genuine, false, sep="\n  ")
    assert (genuine.first_word, genuine.reply, genuine.final, genuine.successor) == (
        false.first_word, false.reply, false.final, false.successor)
    moved_a, moved_b = move(STOCK[0]), move(STOCK[1])
    partial = join(moved_b, STOCK[2])
    outside = join(partial, moved_a)
    assert outside == genuine.final and move(outside) == genuine.successor
    assert 9 not in (*moved_a, *moved_b, *partial, *outside, *move(outside))
    print("Same stock, separate early moves:", moved_a, moved_b, partial, outside,
          "last word", sum(outside))
    for h in stock_histories():
        assert read_nine(h.reply) == (max(h.first) if h.first_word else None)
    opponents = [h for h in counterfeit_histories()
                 if (h.first_word, h.reply, h.final) == (14, 30, genuine.final)]
    kept = {max(h.first) for h in opponents}
    assert kept == set(range(8, 13))
    print("Same two words and final slip, possible kept entries:", sorted(kept))
    for label, slip in moved_rivals():
        words, _ = receive(slip, (3, 1))
        assert len(words) == 2 and read_nine_probe(words[-1]) == label
        print(label, "fresh receiver words", words)


if __name__ == "__main__":
    check()
