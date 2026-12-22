"""First loans only. Test what a letter adds even given a complete road book."""
from collections import Counter, deque
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from figures.pointing.lap import SIZE, arrivals, road
from swirl.dido import pointing_index, pointing_word


def detectors(places, k):
    """Count thirds for both mountings, on the investigator's bench only."""
    alice = [[0]*3 for _ in range(256)]
    dido = [[0]*3 for _ in range(256)]
    for side, r in arrivals(places, k):
        # The offset within a mark is measured from its lower boundary.
        for eye, n, d in ((alice, 128*side+r, 2*r), (dido, 151*r-256*side, 4*r)):
            mark, offset = divmod(n, d)
            eye[mark % 256][3*offset//d] += 1
    return tuple((tuple(map(sum, eye)), eye) for eye in (alice, dido))


def responses(thirds):
    """The unordered section counts under the two permitted cuts."""
    a, b, c = thirds
    return tuple(sorted((a, b+c))), tuple(sorted((a+b, c)))


def lit(pair):
    return sum(n > 0 for n in pair)


def loans():
    """One opening at each place, each initially lit mark and each letter form."""
    places = road()
    readings = deque(maxlen=4)
    for k in range(SIZE+3):
        readings.append(detectors(places, k % SIZE))
        if len(readings) < 4:
            continue
        mine, _ = readings[0][0]
        hers, there = readings[2][1]
        _, here = readings[3][0]
        for detailed in (False, True):
            index = pointing_index(hers, neighbours=detailed)
            for mark, n in enumerate(mine):
                if not n:
                    continue
                word = pointing_word(mine, mark, neighbours=detailed)
                matches = index.get(word, ())
                yield (k-3, mark, detailed, len(matches),
                       responses(there[matches[0]]) if len(matches) == 1 else None,
                       responses(here[mark]))


def check():
    results = {False: Counter(), True: Counter()}
    for _, _, detailed, n, replies, tests in loans():
        row = results[detailed]
        if n != 1:
            row["which" if n else "lost"] += 1
            continue
        row["lent"] += 1
        if lit(tests[0]) != lit(tests[1]):
            row["unresolved" if replies[0] == replies[1] else "resolved"] += 1
        else:
            row["fixed"] += 1
        for report, test in zip(replies, tests):
            row["copy Dido"] += lit(report) == lit(test)
            row["always one"] += lit(test) == 1
            row["always both"] += lit(test) == 2
            row["always dark"] += lit(test) == 0
    return results


if __name__ == "__main__":
    for detailed, counts in check().items():
        print("With neighbours" if detailed else "Count alone", dict(counts))
