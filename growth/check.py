"""Optional cross-check of the Python, browser and bulk players. Needs node and rustc."""

import json
import os
import subprocess
from itertools import islice
from tempfile import TemporaryDirectory

from .laps import follow, three_points
from .packets import packet_blocks
from .post import PORTS, Post
from .returns import DIDO, MOVED, Ledger, appointments, pennies
from .room import Room, opened
from .tapes import census, record, strip
from .turn import history
from .survey import HERE, build, run


def reference(n, seed, ticks, stride, mode, sigma):
    post = Post(n, seed, equal="equal" in mode, weave="weave" in mode, chain=mode == "chain",
                frozen="frozen" in mode, sigma=sigma)
    rows = []
    visited = [set() for _ in range(6*post.volume+1)]
    fifth = [0]*len(visited)
    for tick in range(ticks+1):
        if tick:
            post.step()
        for slot in range(PORTS*post.volume):
            tag = post.letters[slot]
            if tag:
                visited[tag].add(slot//PORTS)
                if len(visited[tag]) == 5 and not fifth[tag]:
                    fifth[tag] = tick
        if tick % stride and tick != ticks:
            continue
        cycles = post.cycles()
        width = 1
        while width <= n:
            boxes = list(post.boxes(width))
            values = (tick, post.digest(), len(post.routes), sum(cycles.values()), max(cycles),
                      width, max(boxes), sum((b-6*width**3)**2 for b in boxes))
            rows.append(list(map(str, values)))
            width *= 2
    return post, rows, fifth


def decode(reports):
    return {tuple(xyz): {t: tuple(seals) for t, *seals in visits}
            for xyz, visits in reports}


def check_returns():
    raw = subprocess.check_output([os.environ.get("NODE", "node"), str(HERE/"returns-check.js")])
    films = json.loads(raw)
    assert len(films) == 2
    for door, film in zip((DIDO, MOVED), films):
        assert len(film) == 1024
        ledger = Ledger()
        post = pennies(appointments(door))
        for i, pair in enumerate(islice(appointments(door), 1024)):
            slip = ledger.meet(*pair)
            p = int(slip.value * (1 << slip.cost))
            t = int(ledger.try_tail(2).value * (4 << slip.cost))
            reply, a, d = next(post)
            assert reply == ledger.dido_first
            assert film[i] == [f"{p:x}", f"{t:x}", f"{4*p+2:x}", reply,
                               a and list(a), d and list(d)], (door, i+1)
    print("Python and browser agree through 1,024 meetings in both worlds on receipts, continuations, orders and local answers.")


def check(exe):
    modes = ("mixed", "frozen", "equal", "frozen-equal", "weave", "frozen-weave", "chain")
    count = 0
    for mode in modes:
        for sigma, seed in ((1, 25), (-1, 0xffffffff)):
            args = (4, seed, 29, 4, mode, sigma)
            post, rows, fifth = reference(*args)
            bulk = [list(row.values()) for row in run(exe, *args, rewind=True)]
            command = [os.environ.get("NODE", "node"), str(HERE/"check.js"), *map(str, args)]
            browser = json.loads(subprocess.check_output(command, text=True))
            assert rows == bulk == browser["rows"], args
            assert browser["fifth"] == fifth, args
            if mode == "mixed":
                post80 = opened(4, 4, 80, sigma)
                for j, rule in enumerate(("local", "held", "shared")):
                    copy = Room(post80, rule)
                    histories = record(copy, 96)
                    addresses = [[*sheet, i] for _, (sheet, i) in sorted(copy.mail.items())]
                    row, actual, summary, reports = browser["rooms"][j]
                    assert (row, actual) == (copy.row(), addresses), (sigma, rule)
                    assert summary == census(histories, 96), (sigma, rule)
                    assert decode(reports) == histories, (sigma, rule)
                if sigma == 1:
                    _, blocks = packet_blocks()
                    predicted = {}
                    for side, start in [(-1, -234), (1, 650)]:
                        block = blocks[side]
                        for j in range(3):
                            predicted.update(strip(block, start + j*block.shift))
                    assert decode(browser["strips"]) == predicted
            assert browser["stamps"] == list(map(list, three_points(sigma)))
            _, misses, horizon, left = follow(post, 16)
            lap = browser["lap"]
            hops = horizon if left else max(misses, default=0)
            assert (lap["remaining"], lap["hops"]) == (left, hops)
            assert lap["loss"] == [misses[i] for i in range(1, hops+1)]
            count += len(rows)
    print(count, "rows match across three players, including every box size.")
    print("All 384 letter addresses match across Python and JS in six open worlds.")
    print("All junction tapes and seals agree through knock 96 in those worlds.")
    print("Six complete strips predicted from the packet returns agree with replay through 8,192.")
    raw = subprocess.check_output([os.environ.get("NODE", "node"), str(HERE/"turn-check.js")])
    films = json.loads(raw)
    assert len(films) == 2
    for crossed, film in enumerate(films):
        reference_film = list(history(bool(crossed)))
        assert len(film) == len(reference_film)
        for t, (f, row) in enumerate(zip(reference_film, film)):
            assert [list(map(list, f.places)), f.through, f.lamps, f.meetings] == row, (crossed, t)
    print("Both seven-house launches agree through 1,008 on seals, switches, lamps and meetings.")
    check_returns()


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        check(build(folder))
