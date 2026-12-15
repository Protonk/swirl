"""How many times must Dido read the same penny if she does not know the seam?"""

from itertools import combinations
from math import gcd

from dido import ask_the_penny
from .turn import PERIOD, history, rider


def flips(crossed, copies):
    """Meeting parity from each visit to the next. Include the first departure."""
    frames = list(history(crossed, copies, PERIOD))
    assert frames[0].anonymous() == frames[-1].anonymous()
    assert frames[0].places[2] == frames[-1].places[2]
    tape = list(rider(frames[:-1]))
    visits = [i for i, (home, _) in enumerate(tape) if home]
    return tuple(sum(bit for _, bit in (tape*2)[i:j]) % 2
                 for i, j in zip(visits, visits[1:] + [visits[0]+PERIOD]))


def words():
    """All possible records after clipping. The joint period counts returns."""
    ledgers = {(sign, k): flips(sign < 0, k) for sign in (1, -1) for k in (1, 2)}
    repeat = 1
    for row in ledgers.values():
        length = len(row) * (2 if sum(row) % 2 else 1)
        repeat = repeat * length // gcd(repeat, length)
    for (sign, k), row in ledgers.items():
        for start in range(len(row)):
            face = 0
            word = []
            for i in range(repeat):
                face ^= row[(i+start) % len(row)]
                word.append(face)
            assert face == 0
            yield sign, k, start, tuple(word)


def play(word):
    """Show the reader only the face at a requested, strictly later return."""
    picks = []

    def read(n):
        if n <= (picks[-1] if picks else 0):
            raise ValueError("wait for a later return")
        picks.append(n)
        return word[(n-1) % len(word)]

    return ask_the_penny(read), tuple(picks)


def fixed(records, count, last):
    """A bit in agree[n] represents a pair of opposite turns still tied at n."""
    left, right = ([w for s, _, _, w in records if s == side] for side in (1, -1))
    pairs = [(a, b) for a in left for b in right]
    agree = [sum(1 << i for i, (a, b) in enumerate(pairs) if a[n] == b[n])
             for n in range(last)]

    def search(mask, start, remaining):
        if remaining == 0:
            if not mask:
                yield ()
            return
        for i in range(start, last-remaining+1):
            for rest in search(mask & agree[i], i+1, remaining-1):
                yield (i+1,) + rest

    yield from search((1 << len(pairs)) - 1, 0, count)


def adaptive(records, reads, last):
    """Test both possible next faces independently. Leaves may finish early."""
    def possible(pool, left, start):
        if len({sign for sign, word in pool}) < 2:
            return True
        if not left:
            return False
        for n in range(start, last):
            if all(possible([(s, w) for s, w in pool if w[n % len(w)] == bit],
                            left-1, n+1) for bit in (0, 1)):
                return True
        return False

    return possible([(s, w) for s, _, _, w in records], reads, 0)


def show_appointments():
    rows = list(words())
    length = len(rows[0][-1])
    print("\nDido does not know the size of the pond")
    print("  Starts", len(rows), "joint period in returns", length)
    verdicts = [play(w) for s, k, i, w in rows]
    assert all(s == result for (s, _, _, _), (result, _) in zip(rows, verdicts))
    print("  Adaptive appointments", sorted({p for _, p in verdicts}))
    print("  Two reads, any dates:", adaptive(rows, 2, 2*length))
    print("  Three by return 24:", adaptive(rows, 3, 24))
    print("  Fixed triples through a period:", len(list(fixed(rows, 3, length))))
    print("  Fixed fours through return 31:", list(fixed(rows, 4, 31)))


if __name__ == "__main__":
    show_appointments()
