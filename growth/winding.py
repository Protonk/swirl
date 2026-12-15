"""An actual return that winds while every circuit in every snapshot has zero winding."""

from collections import Counter
from .post import Post

ZERO = (0, 0, 0)


def penny(post, track, cut=0):
    """Flip at either crossing of one marked z seam. Read only at home."""
    def height(i):
        return (post.xyz[i][2]-2*cut) % (2*post.n)

    face = 0
    for t, (a, b) in enumerate(zip(track, track[1:]), 1):
        if abs(height(b)-height(a)) > post.n:
            face ^= 1
        if b == track[0]:
            yield t, face
            face = 0


def winding(post, closed):
    """A closed slot walk with explicit final return. Add the local lifts."""
    if closed[0] != closed[-1]:
        raise ValueError("the walk must end in the same slot")
    span = 2*post.n    # coordinates include half steps
    total = [0]*3
    for i, j in zip(closed, closed[1:]):
        for k, (a, b) in enumerate(zip(post.xyz[i], post.xyz[j])):
            shift = (b-a+post.n) % span-post.n
            if abs(shift) > 2:
                raise ValueError("nonlocal hop")
            total[k] += shift
    assert all(t % span == 0 for t in total)
    return tuple(t//span for t in total)


def audit():
    post = Post(4, seed=4)
    track = [post.letters.index(252)]
    maps = Counter()
    returns = []
    for t in range(65):
        assert post.letters[track[t]] == 252
        if track[t] == track[0]:
            returns.append(t)
        for loop in post.circuits():
            maps[winding(post, loop+[loop[0]])] += 1
        if t < 64:
            track.append(post.routes[track[t]])
            post.step()
    return maps, returns, track, winding(post, track[returns[-2]:])


def show_winding():
    maps, returns, track, actual = audit()
    print("  Frozen circuits, knocks 0 through 64", dict(maps))
    print("  Letter 252 at slot", track[0], "on", returns, "last trip winds", actual)
    print("  Penny on return", list(penny(Post(4, 4), track)))


if __name__ == "__main__":
    show_winding()
