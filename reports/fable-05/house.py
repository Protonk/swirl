"""Listen from one local signal to the next. Run from the Swirl root."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from growth.guests import Guests, locations
from growth.house import mask
from growth.post import PORTS
from growth.turn import PERIOD, Pond
from swirl.dido import house_signal


class Signs:
    """Each variable is a sign times a free sign shared by its component."""

    def __init__(self):
        self.links = {}

    def find(self, label):
        x, sign = abs(label), 1 if label > 0 else -1
        while x in self.links:
            x, factor = self.links[x]
            sign *= factor
        return x, sign

    def match(self, first, second):
        a, s = self.find(first)
        b, t = self.find(second)
        if a == b:
            return s == t
        self.links[a] = b, s*t
        return True

    def bit(self, i):
        # Set each free sign to +1.
        return self.find(i)[1]


def listen(n, crossed, *, opening=None, count=18):
    """Label the paths for the proof, or send actual bits in an ordinary replay."""
    p = Pond(crossed, n)
    post = Guests(p)
    i = PORTS*(4 if crossed else 5)
    offset = 0 if n == 4 else 39*4
    for j, (bits, position) in enumerate(locations(p, post), offset+1):
        bits[position] = j if opening is None else opening.bit(j)

    def state():
        return post.routes.copy(), post.mail.copy(), post.ink.copy()

    # The listener uses the two entrances and sees its own routing.
    # No extra exchanges. Start a new word on the signal, including that call.
    record, marks, calls = [], (0, 0), []
    dates = []
    start = state()
    for t in range((count+1)*PERIOD):
        if t == PERIOD:
            returned = start == state()
        left, right = post.mail[i:i+2]
        arrival = mask(left, right)
        if arrival:
            through = post.routes[i] != p.reflections[i//PORTS]
            departure = mask(right, left) if through else arrival
            if house_signal(marks+(arrival,), departure):
                dates.append(t)
                if len(record) == count:
                    break
                record.append([])
                calls.append([])
            marks = marks[-1], arrival
            if record:
                calls[-1].append((arrival, departure))
                record[-1].extend(bit for bit in (left, right) if bit)
        post.step()
    assert dates == [(42 if crossed else 296)+k*PERIOD for k in range(count+1)]
    assert {len(word) for word in record} == {159}
    assert len(calls[0]) == 123 and all(word == calls[0] for word in calls)
    assert sum(1+(a == 3) for a, _ in calls[0][:117]) == 151
    assert calls[0][117][0] != 3
    return record, returned


def compare(crossed):
    four, _ = listen(4, crossed)
    five, _ = listen(5, crossed)
    equations = Signs()
    for j, word in enumerate(four[1:], 2):
        for a, b in zip(four[0], word):
            assert equations.match(a, b)
        if j >= 16:
            assert 156-len(equations.links) == (8 if j == 16 else 7)

    # Can any five-village opening keep repeating a single word?
    alone = Signs()
    first = next((j, k) for j, word in enumerate(five[1:], 2)
                 for k, (a, b) in enumerate(zip(five[0], word), 1)
                 if not alone.match(a, b))
    assert first == (18, 152)

    # Demand that it repeat the word of a successful four-village opening.
    clash = next((j, k) for j, word in enumerate(five, 1)
                 for k, (a, b) in enumerate(zip(four[0], word), 1)
                 if not equations.match(a, b))
    assert clash == first
    # No labels in the last two runs. Check the full return and the first miss.
    a, ok = listen(4, crossed, opening=equations)
    b, also_returned = listen(5, crossed, opening=equations)
    assert ok and not also_returned
    assert all(word == a[0] for word in a)
    assert a[:17] == b[:17] and a[17][:151] == b[17][:151] and a[17][151] != b[17][151]
    print('Through' if crossed else 'Back', 'first difference (word, arriving bit)', clash)


if __name__ == '__main__':
    compare(False)
    compare(True)
