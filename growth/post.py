"""Integer referee for the reversible post. A slot is a scheduled arrival.

Slots 24*v..24*v+23 share a junction. Later slots are private delays.
A zero is a vacant slot. Positive integers tag letters for the investigator.
"""

from collections import Counter
from itertools import product

from .launch import crossed

MASK = 2**32 - 1
PORTS = 24
CORNERS = ((0, 0), (1, 0), (1, 1), (0, 1))


def mix(x):
    """Unsigned 32-bit mixer shared with the native run and the viewer."""
    x &= MASK
    x = ((x ^ (x >> 16))*0x7feb352d) & MASK
    x = ((x ^ (x >> 15))*0x846ca68b) & MASK
    return x ^ (x >> 16)


def index(n, x, y, z):
    return (z % n*n + y % n)*n + x % n


def coordinates(n, v):
    return v % n, v//n % n, v//(n*n)


def trading_pairs(routes, letters, junctions, reverse=False):
    """The two occupied entrances, when the local switch has a trade to make."""
    for start in range(0, junctions*PORTS, PORTS):
        hits = [i for i in range(start, start+PORTS)
                if letters[routes[i] if reverse else i]]
        if len(hits) == 2:
            yield hits


def advance(routes, letters, junctions, reverse=False, frozen=False):
    """Simultaneous move. The inverse reads occupancy BEFORE undoing the swaps."""
    if not reverse:
        after = [0]*len(routes)
        for i, j in enumerate(routes):
            after[j] = letters[i]
    switches = 0
    if not frozen:
        for i, j in trading_pairs(routes, letters, junctions, reverse):
            routes[i], routes[j] = routes[j], routes[i]
            switches += 1
    if reverse:
        after = [letters[i] for i in routes]
    return after, switches


class Post:
    """Three square families. Every face carries a loop in each direction."""

    def __init__(self, side=4, seed=25, *, equal=False, frozen=False, sigma=1,
                 weave=False, chain=False):
        if side < 3:
            raise ValueError("a square needs distinct neighbours on the torus")
        if chain and (weave or side % 2):
            raise ValueError("the chain uses an even, square grid")
        equal = equal or chain
        self.n, self.volume, self.frozen = side, side**3, frozen
        self.routes = [0]*(PORTS*self.volume)
        self.letters = [0]*len(self.routes)
        # Double coordinates distinguish sites and waits across a periodic seam.
        self.xyz = [tuple(2*a for a in coordinates(side, i//PORTS))
                    for i in range(len(self.routes))]
        for v in range(self.volume):
            base = coordinates(side, v)
            for plane in range(3):
                face = 3*v + plane
                kind = mix(seed ^ (4*face))
                slow = not equal and kind & 1
                axis = (kind >> 1) & 1
                points = []
                for u, w in CORNERS:
                    p = list(base)
                    p[plane] += u
                    p[(plane+1) % 3] += w
                    if weave and plane == 2:
                        p[1] += w
                    points.append(p)
                for rev in range(2):
                    slots = []
                    direction = 1 - 2*rev
                    for step in range(4):
                        k = (step*direction) % 4
                        p = points[k]
                        slots.append(PORTS*index(side, *p) + 8*plane + 4*rev + k)
                        if slow and (k-rev) % 2 == axis:
                            q = points[(k+direction) % 4]
                            slots.append(len(self.routes))
                            self.routes.append(0)
                            self.letters.append(0)
                            self.xyz.append(tuple((a+b) % (2*side) for a, b in zip(p, q)))
                    for a, b in zip(slots, slots[1:]+slots[:1]):
                        self.routes[a] = b
                    start = mix(seed ^ (4*face+rev+1)) % len(slots)
                    if chain:
                        x, y, z = base
                        if not (plane or rev or z) and x == y < side-1:
                            # Adjacent squares meet at their shared corner.
                            start = 2*(x % 2)
                        elif (x+y+z+start) % 2 == 0:
                            start = (start+1) % 4
                    self.letters[slots[start]] = 2*face+rev+1
        self.switch = self.launch_pair(mix(seed ^ 0xffffffff) % self.volume)
        if crossed(sigma):
            a, b = self.switch
            self.routes[a], self.routes[b] = self.routes[b], self.routes[a]
        self.tick = 0

    def launch_pair(self, first):
        for j in range(self.volume):
            start = (first+j) % self.volume * PORTS
            ports = range(start, start+PORTS)
            a = next((i for i in ports if self.letters[i]), None)
            b = next((i for i in ports if not self.letters[i]), None)
            if a is not None and b is not None:
                return a, b
        raise ValueError("no mixed junction")

    def step(self, reverse=False):
        self.letters, count = advance(self.routes, self.letters, self.volume,
                                      reverse, self.frozen)
        self.tick += -1 if reverse else 1
        return count

    def counts(self):
        bins = [0]*self.volume
        for xyz, tag in zip(self.xyz, self.letters):
            if tag:
                bins[index(self.n, *(x//2 for x in xyz))] += 1
        return bins

    def circuits(self):
        """In order of least slot, with the final return implicit."""
        seen = bytearray(len(self.routes))
        for i in range(len(self.routes)):
            if seen[i]:
                continue
            loop = []
            while not seen[i]:
                seen[i] = 1
                loop.append(i)
                i = self.routes[i]
            yield loop

    def cycles(self):
        """Histogram of periods if all switches are held at this instant."""
        return Counter(map(len, self.circuits()))

    def boxes(self, width):
        """Count the mail at ALL periodic box origins by direct enumeration."""
        if not 1 <= width <= self.n:
            raise ValueError("box width outside the world")
        cells = self.counts()
        offsets = list(product(range(width), repeat=3))
        for x, y, z in product(range(self.n), repeat=3):
            yield sum(cells[index(self.n, x+i, y+j, z+k)] for i, j, k in offsets)

    def box_error(self, width):
        return sum((count-6*width**3)**2 for count in self.boxes(width))

    def digest(self):
        """Portable checksum over full routing and labelled occupancy."""
        total = 2166136261
        for a, b in zip(self.routes, self.letters):
            total = ((total ^ a)*16777619) & MASK
            total = ((total ^ b)*16777619) & MASK
        return f"{total:08x}"
