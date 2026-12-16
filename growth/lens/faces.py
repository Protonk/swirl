"""Referee for a clock on the same slots before, between and after two trades."""

from copy import deepcopy
from typing import NamedTuple

from swirl.dido import PreviousKnock
from ..post import PORTS, Post

VACANT = (333, 335)


def opening(seed=149, sign=1, *, swap=None):
    post = Post(4, seed, sigma=sign)
    if swap is not None:
        i, j = swap
        if not (0 <= i < j < PORTS*post.volume and i//PORTS == j//PORTS):
            raise ValueError("exchange two exits at one junction")
        post.routes[i], post.routes[j] = post.routes[j], post.routes[i]
    return post


def reach(post, date):
    if date < post.tick:
        raise ValueError("the appointment has passed")
    while post.tick < date:
        post.step()
    return post


def trades(post):
    """Each local desk sees its own occupied entrances before departure."""
    if post.frozen:
        raise ValueError("the experiment needs working switches")
    for start in range(0, PORTS*post.volume, PORTS):
        occupied = [i for i in range(start, start+PORTS) if post.letters[i]]
        if len(occupied) == 2:
            yield tuple(occupied)


def lengths(post, inputs):
    return tuple(sorted(len(c) for c in post.circuits() if inputs.intersection(c)))


def isolated(post, port):
    """Measure a single trade and rule out all simultaneous edits to its circles."""
    pairs = list(trades(post))
    pair, = (set(p) for p in pairs if port in p)
    affected = {i for c in post.circuits() if pair.intersection(c) for i in c}
    if any(i in affected and i not in pair for p in pairs for i in p):
        raise ValueError("another trade on the same circuits")
    later = deepcopy(post)
    later.step()
    return lengths(post, pair), lengths(later, pair)


class Plates(NamedTuple):
    lengths: tuple
    middle: tuple
    maps: tuple

    def works(self, phase, places):
        """Every slot, every date, including the two ends of each private wait."""
        return (set(phase) == set(self.middle)
                and all(0 <= f < places for f in phase.values())
                and all((phase[i]+1) % places == phase[road[i]]
                        for road in self.maps for i in self.middle))

    def hands(self):
        # A common reading must advance along the entire middle circuit.
        # Put its first mark at zero and try every possible face count.
        return tuple(m for m in range(1, len(self.middle)+1)
                     if self.works({x: j % m for j, x in enumerate(self.middle)}, m))


def plates(post, port=613):
    """The investigator can inspect all three maps. Leave the live post alone."""
    first = isolated(post, port)
    middle = deepcopy(post)
    middle.step()
    home = post.routes[port]
    second = isolated(middle, home)
    if len(first[1]) != 1 or first[1] != second[0]:
        raise ValueError("expected a join followed by a split")
    last = deepcopy(middle)
    last.step()
    circle, = (c for c in middle.circuits() if home in c)
    j = circle.index(home)
    roads = tuple({s: p.routes[s] for s in circle} for p in (post, middle, last))
    assert all(set(r.values()) == set(circle) for r in roads)
    return Plates((first[0], first[1], second[1]), tuple(circle[j:]+circle[:j]), roads)


def forecast(post):
    """Ride the arrival at 990 on knock 50 to the first operation."""
    if post.tick != 0:
        raise ValueError("fit the lamp at launch")
    lamp = PreviousKnock()
    while post.tick <= 50:
        answer = lamp.read(bool(post.letters[997]))
        rider = post.letters[990]
        post.step()
    assert rider and post.letters[613] == rider
    return answer


def show_faces():
    print("\nOne clock through two trades. Side four, seed 149, knocks 51 to 53.")
    for name, post in (("straight", opening()), ("crossed", opening(sign=-1)),
                       ("vacant", opening(swap=VACANT))):
        guess = forecast(post)
        view = plates(post)
        print(f"  {name:8}  circuits {view.lengths}  lamp {guess}  hands {view.hands()}")


if __name__ == "__main__":
    show_faces()
