"""Average over independent deletions on one fixed tape. See notes/SAMPLING.md."""

import argparse
import csv
import sys
from contextlib import nullcontext
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from typing import NamedTuple, Union

from swirl.dido import is_zero

Number = Union[float, Fraction]


class Reading(NamedTuple):
    keep: Number
    length: int
    expected_marks: Number
    expected_triples: Number

    @property
    def expected_kept(self):
        return self.keep * self.length

    @property
    def pooled_rate(self):
        """Pool all the triples across repeated deliveries of this same tape."""
        if self.expected_triples:
            return self.expected_marks / self.expected_triples
        return None


class _Sum:
    """Compensate for rounding when adding small probabilities to long tallies."""

    def __init__(self):
        self.value = self.error = 0

    def add(self, contribution):
        step = contribution - self.error
        updated = self.value + step
        self.error = (updated - self.value) - step
        self.value = updated


class _Counter:
    def __init__(self, keep):
        self.keep = keep
        self.lose = 1 - keep
        self.last = self.older = 0
        self.one = self.two = 0
        self.marks = _Sum()
        self.triples = _Sum()

    def step(self, hit):
        q, p = self.keep, self.lose
        # The new arrival closes a triple before the older letter is evicted.
        if hit:
            self.marks.add(q * self.older)
        self.triples.add(q * self.two)
        # Probability the second latest / latest delivery exists and is a hit.
        self.older = p * self.older + q * self.last
        self.last = p * self.last + (q if hit else 0)
        # Same experiment counting every delivery as a hit.
        self.two = p * self.two + q * self.one
        self.one = p * self.one + q


def _probability(value, exact):
    q = Fraction(str(value))
    if not 0 <= q <= 1:
        raise ValueError("keep must lie in [0,1]")
    if exact:
        return q
    if 0 < q < 1 and (float(q)**3 == 0 or float(q) == 1):
        raise ValueError("keep is too close to an endpoint, try exact arithmetic")
    return float(q)


def sweep(tape, keeps, *, event=is_zero, exact=False):
    """Read tape once and return one Reading per independent retention rate.

    event(value) is evaluated once per input. Rates may be numbers or strings
    such as '1/3'. Use exact=True for rational arithmetic on short records.
    """
    counters = [_Counter(_probability(q, exact)) for q in keeps]
    if not counters:
        raise ValueError("supply at least one retention probability")
    length = 0
    for value in tape:
        hit = bool(event(value))
        for counter in counters:
            counter.step(hit)
        length += 1
    return [Reading(c.keep, length, c.marks.value, c.triples.value) for c in counters]


def _numbers(stream, column):
    rows = csv.reader(stream, strict=True)
    index = 0
    if column is not None:
        header = next(rows, [])
        if header.count(column) != 1:
            raise ValueError(f"expected exactly one column named {column!r}")
        index = header.index(column)
    for row in rows:
        if column is None and len(row) > 1:
            raise ValueError("for multiple CSV columns, name one with --column")
        try:
            number = Decimal(row[index])
        except (IndexError, InvalidOperation):
            raise ValueError(f"missing or invalid number on line {rows.line_num}") from None
        if not number.is_finite():
            raise ValueError(f"nonfinite number on line {rows.line_num}")
        yield number


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--input", metavar="FILE", help="one number per line, or - for stdin")
    inputs.add_argument("--clock", metavar="D", help="positive penny count or 'free'")
    parser.add_argument("--column", help="read this column of a CSV with a header")
    parser.add_argument("--length", type=int,
                        help="original clock readings (default 100000, or 32 with --exact)")
    parser.add_argument("--seed", type=int, help="clock seed (default 25)")
    parser.add_argument("--keep", nargs="+", default=["1", "1/2", "1/4", "1/8"],
                        help="retention probabilities, e.g. 1 1/2 0.25, or peak for a penny clock")
    parser.add_argument("--exact", action="store_true",
                        help="use fractions for short tapes (sizes grow with length)")
    args = parser.parse_args(argv)
    fields = ["keep", "length", "expected_kept", "expected_marks", "expected_triples",
              "pooled_rate"]
    if "peak" in args.keep and (args.exact or args.clock in (None, "free")):
        parser.error("peak requires a penny clock and floating-point arithmetic")
    try:
        if args.clock is None:
            if args.length is not None or args.seed is not None:
                parser.error("--length and --seed apply only to --clock")
            source = (nullcontext(sys.stdin) if args.input == "-" else
                      open(args.input, encoding="utf-8-sig", newline=""))
            with source as stream:
                readings = sweep(_numbers(stream, args.column), args.keep, exact=args.exact)
        else:
            from swirl.echo_joins import clock_mark_rate, clock_return_probability
            from swirl.echo_joins import half_clock, max_contrast_keep
            if args.column is not None:
                parser.error("--column requires --input")
            d = None if args.clock == "free" else int(args.clock)
            length = args.length if args.length is not None else (32 if args.exact else 100000)
            seed = args.seed if args.seed is not None else 25
            keeps = [max_contrast_keep(d) if q == "peak" else q for q in args.keep]
            readings = sweep(half_clock(length, pennies=d, seed=seed), keeps, exact=args.exact)
            fields += ["clock", "seed", "stationary_return", "model_pooled_rate",
                       "stationary_rate"]

        out = csv.writer(sys.stdout, lineterminator="\n")
        out.writerow(fields)
        for r in readings:
            row = [r.keep, r.length, r.expected_kept, r.expected_marks, r.expected_triples,
                   r.pooled_rate]
            if args.clock is not None:
                row += [args.clock, seed, clock_return_probability(r.keep, d),
                        clock_mark_rate(r.keep, d, length=r.length), clock_mark_rate(r.keep, d)]
            out.writerow(row)
    except (OSError, csv.Error, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
