# Which clock survives?

Leave [the surgeon’s post](SURGERY.md#does-the-surgeon-know) running. Side four, seed 149, straight launch. Before departure at 51, letter 17 is on a circuit of 48 places. Its companion 153 has a circuit of six to itself.

| Knock | Letter 17 at | Who else is there | Circuits before departure |
|---:|---:|---:|---|
| 51 | 613 | 153 at 603 | 6 and 48 |
| 52 | 1006 | 127 at 995 | 54 |
| 53 | 1693 | Private wait | 6 and 48 |

Letter 17 now has a circuit of six to itself. Every place on the old six is on the new 48.

Give each of the 54 places a reading on a hand. Require the hand to advance one step along every arrow on **all three maps**. Include a step into a private wait and a step out of it. No repainting between knocks. How many positions can the hand have?

## An appointment between two circles

Join two circles of lengths $a,b$ by exchanging the exits of one input on each. A hand of size $d$ must divide each length. Conversely put zero at both inputs and count around each circle modulo $d$. Both destinations read one, so the exchange works too. The largest hand has $\gcd(a,b)$ positions.

To include the next split, count around the middle circle. Require equal readings at each pair of cuts. This fixes the relative setting of the two original hands and tests whether the next pair can meet on that setting. A different zero for the whole circle changes no answer.

The [referee](faces.py) rules out other trades touching these circles on either knock. It tries every size through the length of the middle circle and checks every arrow. No larger size could make a lap.

| Opening | Before | Between | After | Hands that work |
|---|---|---:|---|---|
| Straight | 6, 48 | 54 | 6, 48 | 1, 2, 3, 6 |
| Crossed | 6, 64 | 70 | 6, 64 | 1, 2 |
| Exchange 333 and 335 instead | 6, 52 | 58 | 6, 52 | 1, 2 |

## A cheap forecast

Try the first two openings. At junction 25, through 51, every occupied entrance and every exit setting agrees. Cover the names. The clerk cannot choose between six and two.

One junction back, let a lamp at 990 show whether anybody used 997 on the preceding knock. Both entrances are at junction 41. At 50 the caller through 990 reads the lamp and carries its answer to 613 at 51. On the straight launch the lamp says yes, on the crossed launch no. Pay six for yes and two for no.

Now admit the third opening. Both 333 and 335 were vacant when we exchanged their exits. Uncover every name. Give junctions 25 and 41 their entire archives from launch through 52. Give 17, 153 and 127 their itineraries, each private wait and the complete contents and settings of every junction at the time of each visit.

**All five records agree with the straight launch.** The first difference at junction 25 comes at 53.

At 52 the straight road goes from 321 to 1588. In the third post it visits 711, 422, 37 and 324 on the way. Those four places made a separate square on the straight map. That is the entire change along the 54-place road. The [test](../../tests/test_faces.py) compares the records before consulting the maps. These openings were found by search.

## Ask after the operation

Let Dido send **one note around the circuit as it stood at 52**. The circuit itself lasts a single knock. The post must keep running. Every hop of the note needs an actual letter going that way.

At 51 give the caller through 613 and its companion badges. At 52 ring a bell. Mark the spots where these two have arrived. Call the first home. Mark the entrance of the new companion at home too. Thus on the straight post we have

| Mark | Caller at the bell | Place |
|---|---:|---:|
| Home | 17 | 1006 |
| Partner at 51 | 153 | 504 |
| Partner at 52 | 127 | 995 |

Keep the marks on the places. The callers leave. For every other trade at 51 mark both arrivals at 52 as trouble. For every other trade at 52 mark both inputs as trouble. Decline the commission if the new companion also traded last time. A receipt requires a return to home with both partners’ marks and no trouble. This checks isolation along the measured circuit. It costs cooperation from desks outside the two making the appointments.

At the bell, label each exit with its present entrance number at that junction. Move the labels **with the exits** through every subsequent trade. Twenty-four local numbers suffice at each desk. A private wait has only one way out.

When the note reaches an entrance it asks for the exit with that number. If someone is taking it now, hand them the note. Otherwise keep it at the desk until somebody does. The note can leave with someone who came through another entrance. Advance its hand once per hop, including each hop into and out of a private wait. Waiting for a carrier costs knocks and advances nothing.

At 58, for instance, 17 arrives at 995. The exit labelled 995 now belongs to 1006. Who has just arrived through 1006? **153.** Give 153 the note. Leave it with 17 instead and it comes to 995 again at 64 and 70.

### Does the post owe us a carrier?

At any knock the required ribbon belongs to one input. Until that input is used it cannot trade. Look back along its present circle to the nearest letter. The intervening slots are vacant and the letter will reach the input before anyone can change its exit. This is the [invitation argument](../INVITATIONS.md#why-it-works).

An empty circle stays empty, even backwards. Every occupied input at a trade has a successor occupied on the next knock under **both** wirings, since both exits were taken. So a circle empty after a step has unchanged exits and was already empty. Home was occupied. Every slot on its circle at the bell therefore stays on some occupied circle. The owner of a required ribbon is on such a circle too, since its present successor is one of those slots. Every wait ends.

## What comes back

The [hand](../../swirl/dido.py) gets one click on each delivery and an indication of any mark there. No names, dates, lengths or addresses. Count to the first mark. Make a hand of that size and start it at zero. At the next mark take the greatest common divisor of the size and the reading. Keep this many positions, reset to zero and continue. Do the same on reaching home.

The first exchange has traded the predecessors of home and the **old** partner on the middle circle. The second trades the successors of home and the **new** partner. Thus all three marks must read alike. That is sufficient too. Every other arrow in the circle stays put across the two trades. A hand works exactly when its size divides all three distances between marks. Whole revolutions leave the greatest common divisor unchanged, which is why the note can forget them.

| Opening | Hops between marks | Knocks between marks | Different carriers | Size | Home at | Painted by |
|---|---|---|---:|---:|---:|---:|
| Straight | 6, 42, 6 | 6, 56, 8 | 8 | 6 | 122 | 204 |
| Crossed | 6, 58, 6 | 6, 84, 10 | 12 | 2 | 152 | 285 |
| Two vacant entrances | 6, 46, 6 | 6, 59, 12 | 10 | 2 | 129 | 223 |

On the straight post, count elapsed knocks and get two. Count just junctions and get four. The private wait is a place on the road. The wait for somebody to take the note is time spent at the same place.

On a second lap put zero at home and leave the reading at each stop. The [replay](relay.py) lets the investigator collect the paint and check all three plates. These are readings on the roads of 51, 52 and 53. By the time the paint dries, today's traffic may go quite another way.

The investigator supplies a simultaneous bell, local memory for the marks and the permutation of labels at every desk, permission to pass and hold a note, and room to count to the first mark. The second lap additionally needs a place to write at each stop. No traveller collects the forwarding tables. The names in the code let the investigator follow a passenger through a step.

Two Lean checks separate the questions. [Delivery](Last.lean) assumes each carrier is found and proves that the note follows the road at the bell. [The receipt](Relay.lean) assumes one complete middle circle with the two indicated trades, in either order of the marks along the road. It proves that the hands that work are exactly the divisors of the number returned. The invitation argument supplies a carrier. Python checks the appointments and the paint on the actual post.

### Try other appointments

On the straight launch the [test](../../tests/test_relay.py) tries all 37 callers who trade twice in succession with first knock 0 through 127. Four second partners also traded last time, fifteen notes encountered other trades, and thirteen came home without both marks. None of these earns a verdict. The five completed receipts give hands of sizes 2, 2, 6, 2 and 6. At knock 72, through 1325, the middle circle has 138 places.

## Two ways to ask about powers

Measure the three lengths in knocks. If each is an integer power with exponent at least three, [Theorem 1.1](https://www.alphaxiv.org/abs/2612.beals-conjecture-and-primes-of-order-three.pdf#page=1) gives a common prime $p$ of the bases. A hand of size $p^3$ survives this single operation. On side four, straight seed 4 at 92, a circle of 16 splits into two eights. Eight is sharp.

Now let the shorter circle supply the unit. Suppose the longer and the joined lengths in this unit are powers of positive rationals, each exponent at least two, at least one greater than two. The readings differ by one. [Theorem 9.1](https://www.alphaxiv.org/abs/2612.beals-conjecture-and-primes-of-order-three.pdf#page=40) leaves just eight and nine. The roots give $3/2$ and the ratio of the lengths gives $9/8$, [Eve’s first halving arrival](../../swirl/clocks.py). The hypothesis about the powers is an extra condition on the roads.

Both cases below occur on side four, straight seed 25, knock 61.

| Inputs | Operation | Longer and joined, in short laps |
|---|---|---|
| 1317, 1318 | Split 36 into 4 and 32 | $2^3,3^2$ |
| 148, 150 | Join 18 and 32 into 50 | $(4/3)^2,(5/3)^2$ |

The second desk needs the exception for two squares. These arithmetic consequences use the December 14, 2026 preprint. The [Lean guide](https://github.com/openai/math/blob/main/lean/docs/385.md) describes a separate proof of Beal. The post checks use integer counts and exact fractions.

At 58 a six-position hand works at the next join. [Can Dido keep the one she already has?](HISTORY.md)

~~~sh
python3 -m growth.lens.faces
python3 -m growth.lens.relay
python3 -m unittest -v tests.test_faces tests.test_relay
python3 -m growth.lens.check ../toromi
~~~
