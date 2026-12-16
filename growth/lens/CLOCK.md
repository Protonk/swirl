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

## Two ways to ask about powers

Measure the three lengths in knocks. If each is an integer power with exponent at least three, [Theorem 1.1](https://www.alphaxiv.org/abs/2612.beals-conjecture-and-primes-of-order-three.pdf#page=1) gives a common prime $p$ of the bases. A hand of size $p^3$ survives this single operation. On side four, straight seed 4 at 92, a circle of 16 splits into two eights. Eight is sharp.

Now let the shorter circle supply the unit. Suppose the longer and the joined lengths in this unit are powers of positive rationals, each exponent at least two, at least one greater than two. The readings differ by one. [Theorem 9.1](https://www.alphaxiv.org/abs/2612.beals-conjecture-and-primes-of-order-three.pdf#page=40) leaves just eight and nine. The roots give $3/2$ and the ratio of the lengths gives $9/8$, [Eve’s first halving arrival](../../swirl/clocks.py). The hypothesis about the powers is an extra condition on the roads.

Both cases below occur on side four, straight seed 25, knock 61.

| Inputs | Operation | Longer and joined, in short laps |
|---|---|---|
| 1317, 1318 | Split 36 into 4 and 32 | $2^3,3^2$ |
| 148, 150 | Join 18 and 32 into 50 | $(4/3)^2,(5/3)^2$ |

The second desk needs the exception for two squares. These arithmetic consequences use the December 14, 2026 preprint. The [Lean guide](https://github.com/openai/math/blob/main/lean/docs/385.md) describes a separate proof of Beal. The post checks use integer counts and exact fractions.

~~~sh
python3 -m growth.lens.faces
python3 -m unittest -v tests.test_faces
~~~
