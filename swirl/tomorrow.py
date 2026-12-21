"""Take away the prepared tables. Run python3 -m swirl.tomorrow."""

from itertools import islice, repeat
from typing import NamedTuple

from .after_you import join, move, replies
from .dido import read_addition, read_right_join
from .tables import arrive

U = (3, 5)


def steps(slip, count):
    for _ in range(count):
        slip = move(slip)
        if slip is None:
            raise ValueError("a quiet slip cannot move")
    return slip


def pile(slip, count):
    """The effect of joining count identical copies, with no copying in play."""
    if count < 1:
        raise ValueError("a pile needs at least one slip")
    a, b = slip
    return count*a, count*b


def departures(tables, a, b):
    """Two pre-arrival slips for a working table. Let both return each time.

    The caller supplies the order of service. The third slip leaves as soon
    as its two companions are ready for another trip.
    """
    while True:
        if arrive(a, tables, split=True):
            raise ValueError("the first guest must sit")
        returning, b, away = arrive(b, tables, split=True)
        a, = arrive(returning, tables, split=True)
        yield away


def corner(stock):
    """Three departures make (99,57) at unit scale."""
    first = join(steps(next(stock), 2), move(next(stock)))
    return move(join(steps(first, 2), move(next(stock))))


def arm(stock, count):
    """Move the first slip count times before joining it to the second."""
    return steps(join(steps(next(stock), count), next(stock)), 3)


def pair(stock):
    """Make the two free slips for the listening experiment."""
    return join(corner(stock), arm(stock, 1)), next(stock)


def play(top, bottom, *, finish_left=True):
    """Give the smaller total the floor. The top slip wins a tie.

    Normally keep going until the speaker writes on the left. For the
    control, compare after every word. Only the word goes to the listener.
    """
    slips = [top, bottom]
    while True:
        i = 0 if sum(slips[0]) <= sum(slips[1]) else 1
        while True:
            moved = move(slips[i])
            if moved is None:
                raise ValueError("play needs two moving slips")
            slips[i] = moved
            word = max(moved)
            yield word, *slips
            if not finish_left or moved[0] == word:
                break


def at_twenty(writer, other, partner, *, partner_first=True):
    """Count replacements only. The investigator can also inspect the join."""
    moved = move(writer)
    first, last = (partner, other) if partner_first else (other, partner)
    middle = join(moved, first)
    combined = join(middle, last)
    return max(moved), middle, combined, max(move(combined))


def build(stock):
    """Make a quiet slip and two guests from twelve separate departures.

    All the joins here are appointments chosen by the players. No automatic
    table is struck during the preparation. See notes/TOMORROW.md.
    """
    table = join(corner(stock), arm(stock, 3))
    a = join(steps(next(stock), 6), join(move(next(stock)), next(stock)))
    b = join(move(next(stock)), next(stock))
    for _ in range(2):
        b = join(steps(b, 2), next(stock))
    return table, a, b


def install(tables, parts):
    """Put a newly made equal pair to work."""
    (e, f), a, b = parts
    if e != f or e in tables or sum(a) != e or b != a[::-1]:
        raise ValueError("need a fresh table and two opposite guests")
    tables[e] = None
    return departures(tables, a, b)


def from_55(stock):
    """Make two mirror pairs from 550 departures (34,55). Join one pair."""
    def bundle(plain, advanced):
        parts = [next(stock) for _ in range(plain)]
        parts.extend(move(next(stock)) for _ in range(advanced))
        result = parts[0]
        for part in parts[1:]:
            result = join(result, part)
        return result

    def guests():
        return bundle(157, 8), bundle(13, 97)

    table = join(*guests())
    return table, *guests()


class Kit(NamedTuple):
    address: int
    smaller: int
    table_cost: int
    first_cost: int
    second_cost: int

    @property
    def cost(self):
        return self.table_cost + self.first_cost + self.second_cost


def kits(through):
    """Cheapest independent move/join preparations by address and guest.

    At total n, the key a means (a,n-a). Store the minimum leaf count in
    a tree with identical (3,5) leaves. Both inputs have smaller totals.
    """
    cap = 2*through
    rows = [{} for _ in range(cap+1)]
    start = sum(U)
    if cap < start:
        return
    rows[start][U[0]] = 1
    for n in range(start, cap+1):
        for a, cost in rows[n].items():
            moved = move((a, n-a))
            if moved is not None and sum(moved) <= cap:
                dest = rows[sum(moved)]
                dest[moved[0]] = min(cost, dest.get(moved[0], cost))
            for m in range(start, min(n, cap-n)+1):
                dest = rows[n+m]
                for b, other in rows[m].items():
                    new = cost+other
                    if a+b not in dest or new < dest[a+b]:
                        dest[a+b] = new
    for e in range(1, through+1):
        if e not in rows[2*e]:
            continue
        for x, count in sorted(rows[e].items()):
            y = e-x
            if x < y < 2*x and y in rows[e]:
                yield Kit(e, x, rows[2*e][e], count, rows[e][y])


def due_at(word_number):
    """Two piles whose first tie in play occurs at word_number.

    Choose the closest unequal trip lengths k and l with k+l+1=word_number.
    Both trips have to end on the left, where play compares totals.
    """
    if word_number < 2:
        raise ValueError("allow at least one preparatory move")
    k = (word_number-2)//2
    l = word_number-1-k
    p, q = steps(U, k), steps(U, l)
    a = pile(U if k % 2 else U[::-1], sum(q))
    b = pile(U if l % 2 else U[::-1], sum(p))
    return (a, k), (b, l)


def show_tomorrow():
    print("\nTake away the tables")
    print("  One free slip:", list(islice(replies(U), 6)))
    print("  Only 55:", list(islice(departures({55: None}, (21, 34), (34, 21)), 4)))
    print("  From 55 with chosen joins:",
          from_55(departures({55: None}, (21, 34), (34, 21))))
    tables = {}
    parts = build(repeat(U, 12))
    print("  Twelve identical openings made", parts)
    source = install(tables, parts)
    for _ in range(3):
        parts = build(source)
        print("  Twelve departures from", max(tables), "made", parts)
        source = install(tables, parts)
    print("  First departure from the last table:", next(source))
    menu = list(kits(165))
    best = min(menu, key=lambda k: k.cost)
    print("  Through 165:", len(menu), "table and guest choices. Least stock:", best.cost, best)

    a, b = pair(repeat(U, 6))
    print("\nWhich was on top?")
    print("  Opening:", a, b)
    for finish_left in (True, False):
        print("  Give up the floor", "on the left" if finish_left else "after each word")
        for top, bottom in ((a, b), (b, a)):
            words = [w for w, _, _ in islice(play(top, bottom, finish_left=finish_left), 23)]
            print("   ", top, "on top:", *words[:19], "|", *words[19:])
            print("    Word 20 came from", read_addition(*words[19:21]) or "an unknown slip")
    print("\nLeave the choice of speaker to the players")
    a, b = steps(a, 6), steps(b, 13)
    for i, j in ((a, b), (b, a)):
        moved = move(i)
        word = max(moved)
        for together, speaker in ((False, moved), (False, j), (True, join(moved, j))):
            reply = max(move(speaker))
            reading = read_addition(word, reply, together=together)
            print("  ", "join" if together else "free", word, reply,
                  "=>", reading if reading else "order lost")
    print("  With one more slip under the cover")
    partner = steps(U[::-1], 14)
    for i, j in ((a, b), (b, a)):
        word, middle, _, reply = at_twenty(i, j, partner)
        print("  ", word, reply, "=> equal?", read_right_join(word, reply, partner),
              "reveal", middle)
        _, alternate, _, again = at_twenty(i, j, partner, partner_first=False)
        print("   Other order:", word, again, "reveal", alternate)


if __name__ == "__main__":
    show_tomorrow()
