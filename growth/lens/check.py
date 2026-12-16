"""Run with python3 -m growth.lens.check ../toromi after building Toromi."""

import os
from pathlib import Path
from shutil import copyfile
from subprocess import run
from tempfile import TemporaryDirectory

from .passages import CALIBRATE, PERIOD, checkpoint, run as listen, table
from ..packets import packet_blocks

HERE = Path(__file__).resolve().parent


def write_tape(folder, readings):
    # Only observations cross this boundary. Each client makes its own
    # rotations, choices of next answer, and collision test.
    pairs = [f"({lag}, {str(bit).lower()})" for lag, bit in readings]
    (folder/"Tape.lean").write_text("def tape : List (Nat × Bool) :=\n  [" +
                                    ", ".join(pairs) + "]\n", encoding="utf8")
    (folder/"Tape.v").write_text("From Stdlib Require Import List.\nImport ListNotations.\n"
                                 "Definition tape : list (nat * bool) :=\n  [" +
                                 "; ".join(pairs) + "].\n", encoding="utf8")


def check(toromi):
    _, blocks = packet_blocks()
    right = blocks[1]
    assert right.period == PERIOD and right.shift == 8
    assert all(right.permutation[k] == k for k in (359, 277))
    readings = table(listen(checkpoint(), CALIBRATE+PERIOD))
    print("From the post, in the order 277 receives the reports", readings, flush=True)
    formal = toromi/"formal"
    paths = [formal/".lake/build/lib/lean"]
    paths.extend(sorted((formal/".lake/packages").glob("*/.lake/build/lib/lean")))
    if not all((paths[0]/"Toromi"/(name+".olean")).exists()
               for name in ("Records", "NextHandoff")):
        raise SystemExit("Build the Toromi library first. See growth/lens/README.md")
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, [folder]+paths)))
        copyfile(formal/"lean-toolchain", folder/"lean-toolchain")
        copyfile(toromi/"rocq/Toromi/Records.v", folder/"Records.v")
        for file in ("Focus.lean", "Focus.v", "Last.lean", "Relay.lean", "Flow.lean", "Ticks.lean"):
            copyfile(HERE/file, folder/file)
        write_tape(folder, readings)

        def lean(module, *, export=False):
            out = ["-o", module+".olean"] if export else []
            run(["lean", "-DwarningAsError=true", *out, module+".lean"],
                cwd=folder, env=env, check=True)

        lean("Tape", export=True)
        lean("Focus")
        for file in ("Records.v", "Tape.v", "Focus.v"):
            run(["rocq", "compile", "-Q", ".", "Toromi", file], cwd=folder, check=True)
        lean("Last")
        lean("Relay")
        lean("Flow", export=True)
        lean("Ticks")


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("toromi", type=Path)
    check(parser.parse_args().toromi.resolve())
