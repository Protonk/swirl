# Which one?

Alice walks one place behind Dido. After one footfall she stands where
Dido stood. What would it cost Alice to say what Dido saw?

## The catalogue in the sky

Try the [old walk](../figures/ant-sky/README.md#the-walk) alone. At each
footfall draw a ring on a slip of paper. Blacken a window if any message
arrived there. Ignore how many. Cut the ring out and let it fall on the
table either way up. Leave the rings in the order you made them.

How many successive rings would you need to recognise a passage on your
own walk? You are allowed to turn and flip each ring separately. Keep the
order of its windows. No number on any window survives.

**My prediction is three.** Two nearly do it.

<details>
<summary>Take a third reading</summary>

We checked every start on the original road of 2,048 places. The entries
are the number of different records of each length, including all starts
that run across the join.

| What one walker keeps | One | Two | Three |
| --- | ---: | ---: | ---: |
| Counts at all 256 numbered marks | 2,048 | 2,048 | 2,048 |
| Just occupied or empty at each numbered mark | 2,040 | 2,048 | 2,048 |
| Loose rings | 511 | 1,022 | 1,024 |

The investigator numbers the starts to report a failure. The pair of
loose rings beginning at 228 agrees with the pair beginning at 795. So do
the pairs at 249 and 774. In each case the next ring separates them.
The only repeats of triples are exactly 1,024 steps apart.

The last ambiguity lasts forever. Add 1,024 to each of the five addresses
in a relay. The road negates both coordinates, preserving all three turn
tests and turning every incoming bearing half a revolution. The loose ring
loses that turn. No number of additional rings can recover it.

</details>

## Who paid for the catalogue?

If you hand Alice the numbered book of skies you have given her a clock.
The first line of the table is enough. Even taking all the numbers off
the compass leaves her quite a good way of finding her place.

She can make a different book herself. Keep the first 1,026 loose rings,
enough for 1,024 consecutive triples. Number the triples from the moment
she began keeping her own book. On this road, every later triple has
exactly one entry there. The date she recovers is relative to her start,
modulo 1,024. That prediction uses the repeating road. A first recurrence
alone could never promise her the next one.

The [calculation](../figures/pointing/lap.py) builds the swings by odd
increments and tries each four-leg route. It counts 421,836 arrivals on
one circuit. Only the counts go to [the reader](../swirl/dido.py).
The function **sky_rim** writes down the first binary word in dictionary
order among all turns of a ring and its reverse. Equal words are exactly
the rings that can be superimposed. The [check](../tests/test_pointing.py)
groups the words at every start. No catalogue is installed in either eye.

Try taking away the order in which the rings fell. Which of the two
visits could Alice now describe to somebody else?
