"""Follow a past circle on present mail. Run python3 -m growth.lens.relay."""

from typing import NamedTuple, Optional

from swirl.dido import CircuitHand
from ..post import PORTS
from .faces import VACANT, opening, reach, trades


class Hop(NamedTuple):
    """Scorer's receipt. The hand receives just one tick and the mark."""
    start: int
    waited: int
    board: int
    seal: int
    stop: int
    mark: Optional[str]


class Relay:
    """One note. All desks keep local labels on their exits from the bell.

    The simulator uses seals only to follow a passenger through Post.step.
    The mail carries the note and the opening badges without changing course.
    """

    def __init__(self, post, port=613):
        # At the first exchange distinguish our caller, the caller's partner,
        # and everyone involved in any other exchange. Carry badges one hop.
        badges = {}
        for a, b in trades(post):
            if port in (a, b):
                a, b = (a, b) if port == a else (b, a)
                badges[post.letters[a]] = "home"
                badges[post.letters[b]] = "before"
            else:
                badges[post.letters[a]] = badges[post.letters[b]] = "other"
        if "home" not in badges.values():
            raise ValueError("the first appointment needs exactly two callers")
        post.step()
        self.post = post
        self.bell = post.tick
        self.marks = {i: badges[tag] for i, tag in enumerate(post.letters) if tag in badges}
        self.home, = (i for i, mark in self.marks.items() if mark == "home")
        # At the bell mark entrances, including the second partner's.
        for a, b in trades(post):
            if self.home in (a, b):
                partner = b if a == self.home else a
                if partner in self.marks:
                    raise ValueError("the second partner also traded last time")
                self.marks[partner] = "after"
            else:
                self.marks[a] = self.marks[b] = "other"
        if "after" not in self.marks.values():
            raise ValueError("the traveller needs a second appointment at the bell")
        self.ribbons = list(range(PORTS))*post.volume

    def _owner(self, i):
        if i >= len(self.ribbons):  # private wait
            return i
        desk, label = divmod(i, PORTS)
        return self.ribbons.index(label, desk*PORTS, (desk+1)*PORTS)

    def lap(self, budget):
        """A bound on elapsed knocks for the scorer. No timeout verdict."""
        p = self.post
        start = self.home
        waited = 0
        for _ in range(budget):
            board = self._owner(start)
            tag = p.letters[board]
            # Reserve the seat before the trade. Then move the ribbons with
            # the exits, including at desks the note has yet to reach.
            for a, b in trades(p):
                self.ribbons[a], self.ribbons[b] = self.ribbons[b], self.ribbons[a]
            p.step()
            if not tag:
                waited += 1
                continue
            stop = p.letters.index(tag)
            yield Hop(start, waited, board, tag, stop, self.marks.get(stop))
            if stop == self.home:
                return
            start, waited = stop, 0
        raise TimeoutError("no completed lap within the allowance")

    def measure(self, budget=512):
        hand = CircuitHand()
        log = []
        for hop in self.lap(budget):
            log.append(hop)
            answer = hand.tick(hop.mark)
        return answer, log

    def paint(self, places, budget=512):
        """A second note leaves the present face at each stop as it arrives."""
        if places < 1:
            raise ValueError("choose a positive hand size")
        face = 0
        readings = {}
        for hop in self.lap(budget):
            face = (face+1) % places
            readings[hop.stop] = face
        return readings


def show_relay():
    print("\nThe hand rides ordinary letters. Each pair gives moves / elapsed knocks.")
    for name, post in (("straight", opening()), ("crossed", opening(sign=-1)),
                       ("vacant", opening(swap=VACANT))):
        relay = Relay(reach(post, 51))
        places, log = relay.measure()
        duration = post.tick-relay.bell
        moves = elapsed = 0
        gaps = []
        for h in log:
            moves += 1
            elapsed += h.waited+1
            if h.mark:
                gaps.append(f"{moves}/{elapsed}")
                moves = elapsed = 0
        relay.paint(places)
        print(f"  {name:8}  {'  '.join(gaps):18}  hand {places}  "
              f"home +{duration}  painted +{post.tick-relay.bell}")


if __name__ == "__main__":
    show_relay()
