"""Prediction. A grip set at 55 may hand on the means of saying 89
even if the original caller has gone. A stranger will break the
single contact. Try keeping the centre against the very same slip.

Run python3 -m notes.reflection.replay from the repository root.
The bench owns identity, order of access, bypasses and scoring.
"""

from swirl import dido, slips


class Bench:
    """One fitting shared by the workers. Names stay on this side."""

    def __init__(self, *, keep, **workers):
        self.workers = workers
        self.grip = dido.Grip(keep=keep)
        self.receiver = None

    def join(self, worker, incoming):
        if worker == incoming:
            raise ValueError("A join spends two occurrences.")
        self.workers[worker] = slips.join(self.workers[worker], self.workers.pop(incoming))

    def walk(self, worker, *, bypass=False):
        paper = self.workers[worker]
        if bypass:
            after = slips.move(paper)
            if after is None:
                return None
            owner = "worker"
        else:
            result = self.grip.move(paper)
            if result is None:
                return None
            owner, after = result
        if owner == "worker":
            self.workers[worker] = after
        else:
            assert self.receiver is None
            del self.workers[worker]
            self.receiver = after
        return sum(paper)

    def continue_work(self):
        """Only the paper in hand. No access to settings or earlier calls."""
        paper = self.receiver
        if paper is None:
            return None
        after = slips.move(paper)
        if after is None:
            return None
        self.receiver = after
        return sum(paper)


def same_line(*, skipped, keep):
    if skipped:
        bench = Bench(keep=keep, alice=(8, 5))
        bench.walk("alice")
        bench.walk("alice", bypass=True)
    else:
        bench = Bench(keep=keep, alice=(5, 8), visitor=(8, 5))
        bench.walk("alice")
        bench.join("alice", "visitor")
    bench.walk("alice")
    bench.walk("alice")
    return bench


def open_road(*, keep):
    # Four different slips. The first two continue on their own way.
    bench = Bench(keep=keep, first=(5, 8), second=(10, 24),
                  near=(22, 33), other=(34, 21))
    for name in ("first", "second", "near", "other"):
        bench.walk(name)
    return bench


def show_reflection():
    print("What can a mirror hand on?")
    for keep in (False, True):
        for name, bench in (
            ("join", same_line(skipped=False, keep=keep)),
            ("unheard 21", same_line(skipped=True, keep=keep)),
            ("open road", open_road(keep=keep)),
        ):
            passed = bench.receiver
            word = bench.continue_work()
            print("  ", "55 and 34" if keep else "55 alone", name,
                  "passed", passed, "next call", word)
            assert word == (88 if name == "open road" and not keep else 89)


if __name__ == "__main__":
    show_reflection()
