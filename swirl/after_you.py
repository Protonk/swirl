"""After you. Only the two entries of a slip travel to the join."""

import argparse

from .dido import read_letter


def join(one, other):
    """Lay the slips the same way round and add the two columns."""
    return one[0] + other[0], one[1] + other[1]


def receipt(slip):
    """Two extra contacts per entry at the join. The resulting slip is at rest."""
    return join(slip, slip[::-1])


def move(slip):
    """The investigator sees the new slip, or sees that no move is legal."""
    left, right = slip
    if left < right:
        return left + right, right
    if right < left:
        return left, left + right
    return None


def write(strokes, slip=(3, 5)):
    """A + spends one quiet slip immediately before an ordinary addition."""
    for mark in strokes:
        if mark == "+":
            slip = join(slip, (1, 1))
        elif mark != ".":
            raise ValueError("write . or + for each addition")
        slip = move(slip)
        if slip is None:
            raise ValueError("these two equal entries cannot make a move")
    return slip


def spell(word):
    """Leave a plain addition between marks and at the end of a letter."""
    if any(bit not in "01" for bit in word):
        raise ValueError("use a binary word")
    return "".join(".." if bit == "0" else ".+." for bit in word) + "+."


def replies(slip):
    """Only replacements go on the public wire. Silence never prints a zero."""
    while True:
        slip = move(slip)
        if slip is None:
            return
        yield max(slip)


def play(first, second):
    """Give each reader a private slip at contact and the first public sum."""
    kept = receipt(first), receipt(second)
    together = join(first, second)
    print(f"Join {first} and {second} to get {together}.")
    number = next(replies(together), None)
    if number is None:
        print("Under the cover the entries agree. Neither player receives a number.")
        return
    print(f"The first replacement is {number}.")
    for total, _ in kept:
        letter = read_letter(total, number)
        print(f"  Keeping {total}, I read {letter!r}.")


def main():
    parser = argparse.ArgumentParser(
        description="Swirl is a game for two players.",
        epilog="For the three-clock experiment run python3 -m swirl.universe")
    parser.add_argument("words", nargs="*", help="two binary messages (default 0 and 1)")
    parser.add_argument("--more", nargs=2, type=int, metavar=("LEFT", "RIGHT"),
                        help="extra plain additions before meeting (default 0 and 1)")
    parser.add_argument("--read", nargs=2, type=int, metavar=("TOTAL", "REPLY"),
                        help="read the other word with only these two numbers")
    args = parser.parse_args()
    if args.read is not None:
        if args.words or args.more:
            parser.error("the reader gets only a total and a reply")
        try:
            print(read_letter(*args.read))
        except ValueError as bad:
            parser.error(str(bad))
        return
    words = args.words or ("0", "1")
    more = args.more or (0, 1)
    if len(words) != 2 or any(set(w) - set("01") for w in words) or min(more) < 0:
        parser.error("give two binary words and nonnegative numbers of extra additions")
    slips = []
    for word, extra, start in zip(words, more, ((3, 5), (5, 3))):
        strokes = spell(word)
        slip = write(strokes + "." * extra, start)
        print(f"{start} writes {word!r} with {strokes} then takes {extra} more.")
        slips.append(slip)
    play(*slips)


if __name__ == "__main__":
    main()
