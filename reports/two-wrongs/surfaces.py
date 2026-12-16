"""Hold both printed central densities fixed. See reading/README.md §10."""
from math import sqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl.condensate import surface


def profile(sigma, step):
    # Integrate w = sqrt(q) instead of enthalpy. Midpoint steps in x,
    # linear interpolation on the last step. Never fit a target compactness.
    def slopes(x, w, mass):
        pressure = w*w
        gravity = (mass + 2*x**3*pressure) / (x*(x - 2*mass))
        return -(1 + 4*w)*gravity/2, 2*x*x*(w + 3*pressure)

    center = (sqrt(1 + 12*sigma) - 1)/6
    x = step
    mass = 2*sigma*x**3/3
    w = center - (1+4*center)*(sigma/3 + center**2)*x**2/2
    while x < 4:
        dw, dm = slopes(x, w, mass)
        half = step/2
        dw, dm = slopes(x+half, w+half*dw, mass+half*dm)
        if w + step*dw <= 0:
            return x - w/dw, mass - dm*w/dw
        x, w, mass = x+step, w+step*dw, mass+step*dm
    raise ValueError("no surface found")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    readings = []
    for sigma, radius, mass in [(0.300808, 2.035384, 0.305308), (17.0365, 1.227625, 0.184144)]:
        ref_r, ref_m = surface(sigma, 0.00025)
        print(f"{sigma:g}  RK4       {ref_r:.10f}  {ref_m:.10f}  {ref_m/ref_r:.10f}")
        for step in (0.00005, 0.000025, 0.0000125):
            r, m = profile(sigma, step)
            print(f"{sigma:g}  {step:.7f} {r:.10f}  {m:.10f}  {m/r:.10f}")
        assert abs(r-ref_r) < 1e-7 and abs(m-ref_m) < 1e-7
        for x, z in [(r, m), (ref_r, ref_m)]:
            assert (round(x, 6), round(z, 6), round(z/x, 6)) == (radius, mass, 0.15)
        readings.append(round(m/r, 8))
    assert readings[0] != readings[1]
