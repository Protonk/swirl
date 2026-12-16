"""Independent check of the covered dial behind One bell, two observers.

Run python3 -m growth.gibbs. One old tick is 1/N turn. All decisions use
integer intervals. The analog bench does not drive forwarding in the post.

Write g = J(1/2-x) + h on 0 < x < 1 with J = 1/(2 log 2). The remainder
joins continuously. Its derivative has total variation 3J including the
seam, so |h_hat(n)| <= 3J/(4 pi^2 n^2) by two integrations by parts.
Sampling h on Q roots adds coefficients of indices n+lQ for nonzero l.
For 1 <= n <= N, |n+lQ| >= |l|(Q-N). Sum both signs of l and use
sum 1/l^2 = pi^2/6 for l >= 1. The error per coefficient is bounded by
J/(4(Q-N)^2). Both signs of n together cost E = N*J/(2(Q-N)^2) in the
trace. The mean of g is exactly zero. Box averaging cannot increase E.

In old ticks the second derivative of the full trace is bounded by
2 sum_{n=1}^N (2 pi n/N)^2 ( J/(2 pi n) + 3J/(4 pi^2 n^2) )
= 2 pi J (1+1/N) + 6J/N < 4.6. This holds for every box mean as well.
Over a cell of length d, linear interpolation costs at most 4.6 d^2/8.
Check ONE knock crossing the SAME mark at both ends of each phase cell.
"""

from fractions import Fraction as F
from functools import lru_cache

N, Q, H = 512, 8192, 128   # H subdivisions per old tick
R = N * H
D = 10**26                 # integer endpoints in units of 1/D


def ceil(p, q):
    return -((-p)//q)


def enclose(x, y=None):
    if y is None:
        y = x
    return x.numerator*D//x.denominator, ceil(y.numerator*D, y.denominator)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def sub(a, b):
    return a[0]-b[1], a[1]-b[0]


def times(a, k):
    assert k >= 0
    return a[0]*k, a[1]*k


def divide(a, k):
    assert k > 0
    return a[0]//k, ceil(a[1], k)


def reciprocal(a):
    assert a[0] > 0
    return D*D//a[1], ceil(D*D, a[0])


def mul(a, b):
    x, y = a
    s, t = b
    p = x*s, x*t, y*s, y*t
    return min(p)//D, ceil(max(p), D)


def atan_inv(q):
    p = sum(F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(24))
    return enclose(p, p+F(1, 49*q**49))


# Machin's identity and twice atanh(1/3), with geometric tail bound.
zero, one = enclose(0), enclose(1)
pi = sub(times(atan_inv(5), 16), times(atan_inv(239), 4))
p = sum(F(2, (2*k+1)*3**(2*k+1)) for k in range(32))
log2 = enclose(p, p+F(2, 65*3**65)*F(9, 8))
J = reciprocal(times(log2, 2))
A, B = sub(J, one), sub(times(J, 2), one)
E = divide(times(J, N), 2*(Q-N)**2)[1]
assert 10*(2*mul(pi, J)[1]*(N+1)+6*J[1]) < 46*N*D
bend = ceil(46*D, 80*H**2)
angle = divide(times(pi, 2), R)


def trig(first, step=angle):
    """Cosine (0) or sine (1) of one grid step. Enclose the alternating tail."""
    assert 0 <= step[0] <= step[1] <= D
    t = one if first == 0 else step
    total = zero
    for k in range(8):
        total = add(total, t) if k % 2 == 0 else sub(total, t)
        m = first+2*k
        t = divide(mul(mul(t, step), step), (m+1)*(m+2))
    return total[0], total[1]+t[1]


def product(a, b):
    x, y = a
    s, t = b
    return sub(mul(x, s), mul(y, t)), add(mul(x, t), mul(y, s))


@lru_cache(None)
def roots():
    step = trig(0), trig(1)
    values = [(one, zero)]
    for _ in range(1, R):
        values.append(product(values[-1], step))
    return values


def fft(data, sign):
    if len(data) == 1:
        return data
    a = fft(data[::2], sign)
    b = fft(data[1::2], sign)
    step = sign*(R//len(data))
    grid = roots()
    c = [product(x, grid[(i*step) % R]) for i, x in enumerate(b)]
    return ([(add(x, s), add(y, t)) for (x, y), (s, t) in zip(a, c)] +
            [(sub(x, s), sub(y, t)) for (x, y), (s, t) in zip(a, c)])


@lru_cache(None)
def remainder():
    samples = []
    for j in range(Q):
        g = sub(divide(times(J, 2*Q), Q+j), one)
        h = sub(g, mul(J, enclose(F(1, 2)-F(j, Q))))
        samples.append((h, zero))
    return fft(samples, -1)[:N+1]


def spectrum(width):
    """Restore the sawtooth and multiply by sinc(pi n width/N)."""
    a = [(zero, zero)]
    for n, (x, y) in enumerate(remainder()[1:], 1):
        v = mul(J, reciprocal(times(pi, 2*n)))
        real, imag = divide(x, Q), sub(divide(y, Q), v)
        index = F(width)*H*n/2
        assert index.denominator == 1
        j = int(index)
        weight = mul(roots()[j % R][1], reciprocal(times(angle, j))) if j else one
        a.append((mul(real, weight), mul(imag, weight)))
    return a


def lap(width, phase):
    """All 1024 trailing means. Twice the real part includes negative modes."""
    a = spectrum(width)
    j = H*(F(phase)-F(width)/2)
    assert int(j) == j
    b = [product(c, roots()[(n*int(j)) % R]) for n, c in enumerate(a)]
    y = fft(b+[(zero, zero)]*(2*N-len(b)), +1)
    return [(2*x[0]-E, 2*x[1]+E) for x, _ in y]


def covers(width, both=False):
    """Lower bound on the best excess for an arbitrary angular offset."""
    a, grid = spectrum(width), roots()
    half = int(H*F(width)/2)

    def at(j):
        j -= half
        lo = hi = 0
        for n, (r, i) in enumerate(a):
            x, y = grid[(j*n) % R]
            v = sub(mul(x, r), mul(y, i))
            lo += v[0]
            hi += v[1]
        return 2*lo-E, 2*hi+E

    ends = [k*(H//2) for k in (-2, -1, 1, 2, 3)]
    if both:
        # Opening here moves the ending phase by 1/4 modulo a half tick.
        assert width == F(5, 4)
        ends += [p+H//4 for p in ends]
    candidates = []
    for end in ends:
        y = [at(end+j) for j in range(H//2+1)]
        candidates.append([max(A[0]-max(u[1], v[1]), min(u[0], v[0])-B[1])
                           for u, v in zip(y, y[1:])])
    return min(map(max, zip(*candidates)))-bend


def verdict(y):
    if y[1] < A[0] or y[0] > B[1]:
        return 1
    assert A[1] < y[0] and y[1] < B[0], "uncertain comparison"
    return 0


def check():
    print("Guaranteed excess in millionths, rounded down")
    for w, lower in ((F(1, 2), 9000), (F(1), 1600), (F(3, 2), 800), (F(5, 4), 6800)):
        both = w == F(5, 4)
        margin = covers(w, both)
        assert margin*10**6 > lower*D
        print(" ", w, "both" if both else "closing", margin*10**6//D)

    t, w = F(3, 8), F(5, 4)
    short, opening, long = lap(w, t), lap(w, t+w), lap(2*w, t)
    assert sum(map(verdict, short)) == 0 and sum(map(verdict, opening)) == 4
    assert sum(map(verdict, long)) == 1 and verdict(long[5]) == 1
    gap = min(min(lo-A[1], B[0]-hi) for lo, hi in short)
    assert gap*10**6 > 750*D
    print("At phase 3/8 the closing reader misses by at least", gap*10**6//D, "millionths.")
    print("Doubling the width gives one flash at", t+2*w)
    assert opening[0][0] > B[1] and short[5][1] < B[0] and long[5][0] > B[1]
    for name, x in (("first half", opening[0]), ("second half", short[5]),
                    ("together", long[5]), ("upper mark", B)):
        print(" ", name, "in millionths", x[0]*10**6//D, "to", ceil(x[1]*10**6, D))


if __name__ == "__main__":
    check()
