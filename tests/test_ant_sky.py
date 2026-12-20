"""Independently count one light before any bearings go on the plate."""
from pathlib import Path
import runpy
import unittest

N = 2048
HERE = Path(__file__).resolve().parents[1] / "figures" / "ant-sky"


def positions():
    wave = []
    for sign in (1, -1):
        y = 0
        for step in range(1023, -1024, -2):
            wave.append(y)
            y += sign * step
    return [(wave[(512+3*k) % N], wave[5*k % N]) for k in range(N)]


ROAD = positions()


def seen(eye):
    """Slot 42 covers [41.5, 42.5) on the first edge of the diamond."""
    x, y = ROAD[eye]
    for d in range(1, N):
        a, b = ROAD[(eye+d) % N]
        dx, dy = a-x, b-y
        if dx <= 0 or not 83*(dx+dy) <= 128*dy < 85*(dx+dy):
            continue
        road = [ROAD[(eye+n*d) % N] for n in range(4, -1, -1)]
        legs = [(u-x0, v-y0) for (x0, y0), (u, v) in zip(road, road[1:])]
        if all(r*t + s*w > 0 for (r, s), (t, w) in zip(legs, legs[1:])):
            yield d-N


class AntSky(unittest.TestCase):
    def test_eighty_steps(self):
        steps = {k: list(seen(k)) for k in range(198, 280)}
        self.assertEqual([k for k, row in steps.items() if row], list(range(199, 279)))
        self.assertEqual(steps[199], [-2, -1])
        self.assertEqual(steps[278], [-80])
        self.assertEqual(steps[243], list(range(-62, -6)))
        self.assertEqual(max((len(v), k) for k, v in steps.items()), (56, 243))

    def test_ant_opposite(self):
        for k, (x, y) in enumerate(ROAD):
            self.assertEqual(ROAD[(k + N//2) % N], (-x, -y))

    def test_portable_copy(self):
        pack = runpy.run_path(str(HERE / "pack.py"))
        self.assertEqual(pack["OUTPUT"].read_text(encoding="utf8"), pack["standalone"]())
