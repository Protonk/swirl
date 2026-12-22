"""Investigator only. Run from root: python3 notes/return-road/hoop.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl.slips import join, move


class Station:
    def __init__(self, stock):
        self.stock = iter(stock)
        self.next = None

    def visit(self, slip):
        k = next(self.stock)
        joined = join(slip, (k, k))
        delivered = move(joined)
        assert delivered is not None
        return delivered, sum(joined)


def ring(stocks, calls, slip=(1, 2)):
    stations = [Station(stock) for stock in stocks]
    for left, right in zip(stations, stations[1:] + stations[:1]):
        left.next = right
    station = stations[0]
    words = []
    for _ in range(calls):
        slip, word = station.visit(slip)
        words.append(word)
        station = station.next
    return words


def residual(words):
    return [c - b - a for a, b, c in zip(words, words[1:], words[2:])]


def first_difference(a, b):
    return next((i for i, (x, y) in enumerate(zip(a, b), 1) if x != y), None)


def main():
    for stock, expected in [((1, 2, 2), 11), ((1, 1, 2), 21), ((1, 1, 1), None)]:
        # Both hoops have enough stock to make every requested call.
        ten = ring([stock] * 10, 30)
        eleven = ring([stock] * 11, 30)
        difference = first_difference(ten, eleven)
        assert difference == expected
        for size, words in [(10, ten), (11, eleven)]:
            ks = [stock[i // size] for i in range(len(words))]
            assert residual(words) == [a + 2*b for a, b in zip(ks[1:], ks[2:])]
        print(stock, 'first difference:', difference)
        if difference:
            i = difference - 1
            print('  words:', ten[i-2:i+1], eleven[i-2:i+1])
            print('  residual:', residual(ten)[i-2], residual(eleven)[i-2])
    # Counterfeit: an eleven-station ring with just one station's
    # initial stock changed. All calls through 30 agree.
    original = ring([(1, 2, 2)] * 10, 30)
    counterfeit = ring([(1, 2, 2)] * 10 + [(2, 2)], 30)
    assert original == counterfeit
    print('Counterfeit eleven-station trace:', counterfeit)


if __name__ == '__main__':
    main()
