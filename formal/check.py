"""Replay the Lean library against its generated bindings and the live Python and JS machines."""

import argparse
from collections import Counter
from importlib import import_module
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))


def lake(*args):
    return subprocess.check_output(["lake", "env", "lean", *args], cwd=HERE, text=True)


OUTPUTS = {
    "python": "swirl/slips.py",
    "js": "site/slips.js",
    "receipts": "notes/fourth/receipts.json",
}

# Expected Lean ledger rows by family, before the browser's domain restrictions.
EXPECTED = {"move": 256, "cuts": 592, "meet": 9920, "trace": 6, "note": 2464,
            "paper": 10, "nine": 6, "spare": 14, "carry": 960, "occasion": 16,
            "renew": 4, "hand": 3, "discovery": 3, "receipt": 4, "reader": 30,
            "grip": 24, "room": 288, "side": 1344, "underway": 1304, "mirrors": 30,
            "back": 14, "together": 180}


def generate():
    subprocess.run(["lake", "build"], cwd=HERE, check=True)
    subprocess.run(["lake", "env", "lean", "Audit.lean"], cwd=HERE, check=True)
    files = json.loads(lake("Emit.lean"))
    return {name: files[key].encode("utf-8") for key, name in OUTPUTS.items()}


def replay(ledger):
    counts = compare(ledger)
    if counts != EXPECTED:
        raise ValueError(f"Incomplete replay: {counts}, wanted {EXPECTED}")
    subprocess.run(["node", str(HERE / "check.cjs")], text=True, input=ledger, check=True)
    print("Lean replays checked in Python and JS", dict(counts))


def publish(root, outputs, ledger):
    # Resolve relative imports and file reads against the same proposed tree
    # in both languages. A fresh interpreter also excludes cached Python rules.
    with TemporaryDirectory() as directory:
        stage = Path(directory)
        for name in ("swirl", "notes", "site", "figures"):
            shutil.copytree(root / name, stage / name,
                            ignore=shutil.ignore_patterns("__pycache__", "node_modules", "*.pdf"))
        (stage / "formal").mkdir()
        for name in ("check.py", "check.cjs"):
            shutil.copyfile(root / "formal" / name, stage / "formal" / name)
        for name, data in outputs.items():
            (stage / name).write_bytes(data)
        subprocess.run([sys.executable, "-B", "-c",
                        "from check import replay; import sys; replay(sys.stdin.read())"],
                       cwd=stage / "formal", text=True, input=ledger, check=True)
    for name, data in outputs.items():
        path = root / name
        if not path.exists() or path.read_bytes() != data:
            path.write_bytes(data)
            print(path)


def check_files(root, outputs):
    for name, data in outputs.items():
        path = root / name
        if not path.is_file() or path.read_bytes() != data:
            raise ValueError(f"{name} is missing or stale. Run python3 formal/check.py --write "
                             "then python3 -m swirl.editions write")


def compare(ledger):
    # Import only after selecting the binding tree, including through After you.
    from swirl import after_you, dido, freehand, glider, nine, slips, tables, underway
    from notes.occasion import press, tables as occasion_tables
    from notes.fourth import roam
    from notes.appointment import witness
    from notes.discovery import check as discovery
    live = import_module("notes.two-hands.live")

    def paper_trace(seats, queue):
        paper = freehand.Paper(tuple((n, tuple(g) if g else None) for n, g in seats),
                               tuple(map(tuple, queue)))
        note = False
        for k in range(1, 9):
            result = freehand.call(paper)
            if result is None:
                break
            word, after = result
            contact = any(n == word for n, _ in paper.tables)
            i, lo, hi = 2, 1, 2
            while hi <= word:
                i, lo, hi = i + 1, hi, lo + hi
            note = note or (contact and slips.admits(word, k, lo, hi, i))
            yield (word, contact, after), note
            paper = after

    def step(rule, state):
        if not state.queue:
            return None
        if rule == "glider":
            return glider.call(state)
        seats = {} if state.table is None else {state.table: state.seated}
        slip, *rest = state.queue
        released = tables.arrive(slip, seats, split=rule == "thirteen")
        if len(seats) > 1:
            raise AssertionError("single-table replay produced more than one table")
        address, guest = next(iter(seats.items()), (None, None))
        return sum(slip), glider.Field(address, guest, tuple(rest) + released)

    counts = Counter()
    for line in ledger.splitlines():
        kind, *args = json.loads(line)
        counts[kind] += 1
        if kind == "nine":
            stock, stepped, *expected = args
            d = nine.deal((0, 1), stepped, stock)
            actual = [d.intermediate, d.after_first, d.final, d.successor]
        elif kind == "spare":
            traveller, order, *expected = args
            hand = nine.spend_spare(traveller, order)
            actual = [hand, tuple(nine.listen(hand, 2))]
        elif kind == "paper":
            field, expected = args
            actual = list(paper_trace(*field))
        elif kind == "move":
            pair, *expected = args
            actual = [after_you.move(pair), after_you.join(pair, pair[::-1])]
        elif kind == "underway":
            inputs, _, expected = args
            one, two, visitor, start, seed, lead, helper = map(tuple, inputs)
            stock = underway.START.fire({"start": start})
            stock.update(one=one, two=two, visitor=visitor, seed=seed, lead=lead, helper=helper)
            rest = underway.run(stock)
            ports = (("joined", "leaving") if "joined" in rest else
                     ("a", "b", "passed", "walking", "bridge", "lead", "helper"))
            if set(ports) != set(rest):
                raise AssertionError(f"Unexpected papers after the two meetings: {rest}")
            actual = [rest[port] for port in ports]
        elif kind == "together":
            a, b, i, j, *expected = args
            rest = underway.run({"a": tuple(a), "b": tuple(b)}, underway.paths(i, j))
            if set(rest) != {"leaving"}:
                raise AssertionError(f"Unexpected papers after joining: {rest}")
            actual = [rest["leaving"], slips.move(rest["leaving"])]
        elif kind == "back":
            k, rev, *expected = args
            stock = underway.START.fire({"start": (7, 2)})
            stock.update(one=(k-4, 1), two=(k-1, 1), visitor=(k, 3) if rev else (3, k),
                         seed=(1, 2), lead=(1, 2), helper=(1, 2))
            rest = underway.run(stock, underway.WITH_RETURN)
            if set(rest) != {"resident", "seat"}:
                raise AssertionError(f"Unexpected papers after return: {rest}")
            actual = [rest["resident"], rest["seat"]]
        elif kind == "mirrors":
            joint, worker, *expected = args
            j, t = tuple(joint), tuple(worker)
            out = underway.CHECKED_CROSS.fire({"joined": j, "leaving": t})
            actual = [dido.same_reflection(j, t),
                      None if out is None else ((out["resident"], None), out["leaving"])]
        elif kind in ("room", "side"):
            places, visitor, *expected = args
            p = tuple(tuple(s) if s else None for s in places)
            offer = dido.room_offer if kind == "room" else dido.side_offer
            actual = [offer(p, tuple(visitor)), dido.room_across(p)]
        elif kind == "grip":
            keep, inputs, expected = args
            fitting = dido.Grip(keep=keep)
            actual = []
            for paper in inputs:
                delivery = fitting.move(tuple(paper))
                actual.append(((fitting.phase, fitting.mark, fitting.pin), delivery))
        elif kind == "carry":
            home, away, crossed, *expected = args
            sent = slips.move(away)
            delivery = slips.join(home, sent[::-1] if crossed else sent)
            calls = (sum(away), *nine.listen(delivery, 2))
            answer = dido.returned_reversed(calls, matched=home == away)
            actual = [delivery, calls if len(calls) == 3 else None, answer]
        elif kind == "receipt":
            right, joint, *expected = args
            hand = live.prepare(joint, live.TAGS[right])
            actual = [hand.slip]
            for _ in range(2):
                waiting = live.produce(hand)
                if waiting.slip is not None or live.produce(waiting) is not None:
                    raise AssertionError("Unspent receipt released its slip")
                bit, hand = live.contact(waiting)
                actual.extend((bit, hand.slip))
                if live.contact(hand) is not None:
                    raise AssertionError("Spent receipt still available")
        elif kind == "reader":
            marks, *expected = args
            memory = (0, 0, None)
            for mark in marks:
                memory, survivors = dido.four_marks(memory, mark)
            actual = [memory, survivors]
        elif kind == "discovery":
            opening, *expected = args
            offer = tuple(opening)
            probe, choices = discovery.READERS[0]
            paid = discovery.attach(offer, choices[probe(offer)])
            if paid != discovery.later(offer):
                raise AssertionError("The two placements of Q disagree.")
            *answers, verdict = discovery.read_twice(offer)
            actual = [paid.ready, next(iter(paid.reserve), None), paid.returned, answers, verdict]
        elif kind == "hand":
            name, *expected = args
            field, slip = witness.parcel(name)
            cards = []
            actual = [field, slip, cards]
            held = False
            for _ in range(24):
                slip, held, report = witness.listen(slip, held)
                cards.append((held, report))
        elif kind == "renew":
            opening, expected = args
            hand = roam.Traveller(tuple(opening))
            actual = []
            for _ in range(53):
                hand, _ = hand.step()
                actual.append((hand.offered, hand.memory == 'turned'))
        elif kind == "occasion":
            a, b, *expected = args
            left, right = tuple(a), tuple(b)
            road, x, y, _, _ = press.survey(left, right)
            held = press.survey(left, right, press.HELD, press.OLD_PORTS)[0]
            # Take one example path. The table survey checks all enabled orders.
            cut = occasion_tables.opening(left, right)
            while cut.outlet is None:
                cut = next(occasion_tables.children(cut))
            actual = [x, y, occasion_tables.listen(cut).heard, held, road]
        elif kind == "cuts":
            e, y, *expected = args
            actual = [slips.admissible(e, y), slips.thirteenGate(e, y),
                      slips.thirteenPieces(e, y), slips.gliderPieces(e, y)]
        elif kind == "meet":
            e, first, slip, expected = args
            state = glider.Field(e, tuple(first), (tuple(slip),))
            actual = [step(rule, state)[1] for rule in ("uncut", "thirteen", "glider")]
        elif kind == "trace":
            rule, turned, expected = args
            state = glider.opening(turned)
            actual = []
            for _ in range(8):
                result = step(rule, state)
                if result is None:
                    break
                word, state = result
                actual.append((word, state))
        elif kind == "note":
            word, k, i, expected = args
            actual = slips.admits(word, k, 13, 21, i)
        else:
            raise ValueError(kind)
        if json.dumps(actual) != json.dumps(expected):
            raise AssertionError(f"Lean issued {line}, Python produced {actual}")
    return counts


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--write", action="store_true",
                         help="replay before replacing the Python and JS bindings and receipts.json")
    options.add_argument("--coverage", action="store_true", help="list required Lean row counts offline")
    args = parser.parse_args(argv)
    if args.coverage:
        for name, number in EXPECTED.items():
            print(f"{name:12} {number:6,}")
        return 0
    try:
        for tool in ("lake", "node"):
            if not shutil.which(tool):
                raise ValueError(f"missing {tool} on PATH. See formal/README.md")
        outputs = generate()
        if not args.write:
            check_files(ROOT, outputs)
        ledger = lake("--run", "Replay.lean")
        if args.write:
            publish(ROOT, outputs, ledger)
            print("Now run python3 -m swirl.editions write")
        else:
            replay(ledger)
    except (OSError, ValueError, AssertionError, subprocess.CalledProcessError) as error:
        print(f"{parser.prog}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
