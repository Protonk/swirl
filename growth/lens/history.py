"""Keep one invitation per letter and only the names of the pairs that traded."""

from typing import NamedTuple

from swirl.dido import common_hand
from .faces import opening, reach, trades


class Reports(NamedTuple):
    invitations: dict
    pairs: set
    ready: int


def collect(post, steps):
    """Ring at the opening. Each passenger stops counting at the first chalk.
    Finish the trips even if the period of interest has already ended.
    """
    if steps < 0:
        raise ValueError("use a nonnegative number of departures")
    chalk = {i: tag for i, tag in enumerate(post.letters) if tag}
    pairs, invitations = set(), {}
    elapsed = 0
    while elapsed < steps or len(invitations) < len(chalk):
        if elapsed < steps:
            for i, j in trades(post):
                a, b = post.letters[i], post.letters[j]
                pairs.add((min(a,b), max(a,b)))
        post.step()
        elapsed += 1
        if len(invitations) < len(chalk):
            for i, host in chalk.items():
                guest = post.letters[i]
                if guest and guest not in invitations:
                    invitations[guest] = host, elapsed
    return Reports(invitations, pairs, post.tick)


def show_history():
    print("\nOne setting for the whole history. Reports have no addresses or trade dates.")
    for seed, start, stop, seal in ((149,51,53,17), (149,51,58,17), (149,51,59,17),
                                    (5,80,81,271), (5,84,85,271), (5,80,85,271)):
        post = reach(opening(seed), start)
        book = collect(post, stop-start)
        size, faces = common_hand(book.invitations, book.pairs, seal)
        slots = sum(book.invitations[x][1] for x in faces)
        print(f"  seed {seed:3}  maps {start} to {stop}  seal {seal:3}  "
              f"letters {len(faces):3}  places {slots:3}  hand {size}  "
              f"last report written at {book.ready}")


if __name__ == "__main__":
    show_history()
