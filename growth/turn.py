"""Seven houses. A moving current in a post with a break on every map.

Use the same ports and trade rule as the growing three-dimensional post.
The investigator checks the invitation replay at every knock. Houses and
roads are zero based here, seals are one based.
"""

from collections import Counter
from typing import NamedTuple

from swirl.dido import gaze_candidates, meeting_penny, read_invitations
from .invitations import Invitations
from .post import PORTS, advance

TIMES = (3, 3, 2, 2, 2, 2, 2)
PHASES = (4, 1, 0, 0, 0, 0, 0)
PERIOD = 336


class Frame(NamedTuple):
    places: tuple    # (road, phase) for each seal
    through: int     # one bit per house
    lamps: int       # one bit per house
    meetings: int    # one bit per seal

    def anonymous(self):
        return self.through, frozenset(self.places)


class Pond:
    """Each road carries a shuttle in a circle of houses. Ports never merge."""

    def __init__(self, crossed=False, copies=1, *, times=TIMES, phases=PHASES):
        if copies < 1 or len(times) != len(phases) or len(times) < 3:
            raise ValueError("use a positive number of copies and at least three roads")
        self.times = tuple(times) * copies
        self.volume = len(self.times)
        # The two used entrances of house i are from i-1 and i+1.
        # Unused ports are isolated, empty self loops for post.advance.
        self.routes = list(range(PORTS * self.volume))
        self.letters = [0] * len(self.routes)
        self.place = {}
        for i, (delay, phase) in enumerate(zip(self.times, tuple(phases) * copies)):
            if delay < 1 or not 0 <= phase < 2 * delay:
                raise ValueError("phase outside the road")
            road = []
            for p in range(2 * delay):
                if p == 0:
                    slot = PORTS * i + 1
                elif p == delay:
                    slot = PORTS * ((i + 1) % self.volume)
                else:
                    slot = len(self.routes)
                    self.routes.append(0)
                    self.letters.append(0)
                self.place[slot] = (i, p)
                road.append(slot)
            for a, b in zip(road, road[1:] + road[:1]):
                self.routes[a] = b
            self.letters[road[phase]] = i + 1
        self.reflections = tuple(self.routes[PORTS * i] for i in range(self.volume))
        if crossed:
            for house in range(2, self.volume, len(times)):
                a = house * PORTS
                self.routes[a], self.routes[a+1] = self.routes[a+1], self.routes[a]

    def step(self, reverse=False):
        self.letters, _ = advance(self.routes, self.letters, self.volume, reverse)

    def positions(self):
        return {tag: i for i, tag in enumerate(self.letters) if tag}

    def house(self, slot):
        return slot // PORTS if slot < PORTS * self.volume else None

    def frame(self):
        pos = self.positions()
        through = lamps = meetings = 0
        for house, reflected in enumerate(self.reflections):
            i = house * PORTS
            a, b = self.letters[i:i+2]
            if self.routes[i] != reflected:
                through |= 1 << house
            if a or b:
                lamps |= 1 << house
            if a and b:
                meetings |= (1 << (a - 1)) | (1 << (b - 1))
        places = tuple(self.place[pos[i+1]] for i in range(self.volume))
        return Frame(places, through, lamps, meetings)


def history(crossed=False, copies=1, steps=3*PERIOD):
    """Run the two accounts side by side from a fresh opening."""
    pond = Pond(crossed, copies)
    scout = Pond(crossed, copies)

    def roll_calls():
        for _ in range(7):
            yield scout.positions()
            scout.step()

    book = Invitations(*read_invitations(roll_calls()), pond.house)
    for t in range(steps + 1):
        if t:
            pond.step()
            book.step()
        assert book.positions() == pond.positions()
        assert book.exits() == {s: pond.routes[s] for s in pond.place}
        yield pond.frame()


def current(frames, times=TIMES):
    """Signed arrivals per road. A period uses [start, end)."""
    counts = [0] * len(times)
    for frame in frames:
        for i, p in frame.places:
            counts[i] += (p == times[i]) - (p == 0)
    return tuple(counts)


def laps(frames, times=TIMES):
    """Require a return of every seal. Count arrivals at the two ends of each road."""
    if frames[0].places != frames[-1].places:
        raise ValueError("open journeys")
    steps = [0] * len(times)
    for frame in frames[:-1]:
        for k, (i, p) in enumerate(frame.places):
            steps[k] += (p == times[i]) - (p == 0)
    assert all(s % len(times) == 0 for s in steps)
    return tuple(s // len(times) for s in steps)


def lamp(frame, house):
    return (frame.lamps >> house) & 1


def rider(film):
    """Dido at 2 recognizes seal 3 on either entrance. The seal hears meetings."""
    for frame in film:
        yield (frame.places[2] in ((0, TIMES[0]), (1, 0)), bool(frame.meetings & 4))


def boat(film, house, tick, count, stride=1):
    """One lamp per knock. Film is one full anonymous period without the repeat."""
    return bytes(lamp(film[(tick+j) % len(film)], (house+j*stride) % 7) for j in range(count))


def calibration():
    """The two reference winters. Orientation is fixed by the numbering of houses."""
    result = {}
    for crossed in (False, True):
        frames = list(history(crossed, steps=PERIOD))
        assert frames[0].anonymous() == frames[-1].anonymous()
        film = frames[:-1]
        turn, = set(current(film))
        result[turn] = film
    return result


def school(films, stride=1):
    """One full tape for each direction and each possible first house at tick zero."""
    return {(way, house): boat(film, house, 0, len(film), stride)
            for way, film in films.items() for house in range(7)}


def neighbours(crossed):
    """Advance just one starting phase by a knock. Wait for an exact return."""
    for i, delay in enumerate(TIMES):
        phases = list(PHASES)
        phases[i] = (phases[i] + 1) % (2 * delay)
        post = Pond(crossed, phases=phases)
        opening = post.frame().anonymous()
        film = []
        while True:
            film.append(post.frame())
            post.step()
            if post.frame().anonymous() == opening:
                break
        flow, = set(current(film))
        yield len(film), flow


def show_turn():
    print("\nSeven houses")
    films = calibration()
    for way, film in films.items():
        counts = sorted({sum(boat(film, h, 0, PERIOD)) for h in range(7)})
        meetings = sum((f.meetings >> 2) & 1 for f in film)
        print("  Current", way, "per road in 336. Through gates:",
              dict(sorted(Counter(bin(f.through).count('1') for f in film).items())))
        print("  Letter 3 meets", meetings, "times. Counts from the boat:", counts)
        print("  Visits to house 2:", sum(here for here, _ in rider(film)),
              "penny on return 16:", meeting_penny(rider(film * 2)))
    schoolbook = school(films)
    for size in (45, 46):
        readings = gaze_candidates(schoolbook, size)
        print("  Looks", size, "words", len(readings), "ambiguous words",
              sum(len(s) > 1 for s in readings.values()))


if __name__ == "__main__":
    show_turn()
    for crossed in (False, True):
        frames = list(history(crossed))
        print("  Launch through 3" if crossed else "  Launch reflecting", laps(frames))
        print("  First return of named state", frames[1:].index(frames[0]) + 1)
        print("  Change one phase. Anonymous return and current:", list(neighbours(crossed)))
