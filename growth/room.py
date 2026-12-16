"""Open the seams of the growing post. Exact sparse referee, with no outer wall."""

from collections import Counter, defaultdict

from swirl.dido import mean_company
from .post import PORTS, Post

ORIGIN = (0, 0, 0)


class Room:
    """An address is (sheet, slot). Take one lift of each letter at release.

    Local copies own their exits. In 'shared' the sheet is only a record of
    travel and all copies consult the same junction. 'held' allows no swaps.
    Turn off track_first for observers who only need the passing mail.
    """

    def __init__(self, post, rule="local", *, track_first=True):
        if rule not in ("local", "held", "shared"):
            raise ValueError("unknown forwarding rule")
        self.n, self.rule = post.n, rule
        self.base = tuple(post.routes)
        self.xyz = post.xyz
        self.time = 0
        self.mail = {tag: (ORIGIN, i) for i, tag in enumerate(post.letters) if tag}
        self.first = None
        if track_first:
            self.first = {address: (0, tag) for tag, address in self.mail.items()}
        self.edits = {}

    def destination(self, sheet, i, j):
        """Town reached by the short hop from input i to destination j."""
        return tuple(c + (a-b+self.n)//(2*self.n)
                     for c, a, b in zip(sheet, self.xyz[i], self.xyz[j]))

    def step(self):
        arrivals = defaultdict(list)
        moved = {}
        for tag, (sheet, i) in self.mail.items():
            owner = ORIGIN if self.rule == "shared" else sheet
            j = self.edits.get((owner, i), self.base[i])
            new = self.destination(sheet, i, j)
            moved[tag] = new, j
            if self.first is not None:
                self.first.setdefault(moved[tag], (self.time+1, tag))
            if self.rule != "held" and i < PORTS*self.n**3:
                arrivals[owner, i//PORTS].append((i, j))
        for (owner, _), pair in arrivals.items():
            if len(pair) == 2:
                (a, x), (b, y) = pair
                self.edits[owner, a], self.edits[owner, b] = y, x
        self.time += 1
        self.mail = moved

    def cells(self):
        """Assign midpoints to half-open unit cubes in the covering space."""
        return Counter(tuple(self.n*c + a//2 for c, a in zip(sheet, self.xyz[i]))
                       for sheet, i in self.mail.values())

    def row(self):
        if self.first is None:
            raise ValueError("this report requires first arrivals from release")
        counts = self.cells()
        folded = Counter()
        shells = Counter()
        for xyz, count in counts.items():
            folded[tuple(c % self.n for c in xyz)] += count
            r = max(max(c-self.n//2, self.n//2-1-c) for c in xyz)
            shells[r] += count
        return [len(self.first), len(counts), max(counts.values()),
                sum(v*v for v in counts.values()), sum(v*v for v in folded.values()),
                sum(sheet == ORIGIN for sheet, _ in self.mail.values()),
                max(shells)+1]


def opened(n=4, seed=25, warm=0, sigma=1):
    if n < 4 or n%2 or warm < 0:
        raise ValueError("use an even side >= 4 and a nonnegative release knock")
    post = Post(n, seed, sigma=sigma)
    for _ in range(warm):
        post.step()
    return post


def discoveries(post, elapsed):
    """Predict only first arrivals, using the release table alone.

    Each yielded item is (elapsed knock, sheet, slot, tag). Retire a tag
    when the next address has already been visited.
    """
    hops = []
    for i, j in enumerate(post.routes):
        delta = tuple((a-b+post.n)//(2*post.n)
                      for a, b in zip(post.xyz[i], post.xyz[j]))
        hops.append((j, delta))
    new = [(ORIGIN, i, tag) for i, tag in enumerate(post.letters) if tag]
    seen = set()
    for t in range(elapsed+1):
        if not new:
            break
        later = []
        for sheet, i, tag in new:
            if (sheet, i) in seen:
                continue
            seen.add((sheet, i))
            yield t, sheet, i, tag
            j, (x, y, z) = hops[i]
            later.append(((sheet[0]+x, sheet[1]+y, sheet[2]+z), j, tag))
        new = later


def show_room():
    p = opened(4, 4, 64)
    local, held, shared = [Room(p, rule) for rule in ("local", "held", "shared")]
    split = None
    for t in range(97):
        assert local.first == held.first
        if split is None and shared.first != held.first:
            split = t
        if t < 96:
            for room in (local, held, shared):
                room.step()
    print("\nToo much room. Open after 64 knocks, side 4, seed 4.")
    print("  All local and held first arrivals agree for the next 96 knocks.")
    print("  Sharing switches across copies first changes first arrivals at", split)
    print("  Slots visited, cells now, peak, squares, folded squares, home, radius")
    for world in (local, held, shared):
        print(" ", world.rule, *world.row())
    print("  Other letters in a typical letter's cell, local and held",
          *(mean_company(room.cells().values()) for room in (local, held)))


if __name__ == "__main__":
    show_room()
