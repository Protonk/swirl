"""Three houses reading the marks they hand on. See ANY-ONE.md.

The post has queues, doors and switches. Everything from 'advance' down
belongs to the investigator, including the choice of a cut for comparison.
"""

from collections import Counter
from itertools import combinations, product
from typing import NamedTuple


SIGNS = str.maketrans("+-", "-+")
HOUSES = (0, 1, 2)
RULES = ("doors", "letters", "comparisons")


def visit(switch, doors, mail, rule="doors", undo=False):
    """Arrivals and departures are ordered clockwise, then anticlockwise.

    A double arrival exchanges both signs. Equality survives exchanging
    the two roads and also survives turning both deposits over.
    """
    if rule not in RULES:
        raise ValueError(rule)
    pair = "0" not in mail
    on_doors = doors[0] == doors[1]
    on_letters = mail[0] == mail[1]
    if undo:
        on_doors, on_letters = on_letters, on_doors
    if rule == "comparisons":
        trade = pair and on_doors == on_letters
    else:
        trade = pair and (on_doors if rule == "doors" else on_letters)

    if trade and undo:
        switch = "0" if switch == "1" else "1"
        doors = doors.translate(SIGNS)
    if undo and switch == "0":
        mail = mail[::-1]

    left = "".join(x if x != "0" else d for x, d in zip(mail, doors))
    taken = "".join(d if x != "0" else "0" for x, d in zip(mail, doors))

    if not undo and switch == "0":
        taken = taken[::-1]
    if trade and not undo:
        switch = "0" if switch == "1" else "1"
        left = left.translate(SIGNS)
    return switch, left, taken


class Post:
    """Road i joins i to i+1. Two envelopes per road, in FIFO order."""

    def __init__(self, switches, doors, clockwise, counter, rule="doors"):
        self.switches = list(switches)
        self.doors = list(doors)
        self.cw = list(clockwise)
        self.ccw = list(counter)
        self.rule = rule
        if not all(len(row) == 3 for row in (switches, doors, clockwise, counter)):
            raise ValueError("three houses and three roads")
        if (rule not in RULES or any(s not in ("0", "1") for s in switches)
                or any(len(d) != 2 or set(d) - set("+-") for d in doors)):
            raise ValueError("unknown rule, switch or sign")
        if any(len(a+b) != 2 or set(a+b) - set("+-0") for a, b in zip(self.cw, self.ccw)):
            raise ValueError("two envelopes per road")

    @classmethod
    def from_frame(cls, frame, rule="doors"):
        """At a balanced cut, read switches, incoming mail, then doors by house."""
        if len(frame) != 15 or frame[3:9].count("0") != 3:
            raise ValueError("three switches, three letters, three blanks and six doors")
        return cls(frame[:3], [frame[i:i+2] for i in (9, 11, 13)],
                   [frame[i] for i in (5, 7, 3)], [frame[i] for i in (4, 6, 8)], rule)

    def frame(self):
        if any(len(q) != 1 for q in self.cw):
            raise ValueError("the roads are not balanced")
        mail = "".join(self.cw[i-1] + self.ccw[i] for i in HOUSES)
        return "".join(self.switches) + mail + "".join(self.doors)

    def snapshot(self):
        return tuple(map(tuple, (self.switches, self.doors, self.cw, self.ccw))) + (self.rule,)

    def ready(self, i, undo=False):
        if undo:
            return bool(self.cw[i] and self.ccw[i-1])
        return bool(self.cw[i-1] and self.ccw[i])

    def serve(self, i, undo=False):
        """Take the two oldest receipts, or take back the two newest dispatches."""
        if not self.ready(i, undo):
            raise ValueError("missing envelope")
        if undo:
            mail = self.cw[i][-1] + self.ccw[i-1][-1]
            self.cw[i], self.ccw[i-1] = self.cw[i][:-1], self.ccw[i-1][:-1]
        else:
            mail = self.cw[i-1][0] + self.ccw[i][0]
            self.cw[i-1], self.ccw[i] = self.cw[i-1][1:], self.ccw[i][1:]
        self.switches[i], self.doors[i], outgoing = visit(
            self.switches[i], self.doors[i], mail, self.rule, undo)
        if undo:
            self.cw[i-1] = outgoing[0] + self.cw[i-1]
            self.ccw[i] = outgoing[1] + self.ccw[i]
        else:
            self.cw[i] += outgoing[0]
            self.ccw[i-1] += outgoing[1]
        return mail, outgoing


# The following dates, alternative openings and counts are all ours.
FIRST = "1110+-00--+---+"
VISITOR = "0010+0+0----+++"
B_DOOR = 11


def advance(frame, rule="doors", order=HOUSES, undo=False):
    post = Post.from_frame(frame, rule)
    for i in order:
        post.serve(i, undo)
    return post.frame()


def film(start=FIRST, rule="doors"):
    """A full orbit at balanced cuts. Each local operation has an inverse."""
    post = Post.from_frame(start, rule)
    frames = [start]
    while True:
        for i in HOUSES:
            post.serve(i)
        frame = post.frame()
        if frame == start:
            return frames
        frames.append(frame)


def mirror(frame):
    """Fix A, exchange B and C and exchange the entrances at each house."""
    return (frame[0] + frame[2] + frame[1] + frame[3:5][::-1] + frame[5:9][::-1]
            + frame[9:11][::-1] + frame[11:][::-1])


def change(frame, index):
    if frame[index] not in "+-":
        raise ValueError("choose a sign")
    return frame[:index] + frame[index].translate(SIGNS) + frame[index+1:]


def alternatives(frame):
    return [change(frame, j) for j, c in enumerate(frame) if c in "+-"]


class Traffic(NamedTuple):
    period: int
    pairs: int
    trades: int
    per_road: int


def traffic(frames):
    """Count crossings of the same road in both directions, on a whole period."""
    counts = [sum((s[3+2*((i+1) % 3)] != "0") - (s[4+2*i] != "0") for s in frames)
              for i in HOUSES]
    if len(set(counts)) != 1:
        raise ValueError("unequal road counts")
    pairs = sum("0" not in s[j:j+2] for s in frames for j in (3, 5, 7))
    trades = sum(s[i] != frames[t-1][i] for t, s in enumerate(frames) for i in HOUSES)
    return Traffic(len(frames), pairs, trades, counts[0])


def matches(frames):
    """Index all dates after exchanging sign names, with and without reflection."""
    return ({s.translate(SIGNS): i for i, s in enumerate(frames)},
            {mirror(s).translate(SIGNS): i for i, s in enumerate(frames)})


def dated_counts(start):
    """How many opening signings still give exactly the dated switches and mail?

    The mail observation records occupied entrances only. We propagate
    each candidate independently until only the forced pair remains or
    all surviving candidates recur together. Used for the example dates.
    """
    def visible(s):
        return s[:9].replace("-", "+")

    slots = [i for i, x in enumerate(start) if x in "+-"]
    candidates = []
    for signs in product("+-", repeat=len(slots)):
        s = list(start)
        for i, x in zip(slots, signs):
            s[i] = x
        candidates.append("".join(s))
    seen = set()
    wanted = start
    while len(candidates) > 2:
        key = wanted, frozenset(candidates)
        if key in seen:
            break
        seen.add(key)
        yield len(candidates)
        wanted = advance(wanted)
        candidates = [s for s in map(advance, candidates) if visible(s) == visible(wanted)]
    yield len(candidates)


def census(rule="doors"):
    """Count oriented, signed orbits without identifying dates across symmetries."""
    seen = set()
    periods = Counter()
    for switches in product("01", repeat=3):
        for occupied in combinations(range(6), 3):
            for signs in product("+-", repeat=9):
                mail = list("000000")
                for i, x in zip(occupied, signs):
                    mail[i] = x
                start = "".join(switches) + "".join(mail) + "".join(signs[3:])
                if start not in seen:
                    frames = film(start, rule)
                    seen.update(frames)
                    periods[len(frames)] += 1
    return periods


def empty_road(toward_c, a="--"):
    """Only the two blank envelopes on BC change direction."""
    if toward_c not in (0, 1, 2):
        raise ValueError("two envelopes on BC")
    return Post("100", [a, "+-", "-+"], ["", "0"*toward_c, "-"],
                ["-+", "0"*(2-toward_c), "0"])


def full_road(toward_c, split="--"):
    """Send alternating signs either way. A split may choose both initial signs."""
    if toward_c == 1:
        if len(split) != 2 or set(split) - set("+-"):
            raise ValueError("one letter each way")
        forward, backward = split
    elif toward_c in (0, 2):
        forward, backward = ("-+", "") if toward_c else ("", "-+")
    else:
        raise ValueError("two envelopes on BC")
    return Post("011", ["--", "--", "+-"], ["", forward, "-"], ["-+", backward, "+"])


def receipt(post, i):
    """Investigator records one visit, without reading the lengths of the queues."""
    before = post.switches[i], post.doors[i]
    mail, outgoing = post.serve(i)
    return before, mail, outgoing, (post.switches[i], post.doors[i])


def forced_records(setup=empty_road):
    """Read each house separately in the opening with just one possible order."""
    post = setup(0)
    opening = post.snapshot()
    records = [[], [], []]
    while True:
        i, = (h for h in HOUSES if post.ready(h))
        records[i].append(receipt(post, i))
        if post.snapshot() == opening:
            return records


def all_orders(post, records):
    """Explore every reachable queue state with a position in each proposed word.

    A closed graph with no dead ends and no mismatches certifies the words
    indefinitely. Each position belongs to the check, never to the house.
    """
    pending = [(post.snapshot(), (0, 0, 0))]
    seen = set()
    edges = 0
    while pending:
        state, positions = pending.pop()
        if (state, positions) in seen:
            continue
        seen.add((state, positions))
        before = Post(*state)
        ready = [i for i in HOUSES if before.ready(i)]
        if not ready:
            raise AssertionError("no delivery possible")
        for i in ready:
            post = Post(*state)
            if receipt(post, i) != records[i][positions[i]]:
                raise AssertionError((i, positions, state))
            indices = list(positions)
            indices[i] = (indices[i]+1) % len(records[i])
            pending.append((post.snapshot(), tuple(indices)))
            edges += 1
    return len(seen), edges


def show_any_one():
    print("\nChange any one   cuts, pairs, trades, net per road")
    for rule in RULES:
        print("  visitor", rule, *traffic(film(VISITOR, rule)))
    frames = film()
    same, reflected = matches(frames)
    print("  original", *traffic(frames))
    for t in (0, 484, 1186):
        s = frames[t]
        other = alternatives(s)
        print(f"  {t:4}  {s}  dated={sum(x in same for x in other)}"
              f"  mirrored={sum(x in reflected for x in other)}"
              f"  change B's door", *traffic(film(change(s, B_DOOR))))
    print("  all nine on one side", *(sum(all(x in index for x in alternatives(s))
                                           for s in frames) for index in (same, reflected)))
    for road, cases in ((empty_road, (0, 1, 2)), (full_road, (0, 2))):
        records = forced_records(road)
        print(" ", road.__name__, "visits per house", *(len(row) for row in records))
        for n in cases:
            print(f"  {n} toward C   configurations and legal moves", *all_orders(road(n), records))


if __name__ == "__main__":
    show_any_one()
    counts = census()
    print("  frames, films, longest, of that length",
          sum(k*n for k, n in counts.items()), sum(counts.values()), max(counts), counts[max(counts)])
