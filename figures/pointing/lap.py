"""How much of a clock did we give the observer with the original road?"""
from collections import Counter
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from swirl.dido import sky_rim

SIZE = 2048


def road():
    """Build the two swings from successive odd increments."""
    wave = []
    for sign in (1, -1):
        z = 0
        for jump in range(1023, -1024, -2):
            wave.append(z)
            z += sign*jump
    return tuple((wave[(512+3*k) % SIZE], wave[5*k % SIZE]) for k in range(SIZE))


def arrivals(places, k):
    """The experiment supplies the contacts. Only accepted bearings reach k."""
    x, y = places[k]
    for d in range(1, SIZE):
        a, b = places[(k+d) % SIZE]
        u, v = a-x, b-y
        prev_x, prev_y = u, v
        for i in (2, 3, 4):
            c, e = places[(k+i*d) % SIZE]
            dx, dy = c-a, e-b
            if dx*prev_x + dy*prev_y <= 0:
                break
            a, b, prev_x, prev_y = c, e, dx, dy
        else:
            length = abs(u)+abs(v)
            side = 2*length-v if u < 0 else v % (4*length)
            yield side, length


def reading(places, k):
    counts = [0]*256
    for side, length in arrivals(places, k):
        counts[((128*side+length)//(2*length)) % 256] += 1
    return tuple(counts)


def survey():
    places = road()
    rows = [reading(places, k) for k in range(SIZE)]
    fixed = [bytes(c > 0 for c in row) for row in rows]
    loose = [sky_rim(row) for row in rows]
    return rows, fixed, loose


def windows(entries, length):
    """Group all cyclic starts. Indices stay on the experiment side."""
    groups = {}
    for start in range(len(entries)):
        word = tuple(entries[(start+i) % len(entries)] for i in range(length))
        groups.setdefault(word, []).append(start)
    return list(groups.values())


if __name__ == "__main__":
    rows, fixed, loose = survey()
    print("Accepted reports", sum(map(sum, rows)))
    for name, entries in (("full counts", rows), ("lit marks", fixed), ("loose rims", loose)):
        for length in (1, 2, 3):
            groups = windows(entries, length)
            print(name, length, "readings,", len(groups), "words. Multiplicity",
                  dict(sorted(Counter(map(len, groups)).items())))
