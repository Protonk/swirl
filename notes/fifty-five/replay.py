"""Legal replacement histories for the fifty-five table budget."""
from dataclasses import dataclass
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from notes.appointment.three import actions
from swirl import slips

A = (21, 34)
P = (34, 21)
E = (30, 55)
Q = (55, 30)
T = (55, 55)
OPENING4 = (A, P, E, Q)
OPENING6 = (A, P, E, Q, A, P)


@dataclass(frozen=True)
class Replay:
    initial: tuple
    final: tuple
    speech: tuple
    table_uses: int
    states: tuple
    operations: tuple


def _contains(stock, values):
    counts = Counter(stock)
    return all(counts[x] >= n for x, n in Counter(values).items())


def _find_transition(stock, operation, guard=False):
    """Run a named move/join through appointment's actual action relation."""
    kind, *inputs = operation
    assert _contains(stock, inputs)
    if kind == "move":
        assert len(inputs) == 1
        expected = slips.move(inputs[0])
        assert expected is not None
        table_use = 0
        word = sum(inputs[0])
    elif kind == "join":
        assert len(inputs) == 2
        expected = slips.join(*inputs)
        table_use = int(T in inputs)
        word = None
    else:
        raise ValueError(kind)

    expected_stock = Counter(stock) - Counter(inputs)
    expected_stock.update((expected,))
    for after, _ in actions(stock, guard):
        if Counter(after) == expected_stock:
            return after, word, table_use
    raise ValueError(f"illegal {operation} from {stock} with guard={guard}")


def run(initial, operations, *, guard=False):
    stock = tuple(initial)
    speech = []
    states = [stock]
    table_uses = 0
    for operation in operations:
        stock, word, used = _find_transition(stock, operation, guard)
        if word is not None:
            speech.append(word)
        table_uses += used
        states.append(stock)
    return Replay(tuple(initial), stock, tuple(speech), table_uses,
                  tuple(states), tuple(operations))


ONE_TABLE = (
    ("join", A, P),
    ("join", T, Q),
    ("move", (110, 85)),
)

ONE_TABLE_BYPASS = (
    ("join", P, Q),
    ("join", A, (89, 51)),
    ("move", (110, 85)),
)

TWO_TABLES = (
    ("join", A, P),
    ("join", T, Q),
    ("move", (110, 85)),
    ("join", A, P),
    ("join", T, E),
    ("move", (85, 110)),
)

NO_TABLES = (
    ("join", P, Q),
    ("join", A, (89, 51)),
    ("move", (110, 85)),
    ("join", A, E),
    ("join", P, (51, 89)),
    ("move", (85, 110)),
)


def demonstrations():
    one = run(OPENING4, ONE_TABLE)
    bypass = run(OPENING4, ONE_TABLE_BYPASS)
    two = run(OPENING6, TWO_TABLES)
    none = run(OPENING6, NO_TABLES)
    mixed = run(OPENING6, ONE_TABLE + NO_TABLES[3:])
    assert mixed.table_uses == 1
    assert one.table_uses == 1 and bypass.table_uses == 0
    assert one.final == bypass.final == ((30, 55), (110, 195))
    assert one.speech == bypass.speech == (195,)
    assert two.table_uses == 2 and none.table_uses == 0
    assert two.final == mixed.final == none.final == ((110, 195), (195, 110))
    assert two.speech == mixed.speech == none.speech == (195, 195)

    # Under the guarded appointment rule, two held non-table slips A and E
    # cannot be joined directly. The upper-bound replay deliberately removes
    # that guard; the legal table routes above still use actual legal actions.
    try:
        run((A, E), (("join", A, E),), guard=True)
    except ValueError:
        refused = True
    else:
        refused = False
    assert refused
    return one, bypass, two, mixed, none


if __name__ == "__main__":
    for replay in demonstrations():
        print(replay)
