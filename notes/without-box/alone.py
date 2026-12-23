"""Prediction. Earlier access permits 46 without touching the working slip.
The same route is lost once the first spare has been spent.
"""
from collections import deque
from notes.complement import play
from .stock import actions

ordinary = play.ordinary
meet = play.meet

VISITOR = (3, 4)
SPARE_35 = (3, 5)
SPARE_53 = (5, 3)


def start_stock():
    """The actual opposite-side waiting stock before the third release."""
    waiting = play.starts()[0].stopped
    return waiting, [("working", waiting), ("spare-35", SPARE_35),
                     ("spare-53", SPARE_53), ("visitor", VISITOR)]


def join_at(stock, i, j, label):
    if not (0 <= i < len(stock) and 0 <= j < len(stock)):
        raise IndexError("unknown stock position")
    if i == j:
        raise ValueError("a stock occurrence cannot meet itself")
    left_name, left = stock[i]
    right_name, right = stock[j]
    result = meet(left, right)
    rest = [item for k, item in enumerate(stock) if k not in (i, j)]
    rest.append((label, result))
    return rest, (left_name, left, right_name, right, label, result)


def move_at(stock, i):
    name, slip = stock[i]
    successor = ordinary(slip)
    if successor is None:
        raise ValueError("selected stock has no ordinary call")
    word = sum(slip)
    after = list(stock)
    after[i] = (name, successor)
    return after, (name, slip, word, successor)


def find_index(stock, name):
    return next(i for i, (label, _) in enumerate(stock) if label == name)


def early_46_route():
    """Visitor and both distinct spares make 46 before working is touched."""
    waiting, stock = start_stock()
    stock, first_join = join_at(stock, find_index(stock, "visitor"),
                                find_index(stock, "spare-53"), "visitor+53")
    moves = []
    for _ in range(2):
        stock, event = move_at(stock, find_index(stock, "visitor+53"))
        moves.append(event)
    stock, second_join = join_at(stock, find_index(stock, "visitor+53"),
                                 find_index(stock, "spare-35"), "visitor+spares")
    stock, final_move = move_at(stock, find_index(stock, "visitor+spares"))
    return waiting, stock, first_join, tuple(moves), second_join, final_move


def after_third_release():
    """Control stock after fixed first (3,5) has been consumed."""
    waiting, _ = start_stock()
    result = play.visit(waiting, 0)
    stock = [("working", result.successor)]
    if result.leftover is not None:
        stock.append(("spare-53", result.leftover))
    stock.append(("visitor", VISITOR))
    return waiting, result, stock


def exhaustive_words(stock):
    """Reach the finite legal stock-state closure and return its spoken words."""
    initial = tuple((chr(65 + i), slip) for i, (_, slip) in enumerate(stock))
    queue = deque([initial])
    seen = {initial}
    words = set()
    while queue:
        state = queue.popleft()
        for after, event in actions(state):
            if event[0] == "say":
                words.add(event[2])
            key = tuple(after)
            if key not in seen:
                seen.add(key)
                queue.append(key)
    return words, len(seen)


def continue_handoff(slip):
    words = []
    current = slip
    while (successor := ordinary(current)) is not None:
        words.append(sum(current))
        current = successor
    return tuple(words), current


def demonstrate():
    waiting, stock, first_join, moves, second_join, final_move = early_46_route()
    print("early waiting", waiting)
    print("first join", first_join)
    print("calls", moves)
    print("second join", second_join)
    print("46 call", final_move)
    print("stock after 46", stock)
    print("recipient can make", continue_handoff(final_move[-1]))

    waiting, release, stock = after_third_release()
    words, count = exhaustive_words(stock)
    print("post-third control", waiting, release, "stock", stock)
    print("reachable words", sorted(words), "stock states", count)
    print("46 reachable after third release", 46 in words)


if __name__ == "__main__":
    demonstrate()
