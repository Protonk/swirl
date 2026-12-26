"""One more addition after a checked crossing. Five and eleven without.

Prediction before testing: an odd gap can't cancel an even one. Without
the checks I expect 5 and 11 additions to separate gaps modulo eight.
Try to beat sixteen with any two fixed lengths. Only the bench inspects
the inputs, varies the routes or prepares counterexamples.
"""

from functools import lru_cache
from itertools import product
from math import gcd

from notes.underway.replay import crossed, embark
from swirl import underway as way
from . import pair


def share(a, b, i, j):
    return way.run({"a": a, "b": b}, way.paths(i, j))["leaving"]


def source(height, small, left):
    """Prepare an actual second hit. See the inverse construction in the note.

    One desk supplies the height and the small mark. A different desk
    supplies the joint. Its other output has its own road and can miss.
    """
    if height < 35 or small not in (3, 5):
        raise ValueError("Use a height of at least 35 and a mark of 3 or 5")
    p = 2 if height % 2 else 3
    k = (height-p-5)//2
    visitor = (k, p) if small == 3 else (p, k)
    here = embark((k-p-1, 1), (k-1, 1), visitor)

    # A left-writing traveller needs D on the right before contact.
    total = height-11 if left else height-13+small
    lo = (total-1)//2
    hi = total-lo

    def worker(word):
        e = small-1
        return (word-1, 1) if left else (e, word-e)

    donor = embark(worker(lo), worker(hi), (hi-lo, hi))
    end, _ = crossed(here, donor)
    expected = (2*height-small, height)
    assert end["leaving"] == (expected if left else expected[::-1])
    assert (pair.release(end) is not None) == (p == 3)
    return end


@lru_cache(None)
def coefficients(length):
    """Gap after n additions is a*height - b*small."""
    a, b = (1, 1), (1, 0)
    for _ in range(length):
        a, b = b, (a[0]+b[0], a[1]+b[1])
    return a


def equal_marks(i, j):
    """Yield marks for which some two heights give equal final gaps."""
    a, b = coefficients(i)
    c, d = coefficients(j)
    divisor = gcd(a, c)
    for x, y in product((3, 5), repeat=2):
        if (d*y-b*x) % divisor == 0:
            yield x, y


def collision(i, j):
    """Construct a tie, even with at least one unlabelled checked arrival."""
    marks = next(equal_marks(i, j), None)
    if marks is None:
        return None
    x, y = marks
    a, b = coefficients(i)
    c, d = coefficients(j)
    g = gcd(a, c)
    # a*first = c*second - d*y + b*x. Solve for the second height
    # modulo a/g, then raise it until both heights suffice.
    period = a//g
    residue = ((d*y-b*x)//g * pow(c//g, -1, period)) % period
    start = max(40, (35*a+d*y-b*x+c-1)//c)
    second = start + (residue-start) % period
    first = (c*second-d*y+b*x)//a
    # The two increments are coprime. If both heights are odd, at
    # least one becomes even and hence passes its local check.
    if first % 2 and second % 2:
        first += c//g
        second += period
    u = source(first, x, i % 2 == 0)
    v = source(second, y, j % 2 != 0)
    result = share(u["leaving"], v["leaving"], i, j)
    assert result[0] == result[1]
    return u, v, result


def shorter():
    """Every unordered fixed pair with total less than sixteen."""
    count = 0
    for total in range(16):
        for i in range(total//2+1):
            if collision(i, total-i) is None:
                raise AssertionError(f"No witness for {(i, total-i)}")
            count += 1
    return count


def show_together():
    pair.show_pair()
    a, b, _ = pair.three()
    repaired = share(a[1], b[1], 0, 1)
    print("One addition on the second paper:", repaired,
          "at the vacancy:", pair.refill(a[0], repaired))
    u, v, dead = collision(0, 1)
    print("Omit the final checks:", u, v, "one step gives", dead)
    result = share(u["leaving"], v["leaving"], 5, 11)
    resident = way.CROSS_AGAIN.fire(u)["resident"]
    print("Five and eleven:", result, "at the vacancy:", pair.refill(resident, result))
    print("Shorter fixed pairs stopped by actual deliveries:", shorter())


if __name__ == "__main__":
    show_together()
