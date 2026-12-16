"""Play the two arithmetic games. Only the investigator sees the cards and instructions."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from typing import NamedTuple, Tuple

from .cards import changes
from .dido import DialFilm, card_arithmetic, final_lamp_reading, prime_power_base
from .dido import product_answers, red_counts, red_counts_from_total


class Dial(NamedTuple):
    modulus: int
    starts: Tuple[int, ...]
    pairs: Tuple[Tuple[int, int], ...]

    @property
    def orders(self):
        return tuple(self.modulus // gcd(self.modulus, self.starts[i] - self.starts[j])
                     for i, j in self.pairs)


# A, B and C start on a twelve-mark dial. Lamp order in every frame is AB, BC, AC.
TWELVE = Dial(12, (0, 3, 1), ((0, 1), (1, 2), (0, 2)))
PARITY_LAMP = Dial(12, (0, 3, 1, 6), TWELVE.pairs + ((0, 3),))
NEW_DEPARTURE = Dial(12, (0, 6, 1), TWELVE.pairs)
SEVEN = Dial(7, (0, 1), ((0, 1),))


class Journey(NamedTuple):
    film: DialFilm
    multipliers: Tuple[int, ...]
    positions: Tuple[Tuple[int, ...], ...]  # includes the initial frame
    products: Tuple[int, ...]


def replay(dial, strokes, choices):
    """Move the pointers themselves. A free stroke consumes one private instruction."""
    strokes, choices = tuple(strokes), tuple(choices)
    if len(choices) != strokes.count(None):
        raise ValueError("give exactly one private multiplier per free stroke")
    if dial.modulus < 1:
        raise ValueError("a dial needs a positive number of marks")
    private = iter(choices)
    positions = [tuple(x % dial.modulus for x in dial.starts)]
    products, frames, multipliers = [1], [], []
    for stroke in strokes:
        m = next(private) if stroke is None else stroke
        if not isinstance(m, int) or m < 1:
            raise ValueError("the game allows positive integer multipliers")
        now = tuple(m * x % dial.modulus for x in positions[-1])
        positions.append(now)
        frames.append(tuple(now[i] == now[j] for i, j in dial.pairs))
        products.append(products[-1] * m)
        multipliers.append(m)
    film = DialFilm(dial.orders, strokes, tuple(frames))
    return Journey(film, tuple(multipliers), tuple(positions), tuple(products))


def factors(n):
    """Investigator's independent scoring of a positive hidden integer."""
    if n < 1:
        raise ValueError("factorization here scores positive integers")
    result = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            result[d] = result.get(d, 0) + 1
            n //= d
        d += 1
    if n != 1:
        result[n] = 1
    return result


def bounded_histories(dial, strokes, cut, bound):
    """All cut products <= bound. After the cut one representative per residue suffices."""
    if not 0 <= cut <= len(strokes) or bound < 1:
        raise ValueError("use a cut in the film and a positive bound")

    def extend(tick, n, choices):
        if tick == len(strokes):
            yield replay(dial, strokes, choices)
            return
        stroke = strokes[tick]
        if stroke is None:
            limit = bound // n if tick < cut else dial.modulus
            for m in range(1, limit + 1):
                yield from extend(tick + 1, n * m, choices + (m,))
        elif tick >= cut or n * stroke <= bound:
            yield from extend(tick + 1, n * stroke, choices)

    yield from extend(0, 1, ())


def calibrate_after_silence(m, next_free):
    """Prearranged policy. Replace the next free stroke by a double if frame 1 is dark."""
    first = replay(TWELVE, (None,), (m,))
    if any(first.film.lamps[-1]):
        return replay(TWELVE, (None, None), (m, next_free))
    return replay(TWELVE, (None, 2), (m,))


def insert_pointer_after_doubles(m):
    """After two printed doubles, place a fresh pointer at socket 6 for the third stroke."""
    prefix = replay(TWELVE, (2, 2), ())
    starts = prefix.positions[-1] + (6,)
    armed = Dial(12, starts, TWELVE.pairs + ((0, 3),))
    return replay(armed, (None,), (m,)).film.lamps[0][-1]


def seven_exponent_law(ticks, reuse_coin):
    """Score final v_7 on all equally likely coin words, with one double per free stroke."""
    if ticks < 1:
        raise ValueError("use at least one free stroke")
    law = Counter()
    for word in product((2, 14), repeat=1 if reuse_coin else ticks):
        choices = word * ticks if reuse_coin else word
        journey = replay(TWELVE, (None, 2) * ticks, choices)
        law[factors(journey.products[-1]).get(7, 0)] += Fraction(1, 2**len(word))
    return law


def _lamps(film):
    return " ".join("".join("1" if b else "0" for b in row) for row in film.lamps)


def _exponents(bounds):
    low, high = bounds
    if high is None:
        return f"{low} or more"
    return str(low) if low == high else f"{low} through {high}"


def show_primes():
    print("\nE. Arithmetic on the flash tape and the twelve-mark dial")
    for cards in ("RBB", "BRR", "RBRBRB", "RBRBRBRB", "RB" * 5 + "B"):
        tape = changes(cards)
        counts = red_counts(tape)
        print(f"  {cards[0]} | {cards[1:]}   tape={''.join(map(str, tape))}  "
              f"red counts={sorted(counts)}  prime? {sorted(card_arithmetic(counts, 2, 2)['prime'])}")
    print("  L=2, one flash gives paired counts", sorted(red_counts_from_total(2, 1, "paired")),
          "paired with offset 1", sorted(red_counts_from_total(2, 1, "paired", 1)))
    print("  L=4, two flashes give paired counts", sorted(red_counts_from_total(4, 2, "paired")),
          "independent", sorted(red_counts_from_total(4, 2, "independent")))
    counts = red_counts((1,) * 129)
    print("  L=129, all flashes give red counts", sorted(counts),
          "exponents of 2", sorted(card_arithmetic(counts, 2, 2)["valuation"]))

    print("  Private first instruction, printed double. Read AB BC AC each tick and ask about cut 1.")
    for m in (2, 3, 5, 14):
        run = replay(TWELVE, (None, 2), (m,))
        answers = product_answers(run.film, 1)
        print(f"  x{m:2} -> {_lamps(run.film)}   G={answers.common_divisor}"
              f"  v2={_exponents(answers.valuations(2))}  v3={_exponents(answers.valuations(3))}"
              f"  hidden factors={factors(run.products[1])}")
    two, fourteen = (replay(TWELVE, (None, 2), (m,)) for m in (2, 14))
    answers = product_answers(two.film, 1)
    print("  Complete positions agree =", two.positions == fourteen.positions, two.positions)
    base = prime_power_base(answers.common_divisor)
    print("  Compatible cut products through 32 =", [n for n in range(1, 33) if answers.allows(n)],
          f"single-prime promise gives base {base}, exponent", _exponents(answers.power_exponents(base)))
    for word in ((1, 4), (2, 2)):
        run = replay(TWELVE, (None, None), word)
        print(f"  Free strokes {word} give {_lamps(run.film)}, end at {run.products[-1]},"
              f" second-stroke gain in v2={factors(word[1])[2]}")

    print("  Additional resources, chosen before the trial")
    for m in (2, 3, 14):
        extra = replay(PARITY_LAMP, (None,), (m,))
        moved = replay(NEW_DEPARTURE, (None,), (m,))
        second = replay(SEVEN, (None, 2), (m,))
        active = calibrate_after_silence(m, 1)
        print(f"  x{m:2} extra parity lamp={int(extra.film.lamps[0][-1])}"
              f"  moved B={_lamps(moved.film)}  seven-dial={_lamps(second.film)}"
              f"  double on silence={_lamps(active.film)}")
    for m in (6, 12):
        film = replay(TWELVE, (None, 2), (m,)).film
        last, saved = final_lamp_reading(film.lamps, latch_ab=True)
        print(f"  x{m:2} final lamps={last}  retained first AB={int(saved)}")
    for m in (2, 5):
        run = replay(TWELVE, (2, 2, None), (m,))
        print(f"  (2, 2, {m}) gives {_lamps(run.film)}, pointers {run.positions[-1]},"
              f" final product {run.products[-1]}, fresh pointer meets A={insert_pointer_after_doubles(m)}")

    for reuse in (False, True):
        law = seven_exponent_law(6, reuse)
        mean = sum(k * mass for k, mass in law.items())
        variance = sum((k - mean)**2 * mass for k, mass in law.items())
        print(f"  Six free strokes with {'one reused coin' if reuse else 'fresh coins'}"
              f"  mean v7={mean}, variance={variance}")


if __name__ == "__main__":
    show_primes()
