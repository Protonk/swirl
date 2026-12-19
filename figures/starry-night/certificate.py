"""Check the sky with integer intervals, optionally against Toromi and the browser."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import isqrt
from pathlib import Path
import subprocess
import sys

N, UNIT, SCALE, PHASE = 65536, 1 << 30, 1 << 24, 10880
PITCH = UNIT // N
TAU = 6283185307179586476925286766559
DEN = 10**30
SEATS = [(198, 288), (239, 1536), (198, -1760)]


def check(ok, what):
    if not ok:
        raise ValueError(what)


def nearest(a, b):
    """Round a/b, taking the upper neighbour on ties."""
    return (2 * a + b) // (2 * b)


def check_tau():
    def atan(q):
        part = sum(F((-1)**i, (2*i + 1) * q**(2*i + 1)) for i in range(24))
        return part, part + F(1, 49 * q**49)

    a, b = atan(5)
    c, d = atan(239)
    check(TAU < DEN * (32*a - 8*d) < DEN * (32*b - 8*c) < TAU + 1, "Machin interval")


@lru_cache(None)
def sines():
    """Independent of the browser's square roots. Rotate an interval N times."""
    check_tau()
    # sin/cos of a single small positive angle. The next term bounds the
    # alternating remainder. Both functions change by at most the angle error.
    eps = F(1, DEN*N)
    x = TAU * eps
    s = x - x**3/6 + x**5/120 - x**7/5040
    c = 1 - x**2/2 + x**4/24 - x**6/720
    Q = 10**36

    def enclose(a, tail):
        return int(Q*(a-eps)), int(Q*(a+tail+eps))+1

    sin1 = enclose(s, x**9/362880)
    cos1 = enclose(c, x**8/40320)

    def product(low, high, positive):
        a, b = positive
        return (low * (a if low >= 0 else b) // Q,
                -((-high * (b if high >= 0 else a)) // Q))

    # In the first quadrant the exact sine is nonnegative.
    sl = sh = 0
    cl = ch = Q
    quarter = []
    for j in range(N//4 + 1):
        lower = nearest(max(0, sl) * UNIT * DEN, Q*(TAU+1))
        upper = nearest(sh * UNIT * DEN, Q*TAU)
        check(lower == upper, f"unsettled sine at {j}")
        quarter.append(lower)
        a, b = product(sl, sh, cos1)
        d, e = product(cl, ch, sin1)
        f, g = product(cl, ch, cos1)
        h, i = product(sl, sh, sin1)
        sl, sh, cl, ch = a+d, b+e, f-i, g-h
    half = quarter + quarter[-2:0:-1]
    return half + [-a for a in half]


@lru_cache(None)
def thread(i):
    k = i % 17
    u, v = i*7 % 31 - 15, i*3 % 29 - 14
    x, y = (k+5)*11 % 17 - 8, (k+1)**2 % 17 - 8
    a = F(3*x, 34) + F(u**3, 25000)
    b = F(3*y, 44) + F(51*v**3, 1097600)
    h = (8 + 768 * F(i*13 % 32, 32)**3) * F(3 + (k+4)**2 % 17, 16)
    return [nearest(t.numerator, t.denominator) for t in (h, PITCH*a, PITCH*b)]


def weights(n):
    q = F(256-n, 256)
    return [nearest(t.numerator * SCALE, t.denominator)
            for t in (F(27, 20)*(1-q), F(9, 20)*(1-q**4))]


def at(n, address, count=512):
    i, j = address
    check(all(type(t) is int for t in (i, j, n)) and
          0 <= i < count and 0 < abs(j) <= 2048 and 0 <= n < 256, "bad address")
    stride, x, y = thread(i)
    h = j * stride
    l = PHASE + h
    a, b = weights(n)
    table = sines()

    def move(offset):
        return nearest(a*table[(l+offset) % N] + b*table[(2*l+offset) % N], SCALE)

    return [x*h + move(0), y*h + move(N//4), PITCH*l]


def check_bounds():
    table = sines()
    peak = max(map(abs, table))
    # Per horizontal coordinate, in units of a tick of the output lattice.
    error = F(1, 2) + F(9, 10) + F(peak, SCALE)
    check(error < 13, "position enclosure")
    threads = [thread(i) for i in range(4096)]
    check(len({(x,y) for _,x,y in threads[:512]}) == 512, "duplicate original direction")
    check(len({(x,y) for _,x,y in threads}) == 3952, "changed direction count")
    check(len(set(map(tuple, threads))) == 4096, "duplicate marked strand")
    for h, x, y in threads:
        check(0 < h <= 1024 and max(abs(x),abs(y)) < PITCH, "thread bounds")
    for n in range(256):
        a, b = weights(n)
        check((a+b)*peak < 2**53, "product must be an exact JS integer")
    points = [at(0, p) for p in SEATS]
    check(len({p[2] % UNIT for p in points}) == 1, "different phases")
    check(points[0][2]-points[2][2] == UNIT and points[1][2] == points[0][2]
          and points[1][1] != points[0][1], "degenerate camera")
    print("65,536 angles, 4,096 strands, 256 readings. Horizontal error < 13 / 2^30 turns.")


def minus(a, b):
    return tuple(x-y for x, y in zip(a, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def relay(eye, source, count=512):
    """Enumerate the whole halfway layer in integers, independently of roads.js."""
    a, b = at(0, eye, count), at(0, source, count)
    if a[2] == b[2]:
        return None
    twice = (a[2]+b[2]) // PITCH - 2*PHASE
    candidates = []
    for i in range(count):
        stride, x, y = thread(i)
        j, rem = divmod(twice, 2*stride)
        if rem == 0 and 0 < abs(j) <= 2048:
            d = (twice*x-a[0]-b[0])**2 + (twice*y-a[1]-b[1])**2
            candidates.append((d, (i, j)))
    candidates.sort()
    if not candidates or (len(candidates)>1 and candidates[0][0] == candidates[1][0]):
        return None
    return candidates[0][1]


def passes(eye, mid, source):
    return dot(minus(mid, eye), minus(source, mid)) > 0


EYES = ((319, 288), (198, 288))
JOINT = (70, 572)
FINE_JOINT = (2088, 1174)


def path_to(eye, joint, count=512):
    """Two ordinary roads, written in order of travel from the other seat."""
    check(eye in EYES, "unknown seat")
    source = EYES[1 - EYES.index(eye)]
    first, last = relay(source, joint, count), relay(eye, joint, count)
    check(first and last, "missing relay")
    return source, first, joint, last, eye


def trace(n, path, count=512):
    points = [at(n, mark, count) for mark in path]
    turns = [passes(*points[i:i+3]) for i in range(3)]
    return dict(n=n, points=points, turns=turns)


def changes(joint=JOINT, count=512):
    """Changes in one calibrated sight, independently read from both ends."""
    path = path_to(EYES[0], joint, count)
    base = trace(0, path, count)['points']
    result = []
    for n in range(256):
        row = trace(n, path, count)
        check(all(row['turns']), f"calibration path closed on {n}")
        p = row['points']
        left, right = [minus(minus(p[j], p[k]), minus(base[j], base[k]))
                       for j, k in ((1, 0), (3, 4))]
        check(left == right and left[2] == 0, "sights disagree")
        result.append(list(left[:2]))
    return result


def passage_js(joint=JOINT, count=512):
    rows = changes(joint, count)
    pairs = [json.dumps(row, separators=(',', ':')) for row in rows]
    body = ',\n'.join('  ' + ', '.join(pairs[i:i+4]) for i in range(0, len(pairs), 4))
    return ("// Generated by certificate.py --write-passage. Changes in the first leg\n"
            "// of the path through the indicated joint, in units of 2^-30 turns.\n"
            f"const Passage = {{count:{count}, joint:{{thread:{joint[0]},j:{joint[1]}}}, rows:[\n"
            + body + "\n]};\n"
            "if (typeof module !== 'undefined') module.exports = Passage;\n")


HANDS = ((SEATS[0], (198, 1312)), (SEATS[2], (198, -736)))


@lru_cache(None)
def senders(eye, source):
    """All senders with the same relay and the same history of admission."""
    mid = relay(eye, source)
    if not mid:
        return []
    h = thread(source[0])[0]*source[1]

    def flags(p):
        return [passes(at(n, eye), at(n, mid), at(n, p)) for n in range(256)]

    target = flags(source)
    result = []
    for i in range(512):
        j, rem = divmod(h, thread(i)[0])
        if not rem and 0 < abs(j) <= 2048 and relay(eye, (i, j)) == mid:
            if flags((i, j)) == target:
                result.append((i, j))
    return result


@lru_cache(None)
def clock_face(road, back=False, pair=None):
    """All two-coordinate codes. Check the whole error box in both seats."""
    eye, side, rear = SEATS
    f = minus(at(0, eye), at(0, rear))
    g = minus(at(0, side), at(0, eye))
    ff, fg = dot(f, f), dot(f, g)
    r = [ff*x - fg*y for x, y in zip(g, f)]
    u = [f[(i+1)%3]*g[(i+2)%3] - f[(i+2)%3]*g[(i+1)%3] for i in range(3)]
    if back:
        f, r = ([-x for x in v] for v in (f, r))

    def code(ray, axis):
        depth = dot(f, ray)
        check(depth > 0, "clock behind the frame")
        x = -512 * dot(axis, ray)
        a, b = x*x * ff, depth*depth * dot(axis, axis)
        k = isqrt(a // b)
        check(4*a != (2*k+1)**2 * b, "clock on rounding boundary")
        return (1 if x >= 0 else -1) * (k + (4*a > (2*k+1)**2 * b))

    paths = []
    for start, end in ((pair,) if pair else HANDS):
        if back:
            start, end = end, start
        mid = relay(start, end) if road == 'relay' else end
        check(mid is not None, "missing clock road")
        paths.append((start, mid, end))
    face = []
    for n in range(256):
        rays = []
        for start, mid, end in paths:
            a, m, b = (at(n, p) for p in (start, mid, end))
            first, last = minus(m, a), minus(b, m)
            if road == 'relay':
                # Bound the dot product error even with independent leg errors.
                error = 26*sum(abs(x) for x in first[:2]+last[:2]) + 2*26**2
                check(dot(first, last) > error, "clock road may close")
            rays.append(first)
        check(len(set(rays)) == 1, "two bearings disagree")
        x, y, z = rays[0]
        corners = {tuple(code((x+i, y+j, z), axis) for axis in (r,u))
                   for i in (-26, 26) for j in (-26, 26)}
        check(len(corners) == 1, f"ambiguous clock at {road} {n}")
        face.append(corners.pop())
    return face


def clock_ticks():
    ticks = [x for x, y in clock_face('direct')]
    check(all(a < b for a, b in zip(ticks, ticks[1:])), "repeated clock mark")
    return ticks


def check_relay_clock():
    face, opposite = clock_face('relay'), clock_face('relay', True)
    check(len(set(x for x, y in face)) == 225, "horizontal count")
    check(len(set(face)) == 255 and face[57] == face[58] == (27, -78), "clock collision")
    check(len(set(opposite)) == 256, "reverse clock collision")
    check(len({(a, b[0] % 2) for a, b in zip(face, opposite)}) == 256, "return bit")
    print(f"Relay dates 57 and 58 share {face[57]}. Seen back along the road: {opposite[57:59]}.")
    for pair in HANDS:
        for source in senders(*pair):
            check(clock_face('relay', False, (pair[0], source)) == face, "different bearing")


def check_toromi(root):
    """At all stops compare the *full* Fourier RHS with the exact time derivative."""
    path = Path(root) / 'experiments' / 'fourier.py'
    spec = spec_from_file_location("toromi_fourier", path)
    toromi = module_from_spec(spec)
    spec.loader.exec_module(toromi)
    for n in range(256):
        q = F(256-n, 256)
        field, derivative = {}, {}
        for k, amplitude in ((1, F(27, 20)), (2, F(9, 5))):
            basis = toromi.real_pair((0, 0, k), (toromi.C(0, F(-1, 2)),
                                                  toromi.C(F(1, 2)), toromi.C()))
            field.update(toromi.scale(amplitude * q**(k*k), basis))
            derivative.update(toromi.scale(-k*k * amplitude * q**(k*k), basis))
        check(toromi.advection(field, field, projected=False) == {}, "advection")
        check(toromi.rhs(field) == derivative, f"residual at stop {n}")
    print("Toromi full Fourier RHS: zero residual at all 256 stops.")


def check_browser(node):
    """Compare the address factors, including all rounded sine entries."""
    here = Path(__file__).resolve().parent
    check((here / 'passage.js').read_text(encoding='utf8') == passage_js(), "different passage")
    check((here / 'fine-passage.js').read_text(encoding='utf8') ==
          passage_js(FINE_JOINT, 4096), "different fine passage")
    js = json.loads(subprocess.check_output([node, str(here / 'check.cjs'), '--factors']))
    check(js['sines'] == sines(), 'browser sines')
    check(js['threads'] == [thread(i) for i in range(512)], 'browser threads')
    check(js['fineThreads'] == [thread(i) for i in range(4096)], 'browser strands')
    check(js['fineWeights'] == [weights(n) for n in range(256)], 'fine coefficients')
    check(js['weights'] == [weights(n) for n in range(256)], 'browser weights')
    check(js['seats'] == [[at(n, p) for p in SEATS] for n in range(256)], 'browser camera')
    check(js['clock'] == clock_ticks(), 'browser clock')
    for road in ('direct', 'relay'):
        for back in (False, True):
            codes = [list(x) for x in clock_face(road, back)]
            check(js[road][back] == codes, f'bad {road} clock, back={back}')
    print("Browser and integer checker agree on every factor, seat and clock face.")


def check_record(record):
    """Reconstruct the marks and gate on each reading, including older direct records."""
    if record['model'] == 'swirl/night/3':
        check(record['unit'] == 'turn / 1073741824' and record['xyErrorBelow'] == 13,
              "different units")
        def address(p):
            return p['thread'], p['j']

        view = record['view']
        check(view['road'] == 'source', "wrong instrument")
        path = path_to(address(view['eye']), address(view['track']['address']))
        check(tuple(map(address, record['path'])) == path and
              address(view['track']['relay']) == path[3], "wrong path")
        a, b = record['range']['first'], record['range']['last']
        check(0 <= a <= 255 and 0 <= b <= 255, "bad range")
        step = 1 if a <= b else -1
        expected = [trace(n, path) for n in range(a, b+step, step)]
        check(record['readings'] == expected, "wrong positions or bends")
        print(f"All {len(expected)} readings agree (one star, three bends).")
        return
    legacy = record['model'] == 'swirl/night/1'
    check((legacy or record['model'] == 'swirl/night/2') and
          record['unit'] == 'turn / 1073741824' and record['xyErrorBelow'] == 13,
          "different model")
    view = record['view']
    track = view['track']
    road = view.get('road', 'direct' if legacy else None)
    check(road in ('direct', 'relay') and (not legacy or road == 'direct'), "bad road")
    eye = view['eye']['thread'], view['eye']['j']
    mark = track['address']['thread'], track['address']['j']
    first, last = record['range']['first'], record['range']['last']
    check(type(first) is int and type(last) is int and min(first,last) >= 0
          and max(first,last) < 256 and eye != mark, "bad selection")
    mid = relay(eye, mark) if road == 'relay' else None
    if road == 'relay':
        check(mid and track.get('relay') == dict(thread=mid[0], j=mid[1]), "wrong relay")
    else:
        check(track.get('relay') is None, "unexpected relay")
    step = 1 if last >= first else -1
    expected = []
    for n in range(first, last+step, step):
        row = dict(n=n, weights=weights(n), eye=at(n, eye), mark=at(n, mark))
        if mid:
            row['relay'] = at(n, mid)
            row['open'] = passes(row['eye'], row['relay'], row['mark'])
        expected.append(row)
    check(expected == record["readings"], "wrong positions or schedule")
    if "clock" in record or track.get("clock"):
        back = track.get("back", False)
        start, end = (mark, eye) if back else (eye, mark)
        hand = dict(HANDS).get(start)
        check(hand and (end == hand or (not legacy and end in senders(start, hand))), "wrong hand")
        table = clock_ticks() if legacy else [
            list(pair) for pair in clock_face(road, back, (start, end))]
        check(record.get("clock") == [table[item["n"]] for item in expected],
              "wrong direction code")
    print(f"All {len(expected)} readings agree ({road}).")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--toromi', type=Path, help="Toromi checkout")
    parser.add_argument('--node', help="Node executable for cross-checking the viewer")
    parser.add_argument('--record', type=Path, help="JSON from Save record")
    parser.add_argument('--write-passage', action='store_true', help="Regenerate both passage records")
    args = parser.parse_args()
    sys.dont_write_bytecode = True
    check_bounds()
    print(f"Two seats, two hands, {len(clock_ticks())} distinct common direction codes.")
    check_relay_clock()
    if args.write_passage:
        Path(__file__).with_name('passage.js').write_text(passage_js(), encoding='utf8')
        Path(__file__).with_name('fine-passage.js').write_text(
            passage_js(FINE_JOINT, 4096), encoding='utf8')
    if args.toromi:
        check_toromi(args.toromi)
    if args.node:
        check_browser(args.node)
    if args.record:
        check_record(json.loads(args.record.read_text()))
