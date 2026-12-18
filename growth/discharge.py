"""The other lightning rod. Exact local arithmetic. See DISCHARGE.md.

Six incoming and six outgoing envelopes, in the same cyclic order.
A one records a disagreement. Zeroes take the same roads.
"""

from functools import lru_cache

from swirl.tabanrng import answers, witness


SIDE = 401
CENTRE = SIDE*SIDE//2
DIRECTIONS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
STEPS = 180
LAST = 221
BELT = 512
MOUNTINGS = 256
WEIGHT = tuple(bin(n).count("1") for n in range(64))
# Six-bit sectors on Eve's 3/2 walk. The fraction earns every sector we use.
STRIDE = witness(answers(), through=(SIDE*SIDE + MOUNTINGS)*64)


def opening(site, offset):
    return ((site + 1 + offset)*64*STRIDE.numerator // STRIDE.denominator) % 64


def rotate(word, direction):
    s = direction % 6
    return ((word << s) | (word >> (6-s))) & 63


def gate(ink, mail, live=True, undo=False):
    """Reversible on all 4096 pairs, including simultaneous arrivals."""
    if undo and live:
        ink ^= mail
    odd = {1: ink, 5: 63 ^ ink}.get(WEIGHT[ink], 0)
    if odd:
        turn = 1 if ink == odd else -1
        if undo:
            mail = rotate(mail, -turn)
        if mail & odd:
            mail ^= rotate(odd, -turn)
        if not undo:
            mail = rotate(mail, turn)
    if live and not undo:
        ink ^= mail
    return ink, mail


@lru_cache(maxsize=200000)
def neighbour(site, heading):
    row, col = divmod(site, SIDE)
    x, y = DIRECTIONS[heading]
    return (row+y) % SIDE * SIDE + (col+x) % SIDE


def send(words, undo=False):
    """The inverse permutation takes each occupied lane back one house."""
    out = {}
    for site, word in words.items():
        while word:
            one = word & -word
            target = neighbour(site, (one.bit_length()-1 + 3*undo) % 6)
            out[target] = out.get(target, 0) | one
            word ^= one
    return out


def toggle(words, site, mask):
    value = words.get(site, 0) ^ mask
    if value:
        words[site] = value
    else:
        words.pop(site, None)


def difference(*frames):
    out = {}
    for words in frames:
        for site, word in words.items():
            toggle(out, site, word)
    return out


class Ink:
    """Sparse implementation of the complete post. No launch is injected mid-run.

    Each of 512 seats on a circular feeder carries one six-bit word. The
    current seat adds its word at the centre without losing it. The belt is
    part of the opening. The investigator sets the comparison window.
    """

    def __init__(self, offset=0, calls=(0,), live=True):
        if not 0 <= offset < MOUNTINGS:
            raise ValueError("unknown mounting")
        self.offset = offset
        self.live = live
        self.belt = [0]*BELT
        for t in calls:
            if not 0 <= t < BELT:
                raise ValueError("outside the belt")
            self.belt[t] ^= 1
        self.head = 0
        self.ink = {}
        self.mail = {}

    def _houses(self, words, undo=False):
        outgoing = {}
        for site, word in words.items():
            initial = opening(site, self.offset)
            after, sent = gate(self.ink.get(site, initial), word, self.live, undo)
            if after == initial:
                self.ink.pop(site, None)
            else:
                self.ink[site] = after
            outgoing[site] = sent
        return outgoing

    def step(self, undo=False):
        """Return the departures, indexed by the house that sent them."""
        if undo:
            self.head = (self.head-1) % BELT
            sent = send(self.mail, undo=True)
            self.mail = self._houses(sent, undo=True)
            toggle(self.mail, CENTRE, self.belt[self.head])
        else:
            toggle(self.mail, CENTRE, self.belt[self.head])
            sent = self._houses(self.mail)
            self.mail = send(sent)
            self.head = (self.head+1) % BELT
        return sent


def film(offset=0, calls=(0,), live=True, steps=STEPS):
    post = Ink(offset, calls, live)
    return [post.step() for _ in range(steps)]


def count(frame):
    return sum(WEIGHT[mask] for mask in frame.values())


def exposures(offset, delay, live=True, steps=STEPS):
    """Blue is the first call alone. Gold measures the effect of the second."""
    first = film(offset, (0,), live, steps)
    both = film(offset, (0, delay), live, steps)
    for t, (a, ab) in enumerate(zip(first, both)):
        effect = difference(a, ab)
        yield a, effect, difference(effect, first[t-delay] if t >= delay else {})


def audit(offset, delay, live=True, steps=STEPS):
    totals = [0, 0, 0]
    first = None
    for t, row in enumerate(exposures(offset, delay, live, steps)):
        for i, layer in enumerate(row):
            totals[i] += count(layer)
        if first is None and row[2]:
            first = t
    return first, tuple(totals)


# The witness is a finite comparison selected after inspecting the runs.
# Frame 0 includes the first service. All three addresses are relative to it.
A = CENTRE - 59 + 44*SIDE
B = CENTRE + 4 - 37*SIDE
OTHER = CENTRE + 6 - 39*SIDE


def mounted(delay, altered=False, flip_a=False):
    post = Ink(77, (0, delay) if delay else (0,))
    if altered:
        post.ink[OTHER] = opening(OTHER, 77) ^ 4
    if flip_a:
        post.ink[A] = opening(A, 77) ^ 8
    return post


def record(delay, altered=False, steps=STEPS, flip_a=False):
    """We read the existing mark at A. Only the investigator audits B's past."""
    post = mounted(delay, altered, flip_a)
    met = False
    for _ in range(steps):
        a = post.mail.get(A, 0)
        b = post.mail.get(B, 0)
        met |= WEIGHT[b] >= 2
        sent = post.step()
        ink = post.ink.get(A, opening(A, 77))
        yield (a, sent.get(A, 0), ink), b, not (ink & 8), met


def mistakes(records, t):
    return [d for d, rows in enumerate(records) if rows[t][2] != rows[t][3]]


def census(steps=STEPS):
    # A second call beyond the film agrees throughout with no second call.
    return [list(record(d, steps=steps)) for d in range(steps)]


def first_departure(delay, steps=LAST+1):
    """First outgoing difference anywhere after flipping the mark we read."""
    before, after = mounted(delay), mounted(delay, flip_a=True)
    for t in range(steps):
        f, g = before.step(), after.step()
        if f != g:
            return t, f[A], g[A]
    return None


def show_discharge():
    print("\nThe other lightning rod   mark at A, meeting at B")
    records = census()
    print("  one call, or one more on any of the 511 remaining seats")
    for t in (146, 147, 148):
        print(f"  {t}   errors at delays {mistakes(records, t)}")
    other = list(record(16, altered=True, steps=148))
    print("  changed door   all A receipts agree",
          all(x[0] == y[0] for x, y in zip(records[16], other)))
    print("  incoming words at B on 147", records[16][147][1], other[147][1])
    print("  change A instead   first unequal service and outgoing words", first_departure(16))
    for live in (False, True):
        first, counts = audit(77, 16, live)
        print("  live" if live else "  held", "first interaction", first,
              "first, second effect, interaction", *counts)


if __name__ == "__main__":
    show_discharge()
