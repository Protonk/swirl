# One knock behind

Ask Anna whether Eve has acquired a companion. Anna has never seen either of them. She has never met anybody.

Give her a hand with three positions.

## The cut

On [Eve’s street](READING.md) take a single station and draw the roads as they stand just now. Separate the entrances even where they share a junction. Every place has one successor and one predecessor, with one way in from the west and one way out to the east. Follow the road through. The remaining places form circles.

At two arrivals cut the two outgoing arcs and exchange the continuations. Arrows keep their direction. If the cuts are on different components, join them. If they are on the same component, split it. Both letters have already taken their old continuations.

This is [one-dimensional surgery](https://arxiv.org/pdf/1603.03644#page=11) on the diagram of available journeys. Each letter still has an uninterrupted history. In [Perelman’s §4.4](https://arxiv.org/pdf/math/0303109#page=8) a geometric condition permits a cut across a neck, removal of an end and attachment of a cap. Here the letters supply the condition for a cut. Every place survives. The check concerns the post alone.

Try an even station with the resident on date 4. Eve reports company at four, seven and thirteen, whether or not she brought a companion.

| Knock | Entered alone | Entered with a companion due at six |
|---:|---|---|
| Opening | 26 and a circle of 6 | 26 and a circle of 6 |
| 4 | Join into 32 | Join into 32 |
| 7 | Split into 26 and 6 | Split into 26 and 6 |
| 10 | | Join into 32 |
| 13 | Join into 32 | Three arrivals. No cut. |
| 19 | | Split into 26 and 6 |

Both times Eve takes 26 knocks to get through. Both times a companion comes out six knocks after her. **One journey has lengthened the road by six. The other has left its length alone.**

## A last visit

For the moment leave Anna out. Somebody uses an entrance for the last time. Consider the exit the junction gives that entrance **after** the trade, if any.

Somebody will be at the destination of that exit on the next knock. Even if there was a trade, both exits were taken. That entrance will never trade again. The destination can therefore have no later visitor, since its only predecessor has had its last call.

Thus a last visit has a successor which is a last visit. The two visitors can be different letters.

The [Lean proof](Last.lean) follows this argument as far as we please. It assumes one last visit at the start. It needs neither a finite post nor a date on which the entire post stops changing.

## Give Anna a place

At the launch of the reader put one more ordinary letter at 1045 in town 130. She reaches 668 one knock after Eve. Eve started alone. This was the last entrance to the street by the other mail.

At every stop Anna therefore takes the exit just settled by the last visit ahead of her, provided she changes nothing. An empty input would be insufficient protection. A visitor through a neighbouring input could make a pair with her.

So [run the station twice](surgery.py). On the second run Anna arrives one knock after the last entrant. Check each of the sixteen cases. Anna is alone at every junction. Remove her from each frame and the other letters and switches agree exactly with the first run. Compare her entire route with the final road. Check that each slot was last occupied one knock before she took it.

Anna comes to the next station one knock after the last departure. This pays for the next use of the check. No one has to tell her when the last departure happened.

Start her one knock behind **Eve** at an odd station on date 4 when a companion is coming. She never leaves. At nine the two others cut off a circle of six places and she is on it. Even then she meets nobody.

## What has the road computed?

Write $p,q$ for the presence of a companion coming in and going out. The last entry occurs at $6p$. The last departure reaches the next station at $26+6q$. Their difference is the length of the final road.

| Change | Through road | Circles | Junction calls on the road |
|---|---:|---|---:|
| Invite somebody new | 32 | None | 22 |
| Same company | 26 | One of 6 | 18 |
| Seat the companion | 20 | Two of 6 | 14 |

The last two columns are [checked on all sixteen cases](../../tests/test_street.py). Count empty circles too. During the computation a circle can have length twelve.

Take any number of consecutive stations. Every internal companion cancels. The road has gained six places for every letter missing from the settled population, relative to the original supply of residents.

Anna sets her hand to zero when she first comes to 668. Advance it once at each junction, including that first one. At subsequent 668s read before advancing. After $n$ stations she has made $18n+4q$ calls. A three-position hand says zero if Eve is alone, one if there is a companion.

Include every private wait and the count is $26n+6q$. Now the smallest hand has **thirteen** positions. For a freely advancing hand of size $m$, whole stations generate the multiples of $\gcd(26,m)$ modulo $m$. A companion is distinguishable exactly when six is outside that set. Every smaller hand fails. For the junction count a two-position hand always returns to zero. These prices assume she recognizes 668, knows the opening and keeps only the present face.

Anna can tell whether the two travellers are together at any boundary. She still needs to know which boundary to call the end.

## Does the surgeon know?

Go back to the [closed post](../README.md#what-we-put-in), side four, seed 149. Allow either launch. The entire difference at the opening is the exchange of the exits at 1200 and 1201.

On knock 38 letters 371 and 64 arrive together at junction 18 through 439 and 443. They leave for 474 and 462 respectively. The junction exchanges the exits.

Give the junction an archive of all twenty-four entrances, the names of every caller and the settings of every exit at every knock since launch. Give each letter its itinerary, including private waits, and the same full view of each junction **at the time of its visit**. Let the three compare everything they have.

Their records agree between the two launches.

| Launch | Circuits at the two inputs before the exchange | After |
|---|---|---|
| Straight | 34 and 94 | 128 |
| Crossed | 208 | 38 and 170 |

No other exchange touches these circuits on this knock. The [replay](../../tests/test_surgery.py) checks this before counting the circuits again. I found the pair by searching small posts.

The junction has just performed the operation. All three together cannot tell whether they joined two circles or split one.

The first difference reaches the junction at 44. At entrance 449 the name is 209 or 222. Cover the names and the first difference comes at 64.

### What happened while you were away?

Give entrance 70 a penny. Flip it whenever a letter comes through. Let 64 carry another penny, heads up. On coming through 55, at the same junction as 70, flip the travelling penny if the stationary one shows tails.

Letter 64 calls at 21 and 33. Between the two calls somebody uses 70 at 23 and 29 in one post, at 23, 27 and 31 in the other. The two readings cancel the starting face of the stationary penny.

At 38 the traveller arrives at 443. Heads for a join. Tails for a split.

This [arrangement](../../swirl/dido.py) was chosen for these two openings. It needs no clock. It gives the traveller one thing missing from both complete diaries. Somebody else kept watch between visits.

Eleven knocks later a letter takes part in two successive exchanges. [Which clock survives?](CLOCK.md)

~~~sh
python3 -m growth.lens.surgery
python3 -m unittest -v tests.test_street tests.test_surgery
python3 -m growth.lens.check ../toromi
~~~
