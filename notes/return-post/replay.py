"""Appointment-legal return-post routes, preserving duplicate slips."""
from collections import Counter
from pathlib import Path
import sys
from itertools import combinations

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from notes.appointment.three import actions
from swirl import slips

PRE_195_RIGHT = (110, 85)
PRE_195_LEFT = (85, 110)
STOPPED_305_LEFT = (305, 195)
STOPPED_305_RIGHT = (195, 305)
VISITOR = (500, 300)
TABLE = (500, 500)


def transition(stock, kind, *inputs, guard=True):
    if kind == "arrive":
        assert len(inputs) == 1
        return tuple(stock) + (inputs[0],), None
    if Counter(inputs) - Counter(stock):
        raise ValueError('Missing operand')
    if kind == "move":
        result = slips.move(inputs[0])
        word = sum(inputs[0])
    elif kind == "join":
        result = slips.join(*inputs)
        word = None
    else:
        raise ValueError(kind)
    expected = Counter(stock) - Counter(inputs)
    expected.update((result,))
    for after, _ in actions(tuple(stock), guard):
        if Counter(after) == expected:
            return tuple(after), word
    raise ValueError(f"illegal {kind} of {inputs} from {stock}")


def route(stock, operations, *, guard=True):
    current = tuple(stock)
    words = []
    states = [current]
    for kind, *inputs in operations:
        current, word = transition(current, kind, *inputs, guard=guard)
        if word is not None:
            words.append(word)
        states.append(current)
    return tuple(states), tuple(words)


def opening_words():
    """Every way to interleave the two labelled arms while preserving each order."""
    for positions in combinations(range(4), 2):
        yield tuple(int(i in positions) for i in range(4))


def free_start(via):
    """The visitor is in reach throughout. Compare entire finite histories."""
    moves = (
        ("move", PRE_195_RIGHT), ("move", (110, 195)),
        ("move", PRE_195_LEFT), ("move", (195, 110)),
    )
    table = (("join", STOPPED_305_LEFT, STOPPED_305_RIGHT), ("join", TABLE, VISITOR))
    early = (("join", STOPPED_305_LEFT, VISITOR), ("join", (805, 495), STOPPED_305_RIGHT))
    return route((PRE_195_RIGHT, PRE_195_LEFT, VISITOR),
                 moves + (table if via else early) + (("move", (1000, 800)),), guard=False)


def demonstrations():
    # Closed start. Each opposite slip must make both 195 and 305 before
    # its stopped total reaches 500. Check every interleaving of the moves.
    past = (PRE_195_RIGHT, PRE_195_LEFT)
    histories = []
    for order in opening_words():
        stock = past
        live = [PRE_195_RIGHT, PRE_195_LEFT]
        words = []
        for side in order:
            current = live[side]
            stock, word = transition(stock, "move", current, guard=False)
            words.append(word)
            live[side] = slips.move(current)
        stock, _ = transition(stock, "join", *live, guard=False)
        assert stock == (TABLE,)
        assert sorted(words) == [195, 195, 305, 305]
        histories.append((tuple(words), stock))
    assert len(histories) == 6

    # Stage the visitor out of reach until after the table is made.
    states, words = route((TABLE,), (
        ("arrive", VISITOR),
        ("join", TABLE, VISITOR),
        ("move", (1000, 800)),
    ))
    assert states == ((TABLE,), (TABLE, VISITOR), ((1000, 800),), ((1000, 1800),))
    assert words == (1800,)

    # If the visitor is available early, bypass the 500 table entirely.
    bypass, bypass_words = route((STOPPED_305_LEFT, STOPPED_305_RIGHT, VISITOR), (
        ("join", STOPPED_305_LEFT, VISITOR),
        ("join", (805, 495), STOPPED_305_RIGHT),
        ("move", (1000, 800)),
    ), guard=False)
    assert bypass[-1] == ((1000, 1800),)
    assert bypass_words == (1800,)

    # Same-side originals cannot make the 500 table from their stopped results.
    same, same_words = route((PRE_195_RIGHT, PRE_195_RIGHT), (
        ("move", PRE_195_RIGHT), ("move", PRE_195_RIGHT),
        ("move", (110, 195)), ("move", (110, 195)),
        ("join", STOPPED_305_LEFT, STOPPED_305_LEFT),
    ), guard=False)
    assert same[-1] == ((610, 390),)
    assert sorted(same_words) == [195, 195, 305, 305]

    return histories, states, words, bypass, bypass_words, same, same_words


if __name__ == "__main__":
    for via in (True, False):
        print('Table' if via else 'Early visitor', free_start(via))
    for item in demonstrations():
        print(item)
