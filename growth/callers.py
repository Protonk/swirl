"""Four letters home. Recover a film from the old post, then drop its clock.

The new post has two directed rows of switches and one desk. Zero is the
desk on either row. A place is the link *entering* the numbered switch.
Only the referee knows what the old post did, or how much work was spent.
"""

from collections import Counter
from functools import lru_cache
from itertools import product
from typing import NamedTuple, Tuple

from .post import Post


class Frame(NamedTuple):
    circuits: tuple
    arrivals: frozenset

    def exits(self):
        return {i: c[(k+1) % len(c)] for c in self.circuits for k, i in enumerate(c)}


def photographs():
    """Keep the component through input 8, including both parts after the split."""
    post = Post(3, 4)
    for _ in range(64):
        post.step()
    component = next(set(c) for c in post.circuits() if 8 in c)
    film = {}
    for t in range(64, 71):
        loops = tuple(tuple(c) for c in post.circuits() if component.intersection(c))
        assert set().union(*loops) == component
        busy = frozenset(i for i in component if post.letters[i])
        assert all(post.routes[i] not in busy for i in busy)
        film[t] = Frame(loops, busy)
        post.step()
    return film


def settings(frame):
    """Choose only the first digit on each circle. Check the closing link too."""
    for starts in product('01', repeat=len(frame.circuits)):
        bits = {}
        for c, start in zip(frame.circuits, starts):
            bits[c[0]] = start
            for i, j in zip(c, c[1:]):
                bits[j] = str(int(bits[i]) ^ (j in frame.arrivals))
        if arrivals(frame, bits) == frame.arrivals:
            yield bits


def arrivals(frame, bits):
    return frozenset(j for i, j in frame.exits().items() if bits[i] != bits[j])


def parallel(frame, bits):
    """All permitted copies on the OLD wiring, before the post trades exits."""
    out = frame.exits()
    return {j: bits[i] if bits[i] != bits[out[j]] else bits[j] for i, j in out.items()}


def surviving(film, start, stop):
    """Settings at stop that could have made every photograph since start."""
    possible = list(settings(film[start]))
    for t in range(start, stop):
        moved = (parallel(film[t], bits) for bits in possible)
        possible = [q for q in moved if arrivals(film[t+1], q) == film[t+1].arrivals]
    return possible


def roads(film):
    """The investigator keeps the two observed ports as the site of the desk."""
    before, after = (film[t].exits() for t in (69, 70))
    a, b = sorted(i for i in before if before[i] != after[i])
    assert (before[a], before[b]) == (after[b], after[a])
    assert all(film[t].exits() == before for t in range(65, 69))
    out = []
    for door in (a, b):
        c, = (c for c in film[69].circuits if door in c)
        k = c.index(door)
        out.append(c[k:] + c[:k])
    return tuple(out)


class State(NamedTuple):
    rows: Tuple[str, str]
    # At the split, the two callers already at the desk may each leave once.
    free: Tuple[bool, bool] = (False, False)
    joined: bool = False

    def occupied(self):
        """The two outgoing links at the desk cross after the exchange."""
        return tuple(tuple(i for i, bit in enumerate(w)
                           if bit != (self.rows[1-r][0] if self.joined and i == 1
                                      else w[i-1])) for r, w in enumerate(self.rows))


def opening(film, t):
    """Begin at the split (65) or immediately before the old reunion (69)."""
    if t not in (65, 69):
        raise ValueError("choose 65 or 69")
    bits = surviving(film, 64, t)[0]
    return State(tuple(''.join(bits[i] for i in c) for c in roads(film)), (t == 65,)*2)


def seats(split):
    """Mark the switch immediately behind the other arrival on each road."""
    marks = []
    for busy in split.occupied():
        door, other = busy
        if door != 0 or other < 4:
            raise ValueError("expected two callers, one at the desk and one at least four on")
        marks.append(other-1)
    return tuple(marks)


PAIR = ((0, 0), (1, 0))


def ready(w, i):
    return w[i-1] != w[i] == w[(i+1) % len(w)]


def copy_predecessor(w, i):
    """One authorised change on a ring, before any exchange of exits."""
    return w[:i] + w[i-1] + w[i+1:]


def moves(state, marks):
    """Yield all available local actions. No priority between independent actions.

    With no seats the measurement ends at the join. With seats, the desk
    keeps the two deliveries on its outgoing links while the roads settle.
    """
    rows, free, joined = state
    if joined and not marks:
        return
    for r, w in enumerate(rows):
        if free[r] and ready(w, 0):
            yield ((r, 0),)
        for i in range(2 if joined else 1, len(w)):
            if marks and i == marks[r] and w[i-2] == w[i-1]:
                continue  # Nobody immediately behind is asking for the seat.
            if ready(w, i):
                yield ((r, i),)
    if not joined and not any(free) and all(ready(w, 0) for w in rows):
        if rows[0][0] == rows[1][0]:
            yield PAIR
        else:
            # Either can pass. They contend for the same desk.
            yield ((0, 0),)
            yield ((1, 0),)


def act(state, event):
    """Apply an event supplied by moves. Count the joint service as two copies."""
    rows, free = list(state.rows), list(state.free)
    for r, i in event:
        w = rows[r]
        rows[r] = copy_predecessor(w, i)
        if i == 0:
            free[r] = False
    return State(tuple(rows), tuple(free), state.joined or event == PAIR)


class Account(NamedTuple):
    final: State
    changes: int
    after_join: int


def census(start, marks=()):
    """Count serial orders, including all interleavings. A cycle fails the test."""
    visiting = set()

    @lru_cache(None)
    def visit(state):
        if state in visiting:
            raise ValueError("a possible endless order")
        visiting.add(state)
        counts = Counter()
        for event in moves(state, marks):
            for (last, work, late), ways in visit(act(state, event)).items():
                account = Account(last, work+len(event), late+len(event)*state.joined)
                counts[account] += ways
        visiting.remove(state)
        if not counts:
            counts[Account(state, 0, 0)] = 1
        return counts

    return visit(start)


def old_return(split):
    """Run both rows in step up to their next meeting at the desk.

    Each caller has a free place ahead. Rotating the bits copies all the
    eligible switches. At the old exchange, re-read on the crossed wiring.
    """
    rows = split.rows
    for w in rows:
        if any(w[i-1] != w[i] != w[(i+1) % len(w)] for i in range(len(w))):
            raise ValueError("rotation requires a vacancy ahead of every caller")
    for _ in range(len(rows[0]) * len(rows[1])):
        rows = tuple(w[-1] + w[:-1] for w in rows)
        if all(ready(w, 0) for w in rows):
            return State(tuple(w[-1] + w[:-1] for w in rows), joined=True)
    raise ValueError("no common return")


def desk_record(state):
    """Both switches, both neighbours, the opening permissions and the join."""
    a, b = state.rows
    right = (b[1], a[1]) if state.joined else (a[1], b[1])
    return (a[-1]+a[0]+right[0], b[-1]+b[0]+right[1], state.free, state.joined)


def replay(start, marks, orders):
    """The investigator names successive *switches*, never individual letters.

    Each digit is one local change. A and B indicate roads, + is joint service.
    """
    state = start
    yield state
    for token in orders.split():
        if token == '+':
            events = [PAIR]
        else:
            side = 'AB'.index(token[0])
            events = [((side, int(i)),) for i in token[1:]]
        for event in events:
            if event not in moves(state, marks):
                raise ValueError(f"closed switch {event} at {state}")
            state = act(state, event)
            yield state


# Only the four copies at A2, A3, A4 and B4 change sides of the appointment.
APPROACH = 'A016789 B012346789012356789'
EARLY = APPROACH + ' + A234 B4'
LATE = APPROACH + ' A234 B4 +'


def show_callers():
    film = photographs()
    split, late = (opening(film, t) for t in (65, 69))
    print("\nFour letters home   side 3, seed 4, input 8")
    print("  photograph    alone    since 64")
    for t in film:
        print(f"  {t:>10} {len(surviving(film,t,t)):>8} {len(surviving(film,64,t)):>11}")
    print("  at the desk on 69:", *late.rows)
    print("  old clock, copying then crossing:", old_return(split).occupied())
    for t, state in [(65, split), (69, late)]:
        for marks in ((), seats(split)):
            counts = census(state, marks)
            assert all(a.final.joined for a in counts)
            results = {a.final.occupied() for a in counts}
            costs = {a.changes for a in counts}
            cost = str(min(costs)) if len(costs) == 1 else f"{min(costs)}–{max(costs)}"
            print(f"  from {t}  {'seated' if marks else 'bare  '}  "
                  f"{sum(counts.values()):>19,} orders  {len(results):2} outcomes  "
                  f"{cost:>5} changes")
            if marks:
                print("    final arrivals", *results, "  work after joining",
                      sorted({a.after_join for a in counts}))
    print("  same desk, different amounts of work still to do")
    for orders in (EARLY, LATE):
        frames = list(replay(split, seats(split), orders))
        joint = next(i for i, s in enumerate(frames) if s.joined)
        print("   ", orders, "  at the join", frames[joint].occupied(),
              "  still due", len(frames)-1-joint)


if __name__ == "__main__":
    show_callers()
