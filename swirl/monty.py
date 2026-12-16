"""The three studios. Exact counts on 18 histories and six independent die faces."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product

from .dido import penny_clock, replacement_knock, replay_knock, table_knock


DRAWS = tuple(product("ABC", "BC", range(3)))
STUDIOS = (1, 2, 3)
FACES = range(1, 7)


def intended(prize, probe):
    if prize != probe:
        return probe
    return "C" if probe == "B" else "B"


def original(draw):
    """Knocks for One, Two and Three on the same sealed slip."""
    prize, probe, ticket = draw
    return 1 + (probe == prize), 1 + (ticket == 0), 1 + (prize == "A")


def seal(draw):
    prize, probe, ticket = draw
    row = 0 if prize == "A" else 2 if probe == prize else 1
    return 2 * row + (ticket == 0)


def film(studio):
    """Joint counts (prize, opened door, knock) at the original studio."""
    return Counter((p, intended(p, f), original((p, f, j))[studio - 1])
                   for p, f, j in DRAWS)


def die_film(b, c):
    """Reader counteroffers. The two cutoffs depend only on the opened door."""
    if any(n not in range(7) for n in (b, c)):
        raise ValueError("expected counts of late faces")
    decoder = {"B": [str(b)], "C": [str(c)]}
    counts = Counter()
    for p, f, _ in DRAWS:
        d = intended(p, f)
        for face in FACES:
            counts[p, d, table_knock(decoder, d, 0, 1, face)] += 1
    return counts


def through_offer(counts):
    public = Counter()
    for (_, door, knock), n in counts.items():
        public[door, knock] += n
    return public


def switch_rate(counts, door=None, knock=None):
    rows = [(p, n) for (p, d, t), n in counts.items()
            if (door is None or door == d) and (knock is None or knock == t)]
    return Fraction(sum(n for p, n in rows if p != "A"), sum(n for _, n in rows))


def wins(counts, policy):
    """A player's policy can see just the opened door and knock."""
    return Fraction(sum(n for (p, d, t), n in counts.items() if policy(d, t) == (p != "A")),
                    sum(counts.values()))


def net(counts, policy, charged):
    """Expected net dollars. A switch costs one dollar on the named records."""
    paid = sum(n for (d, t), n in through_offer(counts).items()
               if (d, t) in charged and policy(d, t))
    return wins(counts, policy) - Fraction(paid, sum(counts.values()))


def audit(send, listen):
    """Send once. For each studio compare public counts, full counts and exact plays."""
    mail = {draw: send(draw) for draw in DRAWS}
    report = []
    for s in STUDIOS:
        expected = Counter({row: n * len(FACES) for row, n in film(s).items()})
        got = Counter()
        misses = 0
        for draw in DRAWS:
            p, f, _ = draw
            door = intended(p, f)
            for die in FACES:
                t = listen(door, mail[draw], s, die)
                if t not in (1, 2):
                    raise ValueError("open at knock one or two")
                got[p, door, t] += 1
                misses += t != original(draw)[s - 1]
        report.append((through_offer(got) == through_offer(expected), got == expected, misses))
    return tuple(report)


def audit_table(table):
    """The first line of each builder's submission is a finite program, read as data."""
    if not isinstance(table, dict) or set(table) != {"send", "B", "C"}:
        raise ValueError("expected send, B and C")
    labels = table["send"]
    if not isinstance(labels, str) or len(labels) != len(DRAWS):
        raise ValueError("one symbol per draw")
    width = len(set(labels))
    if width > 10 or set(labels) != set("0123456789"[:width]):
        raise ValueError("consecutive labels from 0 required")
    decoder = {d: table[d] for d in "BC"}
    for rules in decoder.values():
        if not isinstance(rules, list) or len(rules) != len(STUDIOS):
            raise ValueError("one rule per studio")
        if any(not isinstance(r, str) or len(r) != width or set(r) - set("0123456")
               for r in rules):
            raise ValueError("one cutoff from 0 to 6 per symbol")
    mail = dict(zip(DRAWS, map(int, labels)))
    return width, audit(mail.__getitem__, lambda d, m, s, face: table_knock(decoder, d, m, s, face))


def deterministic_clock(table):
    """Return the three answers on each draw. No fresh die is available."""
    audit_table(table)
    decoder = {d: table[d] for d in "BC"}
    if any(set(r) - set("06") for rules in decoder.values() for r in rules):
        raise ValueError("the die is missing")
    actual = {}
    for draw, symbol in zip(DRAWS, table["send"]):
        d = intended(*draw[:2])
        actual[draw] = tuple(table_knock(decoder, d, int(symbol), s, 1) for s in STUDIOS)

    return actual.__getitem__


def joint(clock, indices=(0, 1, 2)):
    """The customers learn the prize and door, but never the probe or ticket."""
    counts = Counter()
    for draw in DRAWS:
        p, f, _ = draw
        times = clock(draw)
        counts[(p, intended(p, f)) + tuple(times[i] for i in indices)] += 1
    return counts


def pair_checks(table):
    actual = deterministic_clock(table)
    return tuple(joint(original, (i, j)) == joint(actual, (i, j))
                 for i, j in combinations(range(3), 2))


def private_penny(draw, heads):
    return penny_clock((draw[0] == "A", draw[2] == 0), heads)


def show_monty():
    print("\nA complaint about the clock   Switch rates after C, then wins across all plays")
    print("studio  early   late   always switch   switch early and stay late")
    for s in STUDIOS:
        counts = film(s)
        early, late = [switch_rate(counts, "C", k) for k in (1, 2)]
        print(f"   {s}   {str(early):>6} {str(late):>6} {str(switch_rate(counts)):>12}"
              f"       {wins(counts, lambda d, t: t == 1)}")
    for name, sender, clock in (
        ("Door alone", lambda draw: None, lambda d, m, s, f: replacement_knock(s, f)),
        ("A wins", lambda draw: draw[0] == "A", lambda d, m, s, f: replacement_knock(s, f, m)),
        ("Sealed slip", seal, lambda d, m, s, f: replay_knock(s, m)),
    ):
        results = audit(sender, clock)
        print(name, "full law", [ok for _, ok, _ in results],
              "different knocks out of 108", [n for _, _, n in results])
    target = joint(original)
    tossed = [joint(lambda draw: private_penny(draw, face)) for face in (False, True)]
    print("Four messages and a private penny, all three together:",
          tossed[0] + tossed[1] == target + target)
    print("Switch only on late C. Delay faces at B and C, win rate")
    for b in (1, 2, 3):
        print(b, 4 - b, wins(die_film(b, 4 - b), lambda d, t: (d, t) == ("C", 2)))


if __name__ == "__main__":
    show_monty()
