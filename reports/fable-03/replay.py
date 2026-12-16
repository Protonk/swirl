"""The chalkboard visit. Run from Swirl with python3 reports/fable-03/replay.py."""

from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from growth.lens.faces import opening, reach, trades
from growth.lens.history import collect
from growth.post import PORTS, Post
from swirl.dido import common_hand
from tests.test_clock_history import paint


def at_the_desk(post, tag):
    """Compare records at the moment of presence. A private wait is one place."""
    i = post.letters.index(tag)
    if i >= post.volume * PORTS:
        return i, (post.routes[i],), (tag,)
    start = i // PORTS * PORTS
    slots = slice(start, start + PORTS)
    return i, tuple(post.routes[slots]), tuple(post.letters[slots])


def anonymous(view):
    i, exits, seals = view
    return i, exits, tuple(map(bool, seals))


def two_sixes():
    p = reach(opening(5), 76)
    assert p.letters[965] == 143
    while p.tick < 80:
        assert all(143 not in (p.letters[i], p.letters[j]) for i, j in trades(p))
        p.step()
        if p.tick < 80:
            assert not p.letters[965]
    assert (p.letters[965], p.letters[966]) == (91, 271)
    assert (965, 966) in trades(p)
    reports = collect(deepcopy(p), 5)
    assert reports.invitations[91] == (143, 4)
    assert p.letters[1522] == 143
    assert common_hand(reports.invitations, reports.pairs, 91)[0] == 2
    wall = paint([p.routes], 965, 6)
    assert len(wall) == 102
    watches = {p.letters[i]: face for i, face in wall.items() if p.letters[i]}
    first = []
    while p.tick <= 89:
        if p.tick == 84:
            assert (963, 983) in trades(p)
            assert (p.letters[963], p.letters[983]) == (271, 143)
            assert p.letters[1522] == 91
            gaps = collect(deepcopy(p), 0).invitations
            assert gaps[271][1] == gaps[143][1] == 6
            assert gaps[91] == (143, 4) and gaps[42] == (271, 6)
        for i, face in wall.items():
            x = p.letters[i]
            if x in watches:
                reading = (watches[x] + p.tick - 80) % 6
                if reading != face:
                    first.append((p.tick, x, i, face, reading))
        p.step()
    assert first == [(89, 91, 1366, 5, 3)]
    print("First disagreement among the opening letters on the painted road", first[0])


def travelling_marks():
    """A bit from each end, copied in both directions only by trading partners."""
    p = opening(149, -1)
    start = p.letters.index(301)
    inv = collect(deepcopy(p), 0).invitations
    assert inv[301] == (295, 3) and inv[295] == (301, 9)
    roads, meetings = [], {}
    marks = {301: 1, 295: 2}
    while p.tick <= 175:
        if p.tick <= 43:
            roads.append(p.routes[:])
        for i, j in trades(p):
            a, b = p.letters[i], p.letters[j]
            marks[a] = marks[b] = marks.get(a, 0) | marks.get(b, 0)
            if marks[a] == 3:
                meetings.setdefault(a, p.tick)
                meetings.setdefault(b, p.tick)
        p.step()
    assert paint(roads[:-1], start, 2) is not None
    assert paint(roads, start, 2) is None
    assert sorted(meetings.items(), key=lambda pair: pair[1])[:2] == [(306, 95), (132, 95)]
    assert (meetings[301], meetings[295]) == (142, 175)
    print("Seed 149. Two fails on map 43. First joint news at", min(meetings.values()),
          "and with the senders at", meetings[301], meetings[295])


def compare_openings():
    post = Post(3, 8, sigma=-1)
    other = deepcopy(post)
    assert post.switch == (52, 48)
    assert post.letters[545] == 83 and post.routes[545] == 720 and not post.letters[720]
    other.letters[545], other.letters[720] = 0, 83
    book = collect(deepcopy(post), 48)
    moved = collect(deepcopy(other), 132)
    assert book.invitations == moved.invitations
    assert book.invitations[13] == (14, 9) and book.invitations[14] == (13, 3)
    assert common_hand(book.invitations, book.pairs, 13)[0] == 12
    assert common_hand(moved.invitations, moved.pairs, 13)[0] == 1

    old = post.routes[:], post.letters[:]
    roads, changed = [], []
    named, hidden, spent = {}, {}, {}
    changed_trades = []
    marks = {13: 1, 14: 2}
    heard = {}
    for t in range(133):
        if t == 48:
            assert (post.routes, post.letters) == old
        if t < 48:
            roads.append(post.routes[:])
        changed.append(other.routes[:])
        for seal in (13, 14):
            left, right = at_the_desk(post, seal), at_the_desk(other, seal)
            if left != right:
                named.setdefault(seal, t)
            if anonymous(left) != anonymous(right):
                hidden.setdefault(seal, t)
        if t == 32:
            assert (post.letters[16], other.letters[16]) == (56, 5)
        if t == 11:
            desk = slice(13 * PORTS, 14 * PORTS)
            assert sorted(filter(bool, post.letters[desk])) == [27, 61, 83]
            assert sorted(filter(bool, other.letters[desk])) == [27, 61]
        if set(trades(post)) != set(trades(other)):
            changed_trades.append(t)
        if t <= 131:
            for p in (post, other):
                assert all(83 not in (p.letters[i], p.letters[j]) for i, j in trades(p))
        for i, j in trades(other):
            pair = tuple(sorted((other.letters[i], other.letters[j])))
            spent.setdefault(pair, t)
            a, b = pair
            marks[a] = marks[b] = marks.get(a, 0) | marks.get(b, 0)
            if marks[a] == 3:
                heard.setdefault(a, t)
                heard.setdefault(b, t)
        post.step()
        other.step()
    assert named == {13: 32, 14: 42} and hidden == {13: 69, 14: 68}
    assert changed_trades[0] == 11
    assert heard == {102: 132, 85: 132}
    assert [spent[p] for p in [(13, 144), (85, 144), (14, 85)]] == [129, 109, 131]
    assert len(paint(roads, 52, 12)) == 12
    assert len(paint(changed[:-1], 52, 2)) == 192
    assert paint(changed, 52, 2) is None
    print("First different visits by 13 and 14",
          [(named[x], hidden[x]) for x in (13, 14)], "(named, anonymous)")
    print("A twelve works through a complete return at 48. With 83 advanced, two fails on map 132.")


if __name__ == "__main__":
    two_sixes()
    travelling_marks()
    compare_openings()
