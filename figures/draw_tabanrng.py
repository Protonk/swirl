"""Refresh TABANRNG's self-contained plot data. No plotting packages or network."""

from collections import deque
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import groupby, islice
import json
from pathlib import Path
from random import Random
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from swirl.tabanrng import appointments, dial_dates, opening, read_witness, trial, witness

PAGE = ROOT / "figures/tabanrng.html"
MARK = '<script type="application/json" id="evidence">'
SIZE = 65536
SEED = 25


def statistics(word):
    if bytes(islice(read_witness(witness(word)), SIZE)) != word:
        raise AssertionError("could not replay all decisions from a single rate")
    sample = witness(word, through=SIZE**2)
    # Exact integer bins of phase for every tick, also in the browser.
    assert sample.denominator*SIZE < 2**53
    (last, _), = deque(appointments(word), maxlen=1)
    longest = (0, 0)
    i = 1
    for bit, run in groupby(word):
        length = sum(1 for _ in run)
        longest = max(longest, (length, i))
        i += length
    packed = bytes(int(''.join(map(str, word[i:i+8])), 2) for i in range(0, SIZE, 8))
    return dict(hex=packed.hex(), rate=[sample.numerator, sample.denominator],
                delivered=len(opening(word, SIZE)), run=longest, digits=len(Decimal(last).as_tuple().digits))


def evidence():
    tapes = trial(SIZE, SEED)
    a, b = tapes["eve"], tapes["shared"]
    # Independent of the integer power series in TABANRNG. Enclose the
    # correctly rounded Decimal logs and their quotient, then read both ends.
    with localcontext() as ctx:
        ctx.prec = 4700
        centre = Fraction(Decimal("1.5").ln() / Decimal(2).ln())
    unit = Fraction(1, 10**4698)
    for bound in (centre - unit, centre + unit):
        assert bytes(islice(read_witness(bound), SIZE)) == a
    stop = next(t for (t, bit), other in zip(appointments(a), b) if bit != other)
    dials = [dial_dates(a, b, k, stop) for k in range(1, 257)]
    assert dials[0] == (stop, stop)
    for k in range(2, 129):
        assert dials[2*k-1][0] == min(dials[k-1])
    permutation = list(range(SIZE//16))
    Random(SEED).shuffle(permutation)
    return dict(size=SIZE, seed=SEED, stop=stop, dials=dials, permutation=permutation,
                tapes={k: statistics(w) for k, w in tapes.items()})


if __name__ == "__main__":
    page = PAGE.read_text(encoding="utf-8")
    before, tail = page.split(MARK)
    _, after = tail.split("</script>", 1)
    payload = json.dumps(evidence(), separators=(",", ":"))
    PAGE.write_text(before + MARK + payload + "</script>" + after, encoding="utf-8")
