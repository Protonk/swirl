"""Exact finite tape laws for the echo clock and the sampler."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import floor

from swirl.echo_joins import switch_chance


def pairs(u, p, face):
    """Integrate out the private switch, retaining both bits at this cut."""
    for first, mass in enumerate((1-u, u)):
        q = switch_chance(p, first, face)
        for second, weight in enumerate((1-u, u)):
            chance = mass * (q*weight + (1-q)*(first == second))
            if chance:
                yield first, second, chance


def tape_law(width, x, stride, p, d=None, totals=False, ends=False):
    """Enumerate all faces and all bit pairs, merging matching partial histories."""
    size = d or 0
    histories = {(faces, None, ()): Q(1, 2**size)
                 for faces in product((0, 1), repeat=size)}
    for j in range(width+1):
        base = floor(x + j*stride)
        phase = x + j*stride - base
        options = {s: list(pairs(phase, p, s)) for s in (None, 0, 1)}
        following = Counter()
        for (faces, previous, word), mass in histories.items():
            for first, second, chance in options[faces[0] if faces else None]:
                # Rotate the queue. A changed bit necessarily wrote the new face.
                next_faces = faces
                if faces:
                    face = second if first != second else faces[0]
                    next_faces = faces[1:] + (face,)
                record = word
                if j and (not ends or j in (1, width)):
                    record += (base + first - previous,)
                    if totals:
                        record = (sum(record),)
                following[next_faces, base+second, record] += mass*chance
        histories = following
    law = Counter()
    for (_, _, word), mass in histories.items():
        law[word[0] if totals else word] += mass
    return law
