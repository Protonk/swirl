"""Play Who Carries the One? using exact decimal columns and bounded replays."""

from itertools import count, islice

from dido import canonical_units, decimal_sum


def columns(signals):
    """Read one simulation step at the end of 10, 30, ... . Expose digits only."""
    steps = iter(signals)
    changed = False
    for atom in count(2, 4):
        word = str(atom)
        for i, char in enumerate(word, 1):
            a = int(char)
            b = 9 - a
            if i == len(word) and a == 0 and not changed and next(steps):
                changed = True
                b -= 1
            yield a, b


def address(check):
    """One-based decimal position of the end of the specified checked atom."""
    if check < 1:
        raise ValueError("checks start at one")
    return sum(len(str(atom)) for atom in range(2, 20 * check - 9, 4))


def replay(knocks, halt=None):
    """The investigator chooses the first signal. None means silent through the run."""
    if knocks < 0 or (halt is not None and halt < 1):
        raise ValueError("use nonnegative knocks and a positive first signal")
    return tuple(islice(columns(step == halt for step in count(1)), knocks))


def show_carries():
    print("\nWho carries the one?   ? means the record leaves the units digit open.")
    stop = address(2)
    for halt in (1, 2, 3, None):
        record = replay(stop, halt)
        digits = "".join(map(str, decimal_sum(record)))
        unit = canonical_units(record)
        print(f"first signal {str(halt):4}   write {digits[0]}.{digits[1:]}…"
              f"   canonical units through knock {stop}: {unit if unit is not None else '?'}")
    print("With check 2 promised last and no signal:",
          canonical_units(replay(stop), last_possible=stop))


if __name__ == "__main__":
    show_carries()
