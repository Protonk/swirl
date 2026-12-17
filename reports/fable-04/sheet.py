"""Two chairs occupied, one vacant. Then Fable's triangle, without tosses."""

from itertools import permutations, product
from math import factorial


def chairs():
    places = "ABC"
    for order in (places, places[::-1]):
        accepts = dict(zip(order, order[1:] + order[:1]))
        for opening in permutations(places):
            a, b, empty = opening
            seen = set()
            for step in range(6):
                assert (a, b) not in seen
                seen.add((a, b))
                assert empty == order[(order.index(opening[2]) + step) % 3]
                if step == 3:
                    assert (a, b, empty) == (opening[1], opening[0], opening[2])
                # Each guest can reconstruct the other seat at a delivery.
                assert set(places) - {a, empty} == {b}
                assert set(places) - {b, empty} == {a}
                assert (accepts[b] == a) != (accepts[a] == b)
                if accepts[b] != a:
                    assert accepts[b] == empty
                    a, empty = empty, a
                else:
                    assert accepts[a] == empty
                    b, empty = empty, b
            assert (a, b, empty) == opening
    print("Both orientations, all six starts. Vacancy back at three, seats exchanged.")


def previous(row):
    return tuple(x ^ y for x, y in zip(row, row[1:]))


def triangle(bottom):
    rows = [bottom]
    while len(rows[-1]) > 1:
        rows.append(previous(rows[-1]))
    return tuple(reversed(rows))


def extend(row, index, bit):
    out = [bit]
    for value in row[index:]:
        out.append(value ^ out[-1])
    for value in reversed(row[:index]):
        out.insert(0, value ^ out[0])
    return tuple(out)


def turn(sheet):
    # Put the lower left at the top. Former top goes to lower right.
    n = len(sheet)
    return tuple(tuple(sheet[n-1-j][i-j] for j in range(i + 1))
                 for i in range(n))


def strips():
    sample = triangle((0, 0, 1, 1, 1))
    assert sample[:-1] == triangle((0, 1, 0, 0))
    assert turn(sample)[-1] == (1, 0, 0, 1, 1)
    for bottom in product(range(2), repeat=5):
        sheet = triangle(bottom)
        other = tuple(1 - b for b in bottom)
        assert triangle(other)[:-1] == sheet[:-1]
        for i, j in product(range(2), repeat=2):
            x = extend(bottom, 0, i)
            y = extend(other, 0, j)
            assert all((a ^ b) == (i ^ j ^ (k % 2))
                       for k, (a, b) in enumerate(zip(x, y)))
        records = 0
        corner = sheet
        for _ in range(3):
            assert triangle(corner[-1]) == corner
            for choices in product(*(range(i + 1) for i in range(5))):
                row = ()
                for r, k in enumerate(choices):
                    row = extend(row, k, corner[r][k])
                    assert row == corner[r]
                records += 1
            corner = turn(corner)
        assert sheet == corner
        assert records == 3 * factorial(5)
    print("32 sheets. 360 choices of corner and entries each. All continuations to six checked.")


def sheets():
    # The left edge runs from Alice's corner to Dido's.
    # The r-th row starts at edge[r]. The right-hand neighbour of
    # this circle is the difference with the leftmost circle above.
    for n in range(2, 11):
        windows = [set() for _ in range(n)]
        low = n * (n + 1) // 2
        for bottom in product(range(2), repeat=n):
            sheet = triangle(bottom)
            edge = tuple(row[0] for row in sheet)
            if any(edge):
                low = min(low, sum(map(sum, sheet)))
            for a in range(1, n):
                b = n - a
                alice = sheet[a-1]
                dido = tuple(sheet[a+i][i] for i in range(b))
                windows[a].add((alice, dido))
                x, y = edge[a-1], edge[a]
                z = sheet[a][1]
                assert x ^ y == z
                before = extend(alice, 0, y)
                assert before == sheet[a] and before[1] == z
                reply = extend(dido, 0, x)
                assert reply == tuple(sheet[a-1+i][i] for i in range(b+1))
                assert reply[1] == z
                assert x == y ^ z
                if a == 2 and b == 3 and edge == (1, 0, 1, 0, 0):
                    assert sheet[-1] == (0, 0, 1, 1, 1)
                    assert (x, y, z) == (0, 1, 1)
        assert low == n and all(len(w) == 2**n for w in windows[1:])
    print("All sheets and all positive splits of 2 through 10 rows agree.")


def changes():
    # Change one digit of the left edge. Propagate by the same parity
    # law and compare the footprint to the no-carry calculation.
    for n in range(2, 34):
        for i in range(n):
            edge = tuple(int(k == i) for k in range(n))
            row = ()
            size = 0
            rows = []
            for r, bit in enumerate(edge):
                row = extend(row, 0, bit)
                rows.append(row)
                for j, value in enumerate(row):
                    left, right = i - (r-j), r - i
                    assert value == (min(left, right) >= 0 and (left & right) == 0)
                    size += value
            if n == 5 and i == 1:
                assert rows == [(0,), (1,1), (0,1,0), (0,0,1,1), (0,0,0,1,0)]
            if n == 2*i + 1 and (i & (i+1)) == 0:
                assert size == 3 ** i.bit_length()
    print("Each one-entry change of the edge, 2 through 33 rows, agrees with the carry test.")


def replies():
    # Fix the older records. For each possible x the two values of y
    # must be distinguishable. A reply valid under both x's can always
    # be sent without waiting, given the rules in the note.
    for m in (2, 3, 4):
        count = 0
        for table in product(range(m), repeat=4):
            first, second = set(table[:2]), set(table[2:])
            count += len(first) == len(second) == 2 and first.isdisjoint(second)
        assert count == (24 if m == 4 else 0)
    print("Reply alphabets 2, 3 and 4. Working tables 0, 0 and 24.")


if __name__ == "__main__":
    chairs()
    strips()
    sheets()
    changes()
    replies()
