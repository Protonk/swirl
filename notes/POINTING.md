# Which one?

[Start with a letter](https://protonk.github.io/swirl/pointing/#letter).
Dido counted zero and one. One side lit for her. Your mark is dark now.
Choose **Test both rules**. The notebook writes down the two guesses,
fits the aperture and takes one step. [What if we wait?](POINTING-FORECAST.md)

Or [play from the beginning](https://protonk.github.io/swirl/pointing/).
Leave the compass at 77. Send all three counts and press **Take one step**
twice. Try the two rules or choose **Make my own prediction**, fit the
aperture and take one more step. If you send your finding back, how long
will you have to wait for Dido's second look?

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

## Will you look again?

Dido keeps a note of her own mark and first reading while Alice holds
the aperture. Alice can send back just the instrument. Or after making a
test she can add a slip saying how many sides were lit. Dido tries that
as a prediction for her own next look. Neither appointment carries the
other ant's compass number.

Choose **New notebook**, press **Take one step** twice and dial **170**.
Send the count with both neighbours. Press **Take one step** twice more.
This is where the [sample letter](https://protonk.github.io/swirl/pointing/#letter)
opens. Choose **Test both rules** and **Ask her to look again**. Count
from the moment you sent your first letter. Add two for the step number
in the notebook.

| Step | Alice's record |
| ---: | --- |
| 0 | Sent one with neighbours zero and two. |
| 2 | Dido sent zero and one with the aperture. |
| 3 | Saw zero and one. Sent back the aperture and the finding that one side lit. |
| 4 | The loan has reached Dido. |
| 5 | Still waiting. |
| 6 | A new letter. |

At step 4 Dido fits the instrument to the mark she remembered. At 5 she
measures and mails the new counts. **All of Alice's evidence up to and
including step 5** is compatible with either blade. Even her own first
split reading was identical. At 6 one blade brings the answer (1,1) and
the other (0,2). One appointment gave the two astronomers something
they could agree about. It left a question that a further visit settled.

Time has a price even in a delivery between neighbours. In the opening
trial at 77, take the case where Alice saw (2,0). Return her finding
immediately and Dido reports (1,2) at Alice's step 6. Wait one step before
returning it and the answer is (0,2) at 7. Those are two separate trials.
Alice cannot see both outcomes of her choice on one walk.

The [mail check](../figures/pointing/check.cjs) replays both cases and
every first loan from the first four starts with an immediate return
question. The [browser check](../figures/pointing/browser.cjs) compares
the text and canvas available before the letters diverge. The player
stacks Alice's arrivals along each direction. Each adds ink at one
rounded device pixel. A collision makes the pixel white. The radial
order contains no bearing within a mark. The actual count is still
available on selection. On a 390 × 844 viewport at double pixel density
the 230 opening reports occupy 230 pixels.

The experiment grants the pace, the contact, the two compasses, the
two possible blade settings and the post. A new notebook starts again
at the prepared opening and deals the blade afresh. Nothing here proves
that the two walkers can never learn one another's readings. We have
identified particular occasions when an extra encounter is needed,
even with a very generous book of the road.

What would be lost if Dido's letter could arrive a footfall earlier but
the aperture had to come by the old post?
