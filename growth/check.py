"""Optional cross-check of the Python, browser and bulk players. Needs node and rustc."""

import json
import os
import subprocess
from tempfile import TemporaryDirectory

from .laps import follow, three_points
from .post import PORTS, Post
from .room import Room, opened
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
                    for _ in range(96):
                        copy.step()
                    addresses = [[*sheet, i] for _, (sheet, i) in sorted(copy.mail.items())]
                    assert browser["rooms"][j] == [copy.row(), addresses], (sigma, rule)
            assert browser["stamps"] == list(map(list, three_points(sigma)))
            _, misses, horizon, left = follow(post, 16)
            lap = browser["lap"]
            hops = horizon if left else max(misses, default=0)
            assert (lap["remaining"], lap["hops"]) == (left, hops)
            assert lap["loss"] == [misses[i] for i in range(1, hops+1)]
            count += len(rows)
    print(count, "rows match across three players, including every box size.")
    print("All 384 letter addresses match across Python and JS in six open worlds.")


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        check(build(folder))
