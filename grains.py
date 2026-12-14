"""Investigator's bench for the three-minute round in onboarding/matter.md."""

from itertools import product


def chain(size, closed=False):
    """Each grain reads its predecessor twice. None takes Dido's push."""
    if size < 1:
        raise ValueError("give the row at least one grain")
    first = (size - 1, size - 1) if closed else None
    return (first,) + tuple((i, i) for i in range(size - 1))


def first_loss(contacts, starts, knocks, pushes=()):
    """Return (knock, failed sites), or None. Sites start at zero.

    Positions are integer multiples of 1/2**knocks. Read every contact
    before moving any grain, including on the first unsuccessful knock.
    """
    if knocks < 1 or len(contacts) != len(starts):
        raise ValueError("give each grain a position and play at least one knock")
    scale = 1 << knocks
    if any(not isinstance(x, int) or not 0 <= x < scale for x in starts):
        raise ValueError("start on a mark inside the strip")
    if None in contacts and (len(pushes) != knocks or any(b not in (0, 1) for b in pushes)):
        raise ValueError("supply one push bit per knock")
    for pair in contacts:
        if pair is not None and any(not 0 <= i < len(starts) for i in pair):
            raise ValueError("contact outside the apparatus")

    positions = starts
    for tick in range(knocks):
        high = [int(2*x >= scale) for x in positions]
        next_positions = []
        for x, pair in zip(positions, contacts):
            if pair is None:
                push = pushes[tick]
            else:
                left, right = pair
                push = 1 - high[left] * high[right]
            next_positions.append(2*x - scale*push)
        lost = tuple(i for i, x in enumerate(next_positions) if not 0 <= x < scale)
        if lost:
            return tick + 1, lost
        positions = next_positions
    return None


def row_starts(size, pushes):
    """The proposed preparation, in units of the last binary place."""
    word = 0
    for bit in pushes:
        word = 2*word + bit
    opposite = (1 << len(pushes)) - 1 - word
    return tuple(opposite if i % 2 else word for i in range(size))


def penny_contacts(rewired=False):
    """Three free pairs (p, x, y), three gates and ten grains in a row."""
    pairs = ((1, 1), (0, 0), (3, 3), (2, 2), (5, 5), (4, 4))
    # z reads x and either y or the back of x. The last gate gives p AND z.
    body = pairs + ((2, 3 if rewired else 4), (0, 6), (7, 7))
    tail = tuple((i, i) for i in range(len(body) - 1, 2*len(body)))
    return body + tail


def settings(contacts):
    """Exhaust one knock of a closed apparatus. Only for small exhibits."""
    for bits in product((0, 1), repeat=len(contacts)):
        for bit, (left, right) in zip(bits, contacts):
            if bit != 1 - bits[left]*bits[right]:
                break
        else:
            yield bits


def moved(before, after):
    """Count grains set to a different initial position."""
    if len(before) != len(after):
        raise ValueError("compare two preparations of the same grains")
    return sum(a != b for a, b in zip(before, after))


def sample_contacts():
    """One wiring for all 16 two-input truth tables. Return contacts and site w."""
    # Fronts at even addresses supply p, x, y, d00, d01, d10, d11.
    wires = [(i ^ 1, i ^ 1) for i in range(14)]

    def gate(a, b):
        wires.append((a, b))
        return len(wires) - 1

    def select(front, low, high):
        return gate(gate(front + 1, low), gate(front, high))

    answer = select(2, select(4, 6, 8), select(4, 10, 12))
    z = gate(answer, answer)
    v = gate(0, z)
    w = gate(v, v)
    m = len(wires)
    for source in (w, 6, 8, 10, 12):
        previous = source
        for _ in range(m + 1 if source == w else 2*m + 2):
            previous = gate(previous, previous)
    return tuple(wires), w


def sample_settings(wires):
    """Exhaust all seven front bits. Each subsequent grain is then forced."""
    for fronts in product((0, 1), repeat=7):
        bits = [b for front in fronts for b in (front, 1-front)]
        for left, right in wires[14:]:
            bits.append(1 - bits[left]*bits[right])
        yield tuple(bits)


def show_grains(pushes=(0, 1, 0), table=(0, 0, 0, 1)):
    other = pushes[:-1] + (1 - pushes[-1],)
    print("\nFive grains, starting marks in units of 1/" + str(1 << len(pushes)))
    for tape in (pushes, other):
        starts = row_starts(5, tape)
        print(" ", "".join(map(str, tape)), " ", *starts)
    loss = first_loss(chain(5), row_starts(5, pushes), len(pushes), other)
    print("Change the last push after setup. First loss (knock, sites)", loss)

    ring = chain(4, closed=True)
    count = sum(first_loss(ring, start, 3) is None for start in product(range(8), repeat=4))
    print("Four grains in a ring for three knocks.", count, "of", 8**4, "starts survive.")

    print("\nTurn the penny. Grains moved for each last pair xy")
    print("             00  01  10  11")
    for label, changed in (("original", False), ("rewired", True)):
        films = {s[0:6:2]: s for s in settings(penny_contacts(changed))}
        before = films[0, 1, 0]
        costs = [moved(before, films[1, x, y]) for x, y in product((0, 1), repeat=2)]
        print(f"  {label:<9}", *(f"{n:3}" for n in costs))

    wires, w = sample_contacts()
    choices = list(sample_settings(wires))
    before = next(s for s in choices if s[0:14:2] == (0, 1, 0) + table)
    price, after = min((moved(before, s), s) for s in choices if s[0])
    print(f"\nSame {len(wires)} grains. Load", "".join(map(str, table)), "with xy = 10.")
    print("  Cheapest turn costs", price, "and w reads", after[w])


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description="Change the last push on five grains.")
    parser.add_argument("pushes", nargs="?", default="010", help="a nonempty string of bits")
    parser.add_argument("--table", default="0001", help="four answers in order 00 01 10 11")
    args = parser.parse_args()
    if not args.pushes or set(args.pushes) - set("01"):
        parser.error("give a nonempty string of zeros and ones")
    if len(args.table) != 4 or set(args.table) - set("01"):
        parser.error("give four bits for the truth table")
    show_grains(tuple(map(int, args.pushes)), tuple(map(int, args.table)))
