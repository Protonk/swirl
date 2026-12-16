"""Two billion-hop controls for the closed post. Run with python3 -m growth.endurance."""

import argparse
from copy import deepcopy
import csv
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory, TemporaryFile
from time import perf_counter

from .post import Post
from .survey import HERE, build, command, compare_state, read_state


EQUAL_KNOCKS = 2_604_200
MIXED_KNOCKS = 5_087


def equal_answer(knocks):
    """Check a whole period before using it. Only routes and tags enter a step."""
    initial = Post(4, 25, equal=True)
    p = deepcopy(initial)
    answer = initial
    for t in range(1, 49):
        p.step()
        if t == knocks % 48:
            answer = deepcopy(p)
        if (p.routes == initial.routes and p.letters == initial.letters) != (t == 48):
            raise AssertionError(f"expected first labelled return at 48, check knock {t}")
    return answer


def inventory(exits, tags, letters):
    """Check every destination and every seal once, including all private waits."""
    if len(exits) != len(tags):
        raise AssertionError("different numbers of exits and slots")
    for name, values, size in (("exit", exits, len(exits)), ("tag", tags, letters + 1)):
        seen = bytearray(size)
        if name == "tag":
            seen[0] = 1  # Vacancies can repeat.
        for i, value in enumerate(values):
            if name == "tag" and value == 0:
                continue
            if not 0 <= value < size or seen[value]:
                raise AssertionError(f"invalid or repeated {name} {value} at slot {i}")
            seen[value] = 1
        if 0 in seen:
            raise AssertionError(f"missing {name} {seen.index(0)}")


def measure(cmd):
    """Time just this native child, excluding compilation and the Python referee."""
    peak = None
    with TemporaryFile(mode="w+") as log:
        start = perf_counter()
        with subprocess.Popen(cmd, stdout=log) as child:
            # RUSAGE_CHILDREN would include the compiler and previous trials.
            if hasattr(os, "wait4") and hasattr(os, "waitstatus_to_exitcode"):
                _, status, usage = os.wait4(child.pid, 0)
                child.returncode = os.waitstatus_to_exitcode(status)
                if sys.platform in ("linux", "darwin"):
                    peak = usage.ru_maxrss * (1024 if sys.platform == "linux" else 1)
            else:
                child.wait()
        elapsed = perf_counter() - start
        if child.returncode:
            raise subprocess.CalledProcessError(child.returncode, cmd)
        log.seek(0)
        rows = {int(row["tick"]): row for row in csv.DictReader(log) if row["width"] == "1"}
    return rows, elapsed, peak


def trial(exe, mode, browser=False):
    if mode == "equal":
        side, knocks, stride = 4, EQUAL_KNOCKS, EQUAL_KNOCKS
    else:
        side, knocks, stride = 32, MIXED_KNOCKS, 2048
    letters = 6 * side**3
    with TemporaryDirectory() as folder:
        path = Path(folder) / "final.bin"
        cmd = command(exe, side, 25, knocks, stride, mode, rewind=True, state=path)
        rows, elapsed, peak = measure(cmd)
        if set(rows) != set(range(0, knocks, stride)) | {knocks}:
            raise AssertionError(f"unexpected report dates {list(rows)}")
        slots = int(rows[knocks]["slots"])
        exits, tags = read_state(path, slots)
        if browser:
            subprocess.run([os.environ.get("NODE", "node"), str(HERE / "endurance.js"),
                            str(side), "25", str(knocks), mode, str(path)], check=True)
    inventory(exits, tags, letters)
    if mode == "equal":
        compare_state("equal", equal_answer(knocks), exits, tags)
        result = "every exit and tag matches the 48-knock calculation"
    else:
        with (HERE / "observations.csv").open() as data:
            record, = (r for r in csv.DictReader(data)
                       if (r["side"], r["seed"], r["post"], r["sigma"]) == ("32", "25", "mixed", "1"))
        if rows[2048]["digest"] != record["digest2048"] or slots != int(record["slots"]):
            raise AssertionError("the mixed post disagrees with the stored survey")
        result = "survey checksum at 2048 and final inventory agree"
    hops = letters * knocks
    print(f"{mode}: {letters:,} letters × {knocks:,} knocks = {hops:,} forward hops")
    print(f"  {result}, exact rewind passed")
    print(f"  {elapsed:.3f} s including reports, snapshot and rewind, "
          f"{2*hops/elapsed/1e6:.2f} million hops/s in both directions combined")
    print(f"  {16*slots:,} bytes in four slot arrays, {8*slots:,} more for rewind")
    if peak is not None:
        print(f"  {peak:,} bytes peak resident memory in the native process")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", nargs="?", choices=("equal", "mixed", "both"), default="both")
    parser.add_argument("--browser", action="store_true",
                        help="also replay every forward knock in Node and compare the final state")
    args = parser.parse_args()
    with TemporaryDirectory() as folder:
        exe = build(folder)
        for mode in (("equal", "mixed") if args.mode == "both" else (args.mode,)):
            trial(exe, mode, args.browser)


if __name__ == "__main__":
    main()
