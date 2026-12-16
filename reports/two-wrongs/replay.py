"""Oppose the bench against the raw deals, payments and submitted wire tables."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from swirl import cards
from swirl.counterfactuals import closing_bit
from swirl.dido import redeal
from swirl import monty


def pegs():
    def judgments(a, b, unit):
        # Distance error alone, endpoint error alone, both errors.
        return min(a, b) >= 13*unit, min(a, b) > 14*unit, min(a, b) > 13*unit

    assert closing_bit(14, 4, [18]) is None
    assert closing_bit(14, 4, [19, 32]) == 0
    for total in (28, 29):
        rows = []
        for a in range(1, total):
            paid = closing_bit(14, 4, [4+a, 4+total])
            trials = judgments(a, total-a, 1)
            assert paid == trials[-1]
            if total == 28:
                assert paid == (a == 14)
            if a in (13, 14, 15):
                rows.append((paid, *trials))
        if total == 28:
            assert list(zip(*rows)) == [(0, 1, 0), (1, 1, 1), (0, 0, 0), (0, 1, 0)]
        else:
            assert rows[-1][0] == 1
    assert closing_bit(28, 8, [35, 64]) == 0 and judgments(27, 29, 2)[-1]
    print("Pegs     28 and 29 on the lift. A half-notch separates the two thresholds.")


def dealers():
    # Weigh complete card strings. Keep the join offset as part of the record.
    for source in (cards.fair_windows, cards.paired_windows):
        for n in range(6, 11):
            law = {ab: Counter() for ab in [(2, 2), (1, 2), (2, 3), (1, 3)]}
            first = Counter()
            seen = set()
            for offset, xs, weight in source(n):
                def deal(deck, wait):
                    return "".join("RB"[c != deck[0]] for c in deck[wait:])

                def child(deck):
                    return "".join(redeal(cards.changes(deck)))

                assert child(xs) == deal(xs, 2)
                actual = child(child(xs))
                first[deal(xs, 1)[0]] += weight
                for a, b in law:
                    zs = deal(deal(xs, a), b)
                    law[a, b][offset, zs] += weight
                    assert cards.changes(zs) == cards.changes(xs)[a+b:]
                    if zs != actual:
                        seen.add((a, b))
                    if (a, b) == (1, 3):
                        assert cards.changes(zs) == cards.changes(actual)
            target = Counter()
            for offset, xs, weight in source(n-4):
                target[offset, xs] += weight
            assert law[2, 2] == law[1, 3] == target
            assert law[1, 2] != target != law[2, 3]
            assert seen == {(1, 2), (2, 3), (1, 3)}
            assert first["B"] == (Fraction(3, 4) if source is cards.paired_windows else Fraction(1, 2))
    print("Dealers  6–10 reports, both decks. Same last lamps and law, different cards.")


def submission(name):
    path = ROOT / f"reports/monty-01/again/replies/{name}.md"
    return json.loads(path.read_text().split("## Missing\n\n")[1].splitlines()[0])


def rename(table, names):
    # names[old] is the new wire symbol. Undo that permutation when listening.
    def reorder(row):
        return "".join(row[names.index(d)] for d in "01234")
    return dict(send="".join(names[int(i)] for i in table["send"]),
                **{door: list(map(reorder, table[door])) for door in "BC"})


def run(sender, receiver):
    # Read the submissions directly. Check the project's interpreter on every slip.
    play = monty.deterministic_clock(dict(receiver, send=sender["send"]))
    book = []
    for symbol, draw in zip(sender["send"], product("ABC", "BC", range(3))):
        prize, probe, _ = draw
        door = probe if prize == "A" else ({"B", "C"} - {prize}).pop()
        late = tuple(row[int(symbol)] == "6" for row in receiver[door])
        assert play(draw) == tuple(1 + bit for bit in late)
        book.append((prize, door, *late))
    return book


def off_a(book):
    return tuple(book["C", "B", one, two, False] for one, two in product((True, False), repeat=2))


def customer(book):
    return Counter({(one, two): sum(book["C", "B", one, two, three] for three in (0, 1))
                    for one, two in product((True, False), repeat=2)})


def deviations(book):
    # The wager in In Plain Sight sees ONLY One and Two, even if Three is wrong.
    slips = customer(book)
    return slips[1, 1] + slips[1, 0] - 3, slips[1, 1] + slips[0, 1] - 2


def wager(u, v):
    # A zero vector or opposite rays certify impossibility for ALL real prices.
    (x, y), (z, w) = u, v
    if (0, 0) in (u, v):
        return "zero"
    if x*w == y*z and x*z + y*w < 0:
        return "opposite"
    for a, b in product(range(-5, 6), repeat=2):
        if a*x + b*y > 0 and a*z + b*w > 0:
            return "separated"
    raise AssertionError((u, v))


def cover(alice, hh, tt, u, v):
    # Recover the narrow law with some crossed plays. Balance the two
    # marginal counts first, then correct the count of joint delays.
    du, dv = deviations(u), deviations(v)
    if (0, 0) in (du, dv):
        p, q = int(du == (0, 0)), int(dv == (0, 0))
    else:
        p, q = sum(map(abs, dv)), sum(map(abs, du))
    r = p*customer(u)[1, 1] + q*customer(v)[1, 1] - (p+q)
    weights = (max(r, 0), max(-r, 0), p, q)
    result = Counter()
    for book, count in zip((hh, tt, u, v), weights):
        for _ in range(count):
            result.update(customer(book))
    assert p+q > 0
    assert result == Counter({k: n*sum(weights) for k, n in customer(alice).items()})


def clocks():
    alice = Counter()
    for prize, probe, ticket in product("ABC", "BC", range(3)):
        door = probe if prize == "A" else ({"B", "C"} - {prize}).pop()
        alice[prize, door, probe != door, not ticket, prize == "A"] += 1
    assert off_a(alice) == (1, 2, 1, 2)
    h, t = submission("03"), submission("05")
    hh, tt = map(Counter, (run(h, h), run(t, t)))
    assert hh != alice != tt and hh + tt == alice + alice
    assert off_a(hh) == (0, 3, 2, 1) and off_a(tt) == (2, 1, 0, 3)
    # Weights on the excess late counts of One and Two at C,B.
    wagers = {"01234": (2, -3), "01243": (0, 1), "01423": (-2, -3), "01432": (0, -1)}
    assert all(deviations(book) == (0, 0) for book in (alice, hh, tt))
    wins, narrow = Counter(), Counter()
    for names in map("".join, permutations("01234")):
        other = rename(t, names)
        assert run(other, other) == run(t, t)
        uv = [Counter(run(h, other)), Counter(run(other, h))]
        result = wager(*map(deviations, uv))
        narrow[result] += 1
        if result != "separated":
            cover(alice, hh, tt, *uv)
        if set(names[:2]) != set("01"):
            def score(book):
                return sum(n for (p, d, _, _, three), n in book.items() if p == "C" and d == "B" and three)
            kind = "Three off A"
        elif names.startswith("10"):
            def score(book):
                return book["A", "B", False, True, True] - 1
            kind = "Two on A"
        elif names in wagers:
            def score(book):
                both, one, two, _ = off_a(book)
                a, b = wagers[names]
                return a*(both + one - 3) + b*(both + two - 2)
            kind = names
        else:
            u, v = uv
            assert u != alice != v and u + v == alice + alice
            assert hh + tt + u + v == alice + alice + alice + alice
            if names == "01324":
                assert [2*x - 3*y for x, y in map(deviations, uv)] == [4, -4]
            else:
                assert names == "01342" and (u, v) == (tt, hh)
            print("Clocks  ", names, "crossed", off_a(u), off_a(v), "cancel")
            wins["cancel"] += 1
            continue
        assert all(score(book) == 0 for book in (hh, tt, alice))
        assert all(score(book) > 0 for book in uv)
        assert uv[0] + uv[1] != alice + alice
        if names == "01234":
            assert list(map(off_a, uv)) == [(3, 2, 0, 1), (0, 2, 1, 3)]
        wins[kind] += 1
    assert wins == {"Three off A": 108, "Two on A": 6, "cancel": 2, **dict.fromkeys(wagers, 1)}
    assert narrow == {"zero": 14, "opposite": 5, "separated": 101}
    print("Clocks   C,B with One and Two", dict(narrow))
    print("Clocks   full record", dict(wins))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    pegs()
    dealers()
    clocks()
