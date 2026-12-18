"""A travelling letter versus the route drawn on a switchboard."""

from collections import Counter
from copy import deepcopy

from swirl.dido import home_gaps
from .post import Post

LENGTHS = (4, 4, 6, 6)
DELAYS = (0, 2, 0, 4)
MAP = (3, 0, 1, 2)


def gate_step(exits, letters, frozen=False):
    """One shared gate. A letter is (incoming road, knocks to the gate)."""
    arriving = [a for a, wait in letters if not wait]
    moved = tuple((a, wait-1) if wait else (exits[a], LENGTHS[exits[a]]-1)
                  for a, wait in letters)
    new = list(exits)
    if len(arriving) == 2 and not frozen:
        a, b = arriving
        new[a], new[b] = new[b], new[a]
    return tuple(new), moved


def period():
    state = start = (tuple(range(4)), tuple(enumerate(DELAYS)))
    tape = []
    for tick in range(22):
        tape.append(state)
        state = gate_step(*state)
    assert state == start and start not in tape[1:]
    return tape


def streaks(tape):
    """All possible start phases, including those that cross the seam."""
    best = [0]*4
    for start in range(len(tape)):
        for tag in range(4):
            count = 0
            for offset in range(sum(LENGTHS)):
                exits, letters = tape[(start+offset) % len(tape)]
                a, wait = letters[tag]
                if not wait:
                    if exits[a] != MAP[a]:
                        break
                    count += 1
            best[tag] = max(best[tag], count)
    return best


def home_lamp(post, slot, knocks):
    """A local reader recognizes one seal at one slot. Include launch."""
    live = deepcopy(post)
    seal = live.letters[slot]
    if not seal:
        raise ValueError("there is no letter to mark at this slot")
    yield 1
    for _ in range(knocks):
        live.step()
        yield int(live.letters[slot] == seal)


def journey(post, slot, knocks):
    """Investigator's full track, including launch. Do not add a letter."""
    if not post.letters[slot]:
        raise ValueError("the track must start at a letter")
    live = deepcopy(post)
    yield slot
    for _ in range(knocks):
        slot = live.routes[slot]
        live.step()
        yield slot


def omit_squares(track):
    """Keep departures 4..7 mod 8. See LAP.md for the necessary hypothesis."""
    for i, slot in enumerate(track):
        if i == 0 or (i-1) % 8 >= 4:
            yield slot


def three_points(sigma):
    """Two observers, one clock, letter 224. The stamp is read at home.

    The investigator also records the private slot for checking the game.
    """
    post = Post(4, 19, sigma=sigma)
    origin, _ = post.switch
    stamp = None
    for t, slot in enumerate(journey(post, origin, 9)):
        if post.xyz[slot] == (2, 4, 4):   # Dido's junction B, doubled coordinates
            stamp = int(slot == 991)     # the local entrance from A
        home = post.xyz[slot] == post.xyz[origin]
        yield t, home, stamp if home else None, slot


def follow(post, limit=None):
    """Follow all actual occupants of the first longest frozen circuit.

    Return counts by first mismatching hop and how many survive the horizon.
    The candidate list shrinks. No test letter enters the world.
    """
    live = deepcopy(post)
    loop = max(post.circuits(), key=len)
    current = [i for i in loop if post.letters[i]]
    failures = Counter()
    horizon = len(loop) if limit is None else min(len(loop), limit)
    for hop in range(1, horizon+1):
        following = [post.routes[i] for i in current if post.routes[i] == live.routes[i]]
        if len(following) < len(current):
            failures[hop] = len(current)-len(following)
        current = following
        if not current:
            break
        live.step()
    return len(loop), failures, horizon, len(current)


def show_post():
    print("\nThe growing post")
    tape = period()
    print("  Four letters, period", len(tape), "best runs of required turns", streaks(tape))
    for sign in (1, -1):
        mail = [(t, bit) for t, home, bit, _ in three_points(sign) if home and t]
        print("  Letter 224, sign", sign, "Alice reads (knock, stamp)", mail)


def show_chain():
    """Reproduce the frozen-map comparison on the deliberately phased chain."""
    chain = Post(8, chain=True)
    launch = deepcopy(chain)
    for _ in range(4):
        chain.step()
    length, misses, _, _ = follow(chain)
    print("  Chain at knock 4, longest circuit", length, "first misses", dict(misses))
    track = list(journey(launch, 0, 2*length))
    kept = list(omit_squares(track))
    assert kept[0] == kept[-1] and len(set(kept)) == length
    assert all(chain.routes[i] == j for i, j in zip(kept, kept[1:]))
    print("  Letter 1,", len(track)-1, "hops,", len(kept)-1, "kept, home gaps",
          list(home_gaps(home_lamp(launch, 0, 2*length))))


if __name__ == "__main__":
    tape = period()
    for tick, (exits, letters) in enumerate(tape):
        hits = [f"{j+1} {chr(65+a)}->{chr(65+exits[a])}" for j, (a, wait) in
                enumerate(letters) if not wait]
        if hits:
            print("%2d" % tick, ''.join(chr(65+i) for i in exits), *hits)
    show_post()
    show_chain()
    p = Post(8, seed=25)
    for _ in range(96):
        p.step()
    length, misses, horizon, survivors = follow(p)
    print("At knock 96:", length, "slots,", sum(misses.values())+survivors,
          "starters,", survivors, "complete laps. Last loss on hop", max(misses, default=0))
