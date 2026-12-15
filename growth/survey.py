"""Reproduce the multiscale comparison without installing any packages."""

import csv
from pathlib import Path
from statistics import mean
import subprocess
import sys
from tempfile import TemporaryDirectory

from .launch import crossed

HERE = Path(__file__).resolve().parent
SEEDS = [(25 + i*0x9e3779b9) & 0xffffffff for i in range(12)]


def build(folder):
    exe = Path(folder)/"post"
    subprocess.run(["rustc", "-O", "--edition=2021", str(HERE/"native.rs"), "-o", str(exe)],
                   check=True)
    return exe


def run(exe, n, seed, ticks, stride, mode="mixed", sigma=1, rewind=False):
    cmd = [str(exe), str(n), str(seed), str(ticks), str(stride), mode,
           "crossed" if crossed(sigma) else "straight"]
    if rewind:
        cmd.append("rewind")
    return list(csv.DictReader(subprocess.check_output(cmd, text=True).splitlines()))


def study(exe, output):
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["side", "seed", "post", "sigma", "digest2048", "slots", "mean_longest_pct",
                     "peak_cell", "F1", "F2", "F4", "F8", "F16"])
    for n in (16, 32):
        trials = [("mixed", 1), ("frozen", 1)]
        if n == 16:
            trials += [("mixed", -1), ("equal", 1), ("weave", 1), ("frozen-weave", 1)]
        for seed in SEEDS[:12 if n == 16 else 3]:
            for mode, sigma in trials:
                # Sample the last 512 knocks in steps coprime to 4 and 6.
                rows = run(exe, n, seed, 2048, 31, mode, sigma)
                last = [row for row in rows if 1536 <= int(row["tick"]) < 2048]
                cells = [row for row in last if row["width"] == "1"]
                slots = int(cells[0]["slots"])
                means = [mean(int(row["ssd"]) for row in last if int(row["width"]) == w)
                         / (n**3*6*w**3) for w in (1, 2, 4, 8, 16) if w < n]
                writer.writerow([n, seed, mode, sigma, rows[-1]["digest"], slots,
                                 "%.6f" % (100*mean(int(row["longest"]) for row in cells)/slots),
                                 max(int(row["peak"]) for row in cells),
                                 *("%.7f" % x for x in means), *([""] if n == 16 else [])])
                output.flush()


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        study(build(folder), sys.stdout)
