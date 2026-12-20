"""One signed heat mode. Enclose its exact evolution with integer arithmetic."""

from fractions import Fraction
from typing import NamedTuple


# Floor of SCALE * 2**(-r/3) for r = 0, 1, 2. Cube to check both ends.
SCALE = 10**9
ROOTS = (SCALE, 793700525, 629960524)
THRESHOLD = Fraction(2, 7)


class Shear(NamedTuple):
    """An enclosure of the signed amplitude in billionths. Only the lamp leaves here."""
    low: int = 0
    high: int = 0

    def add(self, end):
        """One local contact. Both sockets use the same polarity and spatial phase."""
        if end not in ("0", "1"):
            raise ValueError("a contact needs one exposed switch")
        change = SCALE if end == "1" else -SCALE
        return Shear(self.low + change, self.high + change)

    def age(self, units):
        if type(units) is not int or units < 0:
            raise ValueError("the travel time must be a nonnegative integer")
        halves, remainder = divmod(units, 3)
        divisor = SCALE << halves
        lo = ROOTS[remainder]
        hi = lo + (remainder != 0)
        # Round outwards even on a negative amplitude or an interval crossing zero.
        lower = self.low * (lo if self.low >= 0 else hi)
        upper = self.high * (hi if self.high >= 0 else lo)
        return Shear(lower // divisor, -(-upper // divisor))

    def speed(self):
        return (Fraction(max(0, self.low, -self.high), SCALE),
                Fraction(max(-self.low, self.high), SCALE))

    def lamp(self, error=0):
        """Sign-blind threshold at x = 0. An unresolved interval yields no verdict."""
        low, high = self.speed()
        if low + error > THRESHOLD:
            return True
        if high + error < THRESHOLD:
            return False
        return None
