"""Read the bearings without a browser or an installed Toromi."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import runpy
import unittest


path = Path(__file__).resolve().parents[1] / 'figures/starry-night/certificate.py'
spec = spec_from_file_location('night', path)
night = module_from_spec(spec)
spec.loader.exec_module(night)


class SameSky(unittest.TestCase):
    def test_travelling_copy(self):
        pack = runpy.run_path(str(path.with_name('pack.py')))
        page = pack['OUTPUT'].read_text(encoding='utf8')
        self.assertEqual(page, pack['standalone']())
        self.assertEqual(page.count('<button '), 2)
        self.assertIn('Reset generation', page)
        self.assertIn('<span>Play</span>', page)
        self.assertNotIn('Reorient to hidden star', page)
        self.assertNotIn('pointermove', page)
        self.assertNotIn('<script src=', page)
        self.assertEqual(path.with_name('passage.js').read_text(encoding='utf8'), night.passage_js())
        record = night.passage_js(night.FINE_JOINT, 4096)
        self.assertEqual(path.with_name('fine-passage.js').read_text(encoding='utf8'), record)
        self.assertIn(record, page)

    def test_exposure_addresses(self):
        night.check_bounds()
        for bad in ((-1, 1), (512, 1), (0, 0), (0, -2049)):
            with self.assertRaises(ValueError):
                night.at(100, bad)

    def test_clock(self):
        ticks = night.clock_ticks()
        self.assertEqual([ticks[i] for i in [0, 105, 126, 255]], [0, 167, 198, 378])
        self.assertEqual(len(set(ticks)), 256)
        # A shared direction need not point to a shared mark.
        for n in range(256):
            self.assertNotEqual(night.at(n, (198, 1312)), night.at(n, (198, -736)))
            self.assertEqual(night.minus(night.at(n, (198, 1312)), night.at(n, (198, -736))),
                             night.minus(night.at(0, (198, 288)), night.at(0, (198, -1760))))

    def test_wrong_seat(self):
        eye, hand = (198, 288), (198, 1312)
        record = dict(model='swirl/night/1', unit='turn / 1073741824', xyErrorBelow=13,
                      view=dict(eye=dict(thread=198, j=288),
                                track=dict(address=dict(thread=198, j=1312), clock=True)),
                      range=dict(first=126, last=105), clock=night.clock_ticks()[105:127][::-1],
                      readings=[dict(n=n, weights=night.weights(n), eye=night.at(n, eye),
                                     mark=night.at(n, hand)) for n in range(126, 104, -1)])
        night.check_record(record)
        # Keep the entire direction record, exchange both addresses, leave
        # the reported positions alone. The witness must now fail.
        record['view']['eye']['j'] -= 2048
        record['view']['track']['address']['j'] -= 2048
        with self.assertRaisesRegex(ValueError, "wrong positions"):
            night.check_record(record)

    def test_two_clocks_and_the_return(self):
        night.check_relay_clock()
        self.assertEqual(night.clock_face("relay", True)[57:59], [(155,-59), (158,-59)])
        for (eye, hand), mark, count in zip(night.HANDS, [800, -1248], [2, 4]):
            mid = night.relay(eye, hand)
            self.assertEqual(mid, (198, mark))
            self.assertEqual(mid, night.relay(hand, eye))
            self.assertEqual(len(night.senders(eye, hand)), count)
        # This sender uses the very same relay throughout. Its return
        # horizontal coordinate is odd on both readings.
        other = night.clock_face("relay", True, ((198, 288), (317, 256)))
        self.assertEqual(other[57:59], [(181,-23), (183,-23)])

    def test_road_opens(self):
        eye, source = (198, 288), (198, 395)
        self.assertIsNone(night.relay(eye, (198, -288)))  # missing crossing
        self.assertIsNone(night.relay(eye, night.SEATS[1]))  # same layer
        self.assertIsNone(night.relay(eye, (504, 1)))  # odd difference
        mid = night.relay(eye, source)
        self.assertEqual(mid, (461, 1366))
        def address(p):
            return dict(thread=p[0], j=p[1])

        view = dict(eye=address(eye), road="relay",
                    track=dict(address=address(source), relay=address(mid)))
        record = dict(model="swirl/night/2", unit="turn / 1073741824", xyErrorBelow=13,
                      view=view, range=dict(first=57, last=58), readings=[
                          dict(n=n, weights=night.weights(n), eye=night.at(n, eye),
                               mark=night.at(n, source), relay=night.at(n, mid), open=(n == 58))
                          for n in (57,58)])
        night.check_record(record)
        record['readings'][0]['open'] = True
        with self.assertRaisesRegex(ValueError, "wrong positions"):
            night.check_record(record)
        record['readings'][0]['open'] = False
        view['track']['relay']['j'] += 1
        with self.assertRaisesRegex(ValueError, "wrong relay"):
            night.check_record(record)

    def test_hidden_star(self):
        def pair(j):
            return (198, j), (319, j)

        def cross(x, y):
            return tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3))

        eyes = pair(288)
        self.assertIsNone(night.relay(*eyes))
        self.assertIsNone(night.relay(*eyes[::-1]))
        for eye in eyes:
            for sender, mid in ((1312, 800), (-1550, -631)):
                self.assertEqual(tuple(night.relay(eye, p) for p in pair(sender)), pair(mid))
        for n in range(256):
            def positions(j):
                return tuple(night.at(n, p) for p in pair(j))

            for j, multiple in ((288, 9), (800, 25), (1312, 41)):
                self.assertEqual(night.minus(*positions(j)),
                                 tuple(multiple*2048*x for x in (-2603, 486, 0)))
            baseline = night.minus(*positions(288))
            for eye in positions(288):
                for sender, mid in ((1312, 800), (-1550, -631)):
                    for s, m in zip(positions(sender), positions(mid)):
                        self.assertTrue(night.passes(eye, m, s))
                for layers in ((800, -631), (1312, -1550)):
                    planes = [cross(*(night.minus(p, eye) for p in positions(j))) for j in layers]
                    pole = cross(*planes)
                    self.assertEqual(not any(pole), n == 0)
                    self.assertEqual(cross(pole, baseline), (0, 0, 0))

    def test_one_source(self):
        forward = night.path_to(night.EYES[0], night.JOINT)
        self.assertEqual(forward, ((198, 288), (402, 799), (70, 572), (166, 799), (319, 288)))
        self.assertEqual(night.path_to(night.EYES[1], night.JOINT), forward[::-1])
        path = night.path_to(night.EYES[0], (10, 1790))
        a, b = (night.trace(n, path) for n in (52, 51))
        self.assertEqual(a['turns'], [True, True, True])
        self.assertEqual(b['turns'], [True, False, True])

        def address(p):
            return dict(thread=p[0], j=p[1])

        record = dict(model='swirl/night/3', unit='turn / 1073741824', xyErrorBelow=13,
                      view=dict(eye=address(path[4]), road='source',
                                track=dict(address=address(path[2]), relay=address(path[3]))),
                      path=list(map(address, path)), range=dict(first=52, last=51), readings=[a,b])
        night.check_record(record)
        b['turns'][1] = True
        with self.assertRaisesRegex(ValueError, 'wrong positions or bends'):
            night.check_record(record)

    def test_more_strands_change_the_road(self):
        eye, star = night.EYES
        for count, expected in [(512, 256), (1024, 53), (2048, 0), (4096, 0)]:
            road = night.path_to(eye, night.JOINT, count)
            self.assertEqual(sum(all(night.trace(n, road, count)['turns'])
                                 for n in range(256)), expected)
        self.assertIsNone(night.relay(eye, star, 4096))
        road = night.path_to(eye, night.FINE_JOINT, 4096)
        self.assertEqual(road, (star, (1411, 397), (2088, 1174), (1345, 397), eye))
        self.assertEqual(road[::-1], night.path_to(star, night.FINE_JOINT, 4096))
        for source, middle in [(998, 643), (2046, 1167)]:
            for thread, _ in night.EYES:
                sender = (thread, source)
                relay = night.relay(eye, sender, 4096)
                self.assertEqual(relay, (thread, middle))
                for n in range(256):
                    self.assertTrue(night.passes(*(night.at(n, q, 4096)
                                                  for q in (eye, relay, sender))))

    def test_two_stores_on_one_path(self):
        self.assertEqual(self.rounding_intrusions(night.JOINT, 512),
                         [84,104,110,139,182,186,206,211])
        self.assertEqual(len(self.rounding_intrusions(night.FINE_JOINT, 4096)), 10)

    def rounding_intrusions(self, joint, count):
        # Solve with exact fractions. A displacement difference has error
        # strictly below 1 in each coordinate. Bound the inverse row sums.
        p = night.path_to(night.EYES[0], joint, count)
        lo, hi = (night.at(0, q, count)[2] // night.PITCH for q in p[:2])
        table = night.sines()

        def row(h, k):
            return [table[(h*i+k) % night.N] for i in (1,2)]

        first = [row(lo, t) for t in (0, night.N//4)]
        last = [row(hi, t) for t in (0, night.N//4)]
        (a, c), (b, d) = [night.minus(i, j) for i,j in zip(last, first)]
        factor = night.F(night.SCALE, a*d-b*c)
        self.assertLess(abs(factor)*max(abs(a)+abs(b), abs(c)+abs(d)), 1)

        def stored(r, weights):
            return night.nearest(night.dot(r, weights), night.SCALE)

        missed = []
        for n, (x,y) in enumerate(night.changes(joint, count)):
            u, v = factor*(x*d-y*c), factor*(y*a-x*b)
            if [round(u), round(v)] != night.weights(n):
                missed.append(n)
            fits = []
            for i in range(int(u)-1, int(u)+2):
                for j in range(int(v)-1, int(v)+2):
                    delta = [stored(r, (i,j)) - stored(s, (i,j)) for r,s in zip(last, first)]
                    if delta == [x,y]:
                        fits.append([i,j])
            self.assertEqual(fits, [night.weights(n)])
        return missed
