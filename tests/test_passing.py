"""Replay In Passing on the original two-integer slips, including every pass."""

import hashlib
import heapq
import json
from collections import Counter
from itertools import count
from pathlib import Path
import unittest

from swirl.after_you import move
from swirl.openwork import LEAD, UNIT, draws
from swirl.tables import arrive


def trial():
    draws_for_film = draws()
    serial, queue = count(), []
    addresses, tables = {}, {}
    hundredth = UNIT // 100

    def send(date, slip):
        heapq.heappush(queue, (date, next(serial), slip))

    def delay(base, spread):
        return base*hundredth + spread*next(draws_for_film)

    e, y = 8, 5
    for i in range(1100):
        tables[e] = None
        addresses[e] = i
        left = 100*next(draws_for_film) < 84*hundredth
        slip = (e-y, y) if left else (y, e-y)
        arrive(slip, tables)
        if e == 55:
            send(0, slip[::-1])
        e, y = 2*e+y, e+y

    def travel(date, slip):
        assert sum(slip) not in addresses
        send(date + delay(115, 78), move(slip))

    digest = hashlib.sha256()
    counts = Counter()
    first = {}
    while queue and queue[0][0] <= 1200*UNIT:
        date, _, slip = heapq.heappop(queue)
        e = sum(slip)
        index = addresses[e]
        first.setdefault(index, date)
        present = e in tables
        free = arrive(slip, tables, split=True)
        if not present:
            action = 'pass'
            travel(date, free[0])
        elif not free:
            action = 'wait'
        elif len(free) == 1:
            action = 'spent'
        else:
            action = 'cut'
            a, b, away = free
            assert sum(a) not in addresses
            send(date + delay(255, 340), move(a))
            send(date + delay(170, 480), b)
            travel(date + LEAD, away)
        side = -1 if slip[0] < slip[1] else 1
        digest.update(f'{date} {index} {side} {action}\n'.encode('ascii'))
        counts[action] += 1
    return dict(addresses=len(first), actions=counts, digest=digest.hexdigest())


class PassingTests(unittest.TestCase):
    def test_twenty_minutes(self):
        record = json.loads(Path(__file__).with_name('passing.json').read_text())
        self.assertEqual(trial(), record)
