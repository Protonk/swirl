"""Two equilibria in Chavanis & Harko, eq. (84). See reading/README.md §10."""

from math import expm1, log1p, sqrt


def slopes(x, z, h):
    """Derivatives of enclosed mass and enthalpy in the paper's scaled units."""
    w = expm1(2*h) / 4
    return 2*x*x*(w + 3*w*w), -(z + 2*x**3*w*w) / (x*(x - 2*z))


def advance(x, z, h, step):
    """One fourth-order Runge–Kutta step in radius."""
    d = step / 2
    z1, h1 = slopes(x, z, h)
    z2, h2 = slopes(x+d, z+d*z1, h+d*h1)
    z3, h3 = slopes(x+d, z+d*z2, h+d*h2)
    z4, h4 = slopes(x+step, z+step*z3, h+step*h3)
    return (z + step*(z1 + 2*z2 + 2*z3 + z4)/6,
            h + step*(h1 + 2*h2 + 2*h3 + h4)/6)


def surface(sigma, step):
    """Return radius and mass at the first zero of h for the two trial stars."""
    if sigma <= 0 or step <= 0:
        raise ValueError("use a positive central density and radial step")
    w = 2*sigma / (sqrt(1 + 12*sigma) + 1)
    # Leading terms of the regular solution one step off the centre.
    x = step
    z = 2*sigma*x**3 / 3
    h = log1p(4*w)/2 - (sigma/3 + w*w)*x*x
    while x < 4:
        mass, enthalpy = advance(x, z, h, step)
        if enthalpy <= 0:
            lo, hi = 0.0, step
            for _ in range(36):
                mid = (lo + hi) / 2
                if advance(x, z, h, mid)[1] > 0:
                    lo = mid
                else:
                    hi = mid
            return x + hi, advance(x, z, h, hi)[0]
        x, z, h = x + step, mass, enthalpy
    raise ValueError("no surface within four scale radii")


def matched_pair(step):
    """Bisect on opposite sides of the first mass peak at compactness 0.15."""
    # Order endpoints by compactness. The second branch slopes down.
    for below, above in ((0.30, 0.31), (18, 17)):
        for _ in range(32):
            sigma = (below + above) / 2
            radius, mass = surface(sigma, step)
            if mass / radius < 0.15:
                below = sigma
            else:
                above = sigma
        yield sigma, radius, mass


if __name__ == "__main__":
    print("step      sigma          R/R*        M/M*        GM/(R c²)")
    for step in (0.001, 0.0005):
        a, b = matched_pair(step)
        for sigma, r, m in (a, b):
            print(f"{step:.4f}  {sigma:13.9f}  {r:10.8f}  {m:10.8f}  {m/r:10.8f}")
        print(f"K ratio at equal radius  {(a[1]/b[1])**2:.8f}")
