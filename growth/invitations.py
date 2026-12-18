"""A closed post made out of stops and invitations. No exit table during play."""

from swirl.dido import read_invitations
from .post import PORTS, Post


class Invitations:
    """Each seal keeps a nonempty word of stops and the name of one guest.

    The meeting function only needs to tell which stops share a junction.
    A private wait returns None. Guests are indexed by host.
    """

    def __init__(self, words, guests, meeting):
        self.words = {tag: tuple(word) for tag, word in words.items()}
        self.guests = dict(guests)
        if guests.keys() != words.keys() or set(guests.values()) != words.keys():
            raise ValueError("each letter hosts once and is invited once")
        if not words or not all(self.words.values()):
            raise ValueError("each traveller needs a first stop")
        slots = [s for word in self.words.values() for s in word]
        if len(set(slots)) != len(slots):
            raise ValueError("a stop belongs to one traveller")
        self.meeting = meeting

    def _pairs(self, heads):
        groups = {}
        for tag, slot in heads.items():
            house = self.meeting(slot)
            if house is not None:
                groups.setdefault(house, []).append(tag)
        return [pair for pair in groups.values() if len(pair) == 2]

    def step(self, reverse=False):
        words, guests = self.words, self.guests
        if reverse:
            # A traded invitation names the recipient of the OTHER head.
            # Both heads are at the same junction, so the pairs are readable.
            pairs = self._pairs({i: words[g][-1] for i, g in guests.items()})
            for a, b in pairs:
                guests[a], guests[b] = guests[b], guests[a]
            self.words = {i: (words[g][-1],) + words[i][:-1] for i, g in guests.items()}
        else:
            pairs = self._pairs({i: word[0] for i, word in words.items()})
            # Pass the first stop to the back of the guest's own word.
            self.words = {g: words[g][1:] + (words[i][0],) for i, g in guests.items()}
            for a, b in pairs:
                guests[a], guests[b] = guests[b], guests[a]
        return len(pairs)

    def positions(self):
        return {i: word[0] for i, word in self.words.items()}

    def exits(self):
        """Investigator only. Read the occupied circuits, including their vacancies."""
        routes = {}
        for host, guest in self.guests.items():
            word = self.words[guest]
            routes.update(zip(word, word[1:]))
            routes[word[-1]] = self.words[host][0]
        return routes


def reports(post, steps):
    """Every exact slot can report the present seal, including at private waits."""
    for t in range(steps + 1):
        if t:
            post.step()
        yield {tag: i for i, tag in enumerate(post.letters) if tag}


def learn(post, steps):
    """Rebuild the state at the START of the reports. Consumes the observed moves."""
    junction_slots = PORTS * post.volume
    held = post.frozen

    def meeting(i):
        return i // PORTS if not held and i < junction_slots else None

    return Invitations(*read_invitations(reports(post, steps)), meeting)


def agrees(book, post):
    """Require the entire finite post, including the destination of every vacancy."""
    exits = book.exits()
    return (len(exits) == len(post.routes)
            and all(exits.get(i) == j for i, j in enumerate(post.routes))
            and book.positions() == {tag: i for i, tag in enumerate(post.letters) if tag})


def show_invitations(side=4, seed=4, *, maps=False):
    print("\nThe invitations with seven roll calls")
    post = Post(side, seed)
    for _ in range(64):
        post.step()
    if maps:
        print("  Longest frozen circuit at 64:", max(post.cycles()))
    book = learn(post, 6)
    for _ in range(6):
        book.step()
    assert agrees(book, post)
    for _ in range(58):
        changes, reference = book.step(), post.step()
        assert changes == reference
    assert agrees(book, post)
    print("  Rebuilt the post at 64 from knocks 64 to 70.")
    print("  At", post.tick, "all", len(post.routes), "exits and", len(book.words), "seals agree.")
    if maps:
        print("  Longest frozen circuit at 128:", max(post.cycles()))


if __name__ == "__main__":
    show_invitations(maps=True)
    show_invitations(16, 25, maps=True)
