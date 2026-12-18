"""A vacancy carries a mark. Only the referee orders unrelated copies."""

from functools import lru_cache
from typing import NamedTuple

from swirl.dido import another_vacancy
from .callers import copy_predecessor, ready
from .clearance import Ring, film, places, view


class Row(NamedTuple):
    bits: str
    marks: tuple   # a bit on a vacant link, None on an occupied one

    def copy(self, i):
        if not ready(self.bits, i):
            raise ValueError('a copy needs an incoming letter and outgoing vacancy')
        marks = list(self.marks)
        marks[i-1], marks[i] = 1 - marks[i], None
        return Row(copy_predecessor(self.bits, i), tuple(marks))


def opening(bits, ink=None):
    """Align each vacancy with its ends, or supply one bit per vacancy in order."""
    if len(bits) < 3 or set(bits) != {'0', '1'}:
        raise ValueError('use a binary ring with mail')
    gaps = [i for i, letter in enumerate(places(bits)) if not letter]
    if not gaps:
        raise ValueError('the mail needs room')
    if ink is None:
        ink = tuple(int(bits[i]) for i in gaps)
    if len(ink) != len(gaps) or not set(ink) <= {0, 1}:
        raise ValueError('supply one bit per vacancy')
    marks = [None]*len(bits)
    for i, mark in zip(gaps, ink):
        marks[i] = mark
    return Row(bits, tuple(marks))


# The referee. A switch never gets a list of vacancies, a number or a schedule.
def incoming(row, i):
    """The cyclic order of opening vacancies that will reach switch i."""
    n = len(row.bits)
    return tuple(j for j in ((i+k) % n for k in range(n)) if row.marks[j] is not None)


def differences(row, i):
    return tuple(row.marks[j] ^ int(row.bits[j]) for j in incoming(row, i))


def count_orders(row, quota):
    """Count linear orders of the first quota copies at each switch.

    The quota bounds the enumeration only. An occupied link makes its
    recipient go first. A vacancy makes the other end go first.
    """
    if type(quota) is not int or quota < 0:
        raise ValueError('use a nonnegative quota')
    n = len(row.bits)
    words = [differences(row, i) for i in range(n)]

    @lru_cache(None)
    def visit(here, counts):
        if min(counts) == quota:
            assert here.bits == ''.join(str(int(d) ^ (quota % 2)) for d in row.bits)
            assert all(differences(here, i) == w[quota % len(w):] + w[:quota % len(w)]
                       for i, w in enumerate(words))
            return 1
        ways = 0
        for i, used in enumerate(counts):
            if used == quota or not ready(here.bits, i):
                continue
            w = words[i]
            assert here.marks[i] ^ int(here.bits[i]) == w[used % len(w)]
            ways += visit(here.copy(i), counts[:i] + (used+1,) + counts[i+1:])
        assert ways
        return ways

    return visit(row, (0,)*n)


def readings(row, order, i):
    """Previous mark and present mark are available only at one's own copies."""
    last = None
    for j in order:
        if j == i:
            mark = row.marks[i]
            yield mark, another_vacancy(last, mark)
            last = mark
        row = row.copy(j)


def show_vacancies():
    print('\nWhich vacancy came back?')
    a, b = '1101010', '1100010'
    p, q = tuple(map(int, '0654321')), tuple(map(int, '0623541'))
    assert [view(w, 0) for w in film(Ring(a), p*2)] == [view(w, 0) for w in film(Ring(b), q*2)]
    for row, order in ((opening(a), p), (opening(b), q), (opening(b, (0, 0, 0)), q)):
        print(' ', row.bits, 'orders of six copies each', count_orders(row, 6),
              'at zero (mark, evidence of another)', list(readings(row, order*6, 0)))


if __name__ == '__main__':
    show_vacancies()
