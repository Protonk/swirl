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

## One place apart

Alice looks through the ordinary Sky eye. Dido looks through a reversed
eye turned by 37¼ of the 256 marks. A change of numerals alone would
have left the same cuts on the glass. The quarter moves the edges too.
We give the two walkers a common pace and a postal contact with the
next ant, even at the join of the road.

Dido has a single aperture with a blade set a third or two thirds of the
way across a mark. Fit it in the positive direction on either compass.
You can count how many reports reach each side. You cannot read the setting
off the housing. Both cuts are possible on a fresh deal. No blade is
needed for the ordinary count. You may remember everything you have learnt.

Alice picks a mark with some light. She sends the count alone or the
count with the counts at the two neighbouring marks, smaller one first.
She keeps her mark number to herself. Dido looks for that description
anywhere on her own compass when the letter arrives. She is allowed to
scan her ring in one footfall. With several matches she writes back how
many. With none she says so. Either way she keeps the instrument.

With one match Dido fits the aperture there. She sends the two counts in
increasing order, together with the aperture. Alice can predict one side
lit, both sides lit or dark. Fitting commits her to test the mark she
originally chose at her **next** footfall. She can instead wait before
fitting or send the loan back unused.

| Earliest footfall | What can happen |
| ---: | --- |
| 0 | Alice sends her description. |
| 1 | Dido reads it, looks and replies. Alice still has no answer. |
| 2 | Alice receives the reply. She has reached the very place Dido occupied at 1. |
| 3 | Alice can take her first split reading and send the instrument back. |
| 4 | Dido can have the aperture again. |

The [post](../figures/pointing/post.js) checks adjacency at dispatch and
delivery. Its public record is Alice's. The offer of a loan, the number of
matches and even the presence of an aperture in the mail stay out of that
record until the reply arrives. Giving Alice a second instrument, letting
her read on receipt, and lending her Dido's compass would each change
this experiment.

### A pair of letters

Try these two questions on separate walks from the same opening. Test
at the first opportunity. Both questions cost three numbers each.
In each case two messages reached the chosen mark. Give Dido the two
neighbour counts as well.

| Alice asks | Neighbours | Cut at ⅓, Dido then Alice | Cut at ⅔, Dido then Alice |
| --- | --- | --- | --- |
| Opening mark 77 | 3 and 3 | (1,1) then (1,1) | (1,1) then (2,0) |
| Walk five steps first, mark 79 | 2 and 3 | (0,2) then (0,2) | (1,1) then (1,1) |

At 77 the two installations give Alice **exactly the same record** through
fitting, including every ordinary compass reading and Dido's letter.
Choose any one prediction on this record. It fails on at least one
installation. This is a limit at that appointment. A later visit with
more evidence is a different question.

At 79, Dido's letter separates the two installations and following her
report works for both. A reader with the road book could learn the setting
of the borrowed instrument this way. Agreement leaves open which light
Dido chose. In fact, sending only the opening count at 77 gives her
fifteen choices. Adding the two threes leaves exactly one.

### Is it good advice?

Take every opening on the road and every lit mark there exactly once per
form of letter. Use a fresh installation each time. Here are all 260,392
questions, including the ones that earned no trial.

| Description | No match | Several | One and a loan |
| --- | ---: | ---: | ---: |
| Count | 4,304 | 121,590 | 4,302 |
| With neighbours | 38,106 | 71,168 | 20,922 |

Try both blades on every loan. Test at the first opportunity. Score one
point for predicting the number of lit sides. Among the 50,448 trials,
predicting darkness every time earns 6,300 points. Always predicting
one earns 8,808. Always predicting both earns **35,340**.
Adopting Dido's answer unchanged earns **34,936**.
Giving more detail made both a loan and a refusal for lack of any match
more frequent.

There is a different question we can settle exactly. Give Alice even the
complete road book and the starting place. Withhold just the setting.
In 22,000 of the 25,224 loans the number of lit sides she will see is
already fixed. In 1,366, the two possible letters distinguish her two
possible outcomes. In the remaining 1,858 the letters agree and her
outcomes differ. The first example above belongs to those 1,858.
These counts concern fresh loans with the road book. They say nothing
about the odds of choosing a particular mark in play.

### Replay

On the diamond in [the road](../figures/ant-sky/road.js), write the
unrounded bearing as $q=64s/r$. Use $q$ for Alice and $37.25-q$ for Dido.
Add a half, take the floor modulo 256 and keep the fractional remainder
for the aperture. A remainder exactly at the blade goes to the second
section. The [browser arithmetic check](../figures/pointing/check.cjs)
uses integer fractions on all 2,048 readings and exercises the post on
every lit mark at the first sixteen starts with both letters and cuts.
The [independent count](../figures/pointing/letters.py) makes the road
anew and counts thirds before combining them into sections. Both
calculations keep the investigator's bearings out of the mail.

What would be lost if Dido's letter could arrive a footfall earlier but
the aperture had to come by the old post?
