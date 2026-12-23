"""A fixed arrangement of moves and joins. Execute from the Swirl root."""
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from swirl import dido, slips


# Wire names locate physical operands. The order of this mapping has no force.
PORTS = json.loads((HERE / 'press.json').read_text(encoding='utf8'))
OPENINGS = ((7, 6), (6, 7), (8, 5), (5, 8))
QUIET = ((5, 5), (11, 11))
HELD = ((1, 5), (1, 5))
# The first attempt required two moves on each side after the addition.
OLD_PORTS = dict(PORTS, a6=['aOut'], b5=['bOut'], b6=['b5'], road=['a6', 'b6'])


def enabled(stock, outlet, ports=PORTS):
    """Only the incoming ends at this place can enable a firing."""
    wires = ports[outlet]
    if any(key not in stock for key in wires):
        return False
    return len(wires) == 2 or slips.move(stock[wires[0]]) is not None


def fire(stock, outlet, ports=PORTS):
    """Spend exactly the operands present at this place, once."""
    if not enabled(stock, outlet, ports):
        raise ValueError('Missing operand or resting slip')
    after = stock.copy()
    operands = [after.pop(key) for key in ports[outlet]]
    if len(operands) == 2:
        after[outlet] = slips.join(*operands)
        return after, None
    before, = operands
    after[outlet] = slips.move(before)
    return after, sum(before)


def marks(word):
    return word % 2 == 0, word % 3 == 0


def listen(slip):
    """A completed move can settle the matter or supply a second operand."""
    readings = []
    answer = None
    while answer is None:
        moved = slips.move(slip)
        if moved is None:
            break
        readings.append(marks(sum(slip)))
        slip = moved
        answer = dido.quiet_agreement(readings)
    return tuple(readings), answer


# Everything below is examiner's work.
def survey(a, b, spares=QUIET, ports=PORTS):
    """Allow each of the four supplies to enter independently.

    Reaching a state by several paths reuses its later calculation.
    Enumeration order is never available to the gates.
    """
    sources = {'a': a, 'b': b, 'spareA': spares[0], 'spareB': spares[1]}
    results = set()
    calls = {'a3': set(), 'b3': set()}

    @lru_cache(None)
    def visit(awaiting, placed):
        stock = dict(placed)
        paths = 0
        for key in awaiting:
            paths += visit(awaiting - {key}, placed | {(key, sources[key])})
        ready = [out for out in ports if enabled(stock, out, ports)]
        for out in ready:
            after, word = fire(stock, out, ports)
            if out in calls:
                calls[out].add(word)
            paths += visit(awaiting, frozenset(after.items()))
        if not awaiting and not ready:
            assert set(stock) == {'road'}
            results.add(stock['road'])
            return 1
        return paths

    count = visit(frozenset(sources), frozenset())
    size = visit.cache_info().currsize
    visit.cache_clear()
    assert len(results) == len(calls['a3']) == len(calls['b3']) == 1
    return results.pop(), calls['a3'].pop(), calls['b3'].pop(), size, count


def advance(slip, steps):
    for _ in range(steps):
        slip = slips.move(slip)
        if slip is None:
            raise ValueError("The slip has come to rest.")
    return slip


def arm(slip, spare, extra, before=4):
    return advance(slips.join(advance(slip, before), spare), extra)


def report():
    total = 0
    for a, b in product(OPENINGS, repeat=2):
        slip, x, y, size, count = survey(a, b)
        total += count
        readings, verdict = listen(slip)
        assert verdict == (x == y)
        print(a, b, 'private', x, y, 'sent', slip, 'heard', readings,
              'agree', verdict, 'cuts', size, 'orders', count)
    print('Complete orders across all 16 deals', total)
    left = arm(OPENINGS[0], QUIET[0], 1, before=5)
    right = arm(OPENINGS[0], QUIET[1], 1)
    late = slips.join(left, right)
    print('Shift left join one place. Both said 33.', late, listen(late))
    assert listen(late)[1] is False


if __name__ == '__main__':
    report()
