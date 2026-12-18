"""Optional cross-check of the Python, browser and bulk players. Needs node and rustc."""

import hashlib
import json
import os
import subprocess
from itertools import islice, product
from pathlib import Path
from tempfile import TemporaryDirectory

from . import any_one, callers, clearance, discharge, reunion
from .exposures import NEAR, census as exposure_census, controls, fresh, listen, tape, windows
from .laps import follow, three_points
from .packets import packet_blocks
from .post import PORTS, Post
from .returns import DIDO, MOVED, Ledger, appointments, pennies
from .room import Room, opened
from .tapes import census, record, strip
from .turn import history
from .survey import HERE, build, compare_state, read_state, run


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


def check_exposures(browser, blocks):
    local = fresh(blocks)
    near, held = controls(local)
    for rule, rows in (("local", local), ("held", held)):
        assert browser[rule]["penny"] == [reunion.scores(rows, m) for m in reunion.MODES]
        for d in range(4):
            bins, flashes, missed, wrong = exposure_census(rows, d)
            assert browser[rule]["scores"][d] == dict(
                bins=[bins[a, b] for a in (0, 1) for b in (0, 1)],
                flashes=flashes, missed=missed, wrong=wrong)
        if rule == "local":
            rows[NEAR] = near
        trials = browser[rule]["trials"]
        assert {tuple(p) for p, _, _ in trials} == rows.keys()
        for xyz, good, clocks in trials:
            hits = rows[tuple(xyz)]
            assert good == [s for s, bit in enumerate(windows(tape(hits))) if bit]
            for phase in range(4):
                reports = list(listen(tape(hits), phase))
                for who in ("Alice", "Dido"):
                    assert clocks[phase][who.lower()] == [
                        r.date for r in reports if r.observer == who and r.bit]
    print("Six-knock windows and flash dates agree across both strips, plus the nearby miss.")
    check_reunion(browser)


def check_reunion(browser):
    sky = reunion.observe()
    assert browser["sky"] == [[list(p), reunion.qualifying(sky[p])] for p in sorted(sky)]
    records = {m: reunion.reports(sky, m) for m in reunion.MODES}
    records["exchange"] = reunion.reports(sky, exchange=True)
    assert len(browser["plates"]) == 96
    for name, wait, dial, bits, timed, n, audit, expected in browser["plates"]:
        mode = "apart" if name == "exchange" else name
        pairs = reunion.pairs(records[name], mode, wait)
        assert n == sum(pairs.values())
        assert audit == list(reunion.audit(pairs, dial, bits, mode, wait, timed))
        digest = hashlib.sha256()
        for a, d in reunion.calendar(mode, wait):
            x, y = reunion.pixel((a, d), dial, bits)
            sent = reunion.dispatched((a, d), mode) if timed else 0
            digest.update(f"{a},{d},{x},{y},{sent}\n".encode())
        assert digest.hexdigest() == expected, (name, wait, dial, bits)
    print("All complete junctions agree. Browser and interval cells match on 96 trials.")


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


def check_callers():
    """Compare every available action, successor and lamp on the two roads."""
    split = callers.opening(callers.photographs(), 65)
    records = []
    for marks in ((), callers.seats(split)):
        seen = set()
        todo = [split]
        while todo:
            state = todo.pop()
            if state in seen:
                continue
            seen.add(state)
            choices = {}
            for event in callers.moves(state, marks):
                after = callers.act(state, event)
                todo.append(after)
                key = '+' if event == callers.PAIR else 'AB'[event[0][0]]+str(event[0][1])
                choices[key] = after
            records.append((bool(marks), state, state.occupied(), choices))
    subprocess.run([os.environ.get("NODE", "node"), str(HERE/"callers-check.js")],
                   input=json.dumps(records), text=True, check=True)


def check_any_one():
    """Run the standalone page's arithmetic without the browser interface."""
    page = (HERE/"any-one.html").read_text()
    engine = page.split('<script id="post">', 1)[1].split("</script>", 1)[0]
    report = """
    console.log(JSON.stringify([
      [replay(0,'ABC'), replay(2,'ACB'), replay(1,'ABC'), replay(1,'ACB'),
       replay(0,'ABC',true), replay(2,'ACB',true), replay(1,'ACB',true)],
      original.frames, openings.map(t => [t, survivors(t),
        Array.from({length:9}, (_, j) => alternative(t,j))])
    ]));
    """
    runs, frames, panels = json.loads(subprocess.check_output(
        [os.environ.get("NODE", "node")], input=engine + report, text=True))
    for run, blanks, full in zip(runs, (0, 2, 1, 1, 0, 2, 1), (False,)*4 + (True,)*3):
        post = (any_one.full_road if full else any_one.empty_road)(blanks)
        assert len(run["frames"]) == (7 if full else 343)
        for n, state in enumerate(run["frames"]):
            assert state == dict(sw=post.switches, ink=post.doors, cw=post.cw, ccw=post.ccw)
            if n+1 < len(run["frames"]):
                i = "ABC".index(run["order"][n % 3])
                before, mail, out, after = any_one.receipt(post, i)
                assert run["records"][i][n//3] == ["".join(before), mail, out, "".join(after)]
                assert run["waiting"][i][n//3] == bool(post.cw[i-1] or post.ccw[i])
    assert frames == any_one.film()
    same, reflected = any_one.matches(frames)
    assert [p[0] for p in panels] == [0, 484, 1186]
    for t, survivors, alternatives in panels:
        counts = list(any_one.dated_counts(frames[t]))
        assert survivors == counts + [2]*(32-len(counts))
        assert len(alternatives) == 9
        for s, other in zip(any_one.alternatives(frames[t]), alternatives):
            assert other["frames"] == any_one.film(s)
            assert other["net"] == any_one.traffic(other["frames"]).per_road
            assert other.get("date") == same.get(s, reflected.get(s))
            assert other["reflected"] == (s in reflected)
    print("Seven queue replays, 512 signings at three dates and 27 complete alternative films agree.")


def check_clearance():
    """Every installation from the two browser launches, including delayed offers."""
    records, cameras = [], []
    for mask in range(512):
        req = {i for i in range(9) if mask & (1 << i)}
        seen = set()
        todo = [clearance.joined(e) for e in ('111', '101')]
        while todo:
            s = todo.pop()
            if s in seen:
                continue
            seen.add(s)
            choices = {}
            for event in clearance.moves(s, req):
                t = clearance.act(s, event)
                todo.append(t)
                key = ('+' if event[0] == 'offer' else '') + str(event[1])
                choices[key] = [t.bits, sum(1 << i for i in t.offers)]
            records.append([s.bits, mask, sum(1 << i for i in s.offers), choices,
                            clearance.budget(s.bits, req)])
    for d, sharp in product((3, 4, 10, 20), (False, True)):
        for side, order in enumerate(clearance.shutter(d, sharp)):
            rows = tuple(clearance.film(clearance.joined('1'*d), order))
            cameras.append([d, sharp, side, order, rows,
                            [clearance.journal(rows, i) for i in range(3*d)]])
    subprocess.run([os.environ.get("NODE", "node"), str(HERE/"clearance-check.js")],
                   input=json.dumps([records, cameras]), text=True, check=True)


def check_observers(browser, sigma):
    assert browser["stamps"] == list(map(list, three_points(sigma)))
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
        check_exposures(browser["exposures"], blocks)


def check_discharge():
    d = discharge
    rules = [d.gate(ink, mail)[1] for ink in range(64) for mail in range(64)]
    marks = [d.opening(v, 0) for v in range(d.SIDE**2 + d.MOUNTINGS)]
    films = []
    for k, gap, live in ((77, 16, True), (77, 16, False), (0, 1, True), (255, 64, True)):
        frames = {key: [] for key in ("blue", "gold", "residual")}
        for row in d.exposures(k, gap, live):
            for key, layer in zip(frames, row):
                frames[key].append(sorted(site*64 + mask for site, mask in layer.items()))
        films.append(dict(k=k, d=gap, live=live, frames=frames))
    records = d.census(d.LAST + 1)
    assert [t for t in range(d.LAST + 1) if not d.mistakes(records, t)
            and len({r[t][3] for r in records}) > 1] == [147]
    rows = [[[*a, b, read, met] for a, b, read, met in r] for r in records]
    data = dict(rules=rules, marks=marks, films=films, rows=rows)
    subprocess.run([os.environ.get("NODE", "node"), str(HERE/"rod"/"check.js")],
                   input=json.dumps(data), text=True, check=True)
    print("Four discharge films and every distinct belt prefix through 221 agree with JS.")


def check_post(exe, side, mode, seed, sigma):
    args = (side, seed, 29, 4, mode, sigma)
    post, rows, fifth = reference(*args)
    with TemporaryDirectory() as folder:
        path = Path(folder)/"post.bin"
        bulk = run(exe, *args, rewind=True, state=path)
        native = read_state(path, len(post.routes))
    command = [os.environ.get("NODE", "node"), str(HERE/"check.js"), *map(str, args)]
    browser = json.loads(subprocess.check_output(command, text=True))
    compare_state((args, "Rust"), post, *native)
    compare_state((args, "JS"), post, browser["state"]["exits"], browser["state"]["tags"])
    assert rows == [list(row.values()) for row in bulk] == browser["rows"], args
    assert browser["fifth"] == fifth, args
    if side == 4 and mode == "mixed" and seed == 25:
        check_observers(browser, sigma)
    _, misses, horizon, left = follow(post, 16)
    lap = browser["lap"]
    hops = horizon if left else max(misses, default=0)
    assert (lap["remaining"], lap["hops"]) == (left, hops)
    assert lap["loss"] == [misses[i] for i in range(1, hops+1)]
    return len(rows), (post.routes, post.letters)


def check(exe):
    modes = ("mixed", "frozen", "equal", "frozen-equal", "weave", "frozen-weave", "chain")
    count = states = 0
    for side, mode, seed in product((3, 4), modes, (25, 0xffffffff)):
        if side % 2 and mode == "chain":
            continue
        a, straight = check_post(exe, side, mode, seed, 1)
        b, crossed = check_post(exe, side, mode, seed, -1)
        # Distinct launches under the same reversible rule cannot merge.
        assert straight != crossed, (side, mode, seed)
        count += a+b
        states += 2
    print(count, "rows match across three players, including every box size.")
    print("Every exit and tagged slot agrees at the final knock in", states, "runs.")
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
    check_callers()
    check_clearance()
    check_any_one()
    check_discharge()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("growth.check needs assertions enabled")
    with TemporaryDirectory() as folder:
        check(build(folder))
