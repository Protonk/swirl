"""Two listeners for the decimal atoms of M_2, paired from the radix point."""

from collections import Counter
from fractions import Fraction
from itertools import tee


def taps():
    """One next() per tap. No digit input."""
    atom, width, threshold, remaining = 2, 1, 10, 1
    while True:
        for half in (0, 1):
            remaining -= 1
            if half == 0:
                ring = remaining == 0
            if not remaining:
                atom += 4
                if atom >= threshold:
                    width += 1
                    threshold *= 10
                remaining = width
        yield ring


def lamp(signals):
    """Read one Boolean per pair, true exactly on [99]. No address input."""
    for i in range(24):  # through 98
        next(signals)
        yield i == 0
    width, used, hits = 3, 0, 0
    while True:
        whole, spare = divmod(width - used, 2)
        all_lit = True
        for _ in range(whole):
            all_lit &= next(signals)
            yield False
        if spare:
            next(signals)  # last digit here, first digit of the next atom
            yield True
            if all_lit:
                hits += 1
                if hits == (2 if width % 2 else 27):
                    width += 1
                    hits = 0
        used = spare


def tape(width):
    """Print through a complete width and finish the final pair, keeping seams."""
    carry = ""
    for atom in range(2, 10**width, 4):
        digits = str(atom)
        start = 0
        if carry:
            yield carry + digits[0], len(digits)
            start = 1
        for i in range(start, len(digits) - 1, 2):
            yield digits[i:i+2], 0
        carry = digits[-1] if (len(digits) - start) % 2 else ""
    if carry:
        yield carry + "1", width + 1


def check():
    truth, feed = tee(tape(7))
    blind = taps()
    seeing = lamp(pair == "99" for pair, _ in feed)
    counts = {d: Counter() for d in range(1, 9)}
    sample, twos = [], []
    for index, (pair, incoming) in enumerate(truth, 1):
        actual = bool(incoming)
        assert next(blind) == actual, (index, pair)
        assert next(seeing) == actual, (index, pair)
        if incoming:
            assert pair != "99"
            counts[incoming][pair] += 1
        if 362 <= index <= 367:
            sample.append(pair)
        if 152777 <= index <= 152783:
            twos.append((pair, actual))
    assert next(feed, None) is None
    assert sample == ["81", "00", "21", "00", "61", "01"]
    assert twos == list(zip(["82"] + ["22"]*5 + ["62"],
                            [True, False, False, True, False, False, True]))
    assert counts[1] == {"26": 1} and not counts[2]
    assert sum(counts[3].values()) == 112
    assert counts[8] == {"81": 1}
    print(index, "pairs through the first seam into eight digits. Both listeners agree.")
    kinds = {a + b for a in "02468" for b in "123456789"}
    total = leading = 0
    for d in range(1, 8):
        group = counts[d]
        ones = sum(v for k, v in group.items() if k[1] == "1")
        if d >= 4:
            each = 5 * 10**(d - 3) // (1 + d % 2)
            assert group == {k: each for k in kinds}
            after_ones = Fraction(leading + ones, total + ones)
            if d % 2 == 0:
                assert after_ones > Fraction(1, 2)
        total += sum(group.values())
        leading += ones
        if d >= 4:
            print(d, "digits,", each, "per kind. Leading 1 at both stops",
                  after_ones, Fraction(leading, total))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    check()
