"""Reproduce the eight-neighbour trials and the hidden listening-edge collision."""

import argparse
from math import prod
from random import Random

from .dido import FlockSetup, excludes_seven, heading_counts, signed_travel
from .flock import partner_law, release, run


CLOSED = FlockSetup()
OPEN = FlockSetup("open")


def collision(machine, direct, sign, tag=False):
    second = "Alice" if direct else "R"
    script = [("R", "Alice"), ("Dido", second)] + [("Dido", "R")] * 7
    return run(OPEN, machine, 9, None, sign=sign, script=script, tag=tag)


def late_crossing(sign):
    # Move R slightly ahead so it remains visible for all 21 straight Dido draws.
    prefix = [("R", "Dido")] + [("Dido", "R")] * 21 + [("Dido", "Alice")]
    return run(CLOSED, "B", 27, None, sign=sign, script=prefix + [("R", "Dido")] * 4)


def show_birds(trials=40, seed=1908):
    print("\nD. The eighth bird")
    histories = [collision("B", False, 1, True), collision("A", False, 1, True),
                 collision("A", True, 1, True)]
    for other in histories[1:]:
        assert histories[0].initial == other.initial
        assert all(a.after == b.after for a, b in zip(histories[0].updates, other.updates))
    print("Open, R copies Alice first. All nine birds match at all nine updates.")
    for draw, update in enumerate(histories[0].updates[:2], 1):
        bird = update.after[update.focal]
        print(f"  draw {draw}: {update.focal} reaches {bird.position} at {bird.speed:g} m/s")
    print("  machine   Dido's first partner     P(script | +)   armed bit")
    for label, trial in zip(("B", "A", "A"), histories):
        print(f"  {label:>3}       {trial.updates[1].partner:>6}             "
              f"{prod(u.probability for u in trial.updates):.6g}       {int(trial.contact_bit)}")

    witness = run(CLOSED, "A", 9, None, sign=1,
                  script=[("Dido", "Alice")] + [("R", "L30")] * 8)
    print("Closed one-step public record:", witness.record())
    print("  excludes B:", excludes_seven(witness.record()),
          "  decoded straight and tilted moves:", heading_counts(witness.record()))
    print("Closed B at three steps, signed z displacement:",
          f"{signed_travel(late_crossing(1).record()):.8f} m")
    all_dido = run(OPEN, "A", 9, None, sign=1, script=[("Dido", "Alice")] * 9)
    print("Open, eight tilted moves exclude B:", excludes_seven(histories[0].record()),
          "  nine tilted moves exclude B:", excludes_seven(all_dido.record()))

    # Each row uses fresh releases. Every width in a row reads the same paths
    # from the same release; deleting interior frames changes no random draws.
    rng = Random(seed)
    widths = (1, 2, 4, 8, 40)
    print(f"\nPositive signed travel since release, {trials} resets per row (seed {seed})")
    print("Cells count first-frame hits / hits at any retained frame through step 40.")
    print("  setup          machine  P(focal response)   " +
          "".join(f"step {m}".rjust(9) for m in widths))
    for label, setup in [
        ("closed d=8", CLOSED), ("closed d=12", FlockSetup("closed", 12)),
        ("closed d=16", FlockSetup("closed", 16)),
        ("rank g=7.9", FlockSetup("rank", 8, 7.9)), ("rank g=8", FlockSetup("rank", 8, 8)),
        ("rank g=8.1", FlockSetup("rank", 8, 8.1)), ("open d=8", OPEN),
    ]:
        for machine in ("A", "B"):
            fixed = partner_law(release(setup, 1), "Dido", machine).get("Alice", 0.)
            first = [0] * len(widths)
            ever = [0] * len(widths)
            for _ in range(trials):
                trial = run(setup, machine, 9 * widths[-1], rng)
                visible = [signed_travel(trial.record(9*j)) > 0 for j in range(1, 41)]
                for i, m in enumerate(widths):
                    first[i] += visible[m-1]
                    ever[i] += any(visible[m-1::m])
            cells = [f"{a}/{b}" for a, b in zip(first, ever)]
            print(f"  {label:<14} {machine:>4} {fixed:17.6f}       " +
                  "".join(f"{cell:>9}" for cell in cells))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=40, help="independent resets per row")
    parser.add_argument("--seed", type=int, default=1908)
    args = parser.parse_args()
    if args.trials < 1:
        parser.error("--trials must be positive")
    show_birds(args.trials, args.seed)
