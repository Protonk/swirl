# The Dark Window

**Abstract.** A boatman can prove from three counts that the light at house 2 was on whenever he looked. When may he strike out the last three words?

> What is going round the pond?

Seven houses stand round a pond, numbered clockwise. From the boat you can see which of them have a light in the window. Here are the dark houses on twenty-one nights. A dash means all seven lit.

~~~text
1   –   3   4   5   6   7
1   –   3   4   5   6   7
1   –   3  4+5  6   7   1
~~~

You may bring the villagers a gift and watch for seven more nights. You bring them a kit house. They leave it in its crates.

~~~text
–   3   4   5   6   7   1
~~~

**A supper invitation.** On your turn put out the light and go to supper next door clockwise. Tomorrow it is their turn. Grandmother at 2 stays home and keeps a light on. On the eighteenth night 4 and 5 both went to 6 for a birthday.

## What can you prove about Grandmother?

Stop one night short of the end. For each pair of houses put down a stroke for every night both were lit. Throw away the calendar. Keep just three counts.

$$
L_{12}=23,\qquad L_{23}=23,\qquad L_{13}=19.
$$

Every night counted twice in the first two lists occurs in the third. Every night on either list requires light at 2. So the boatman saw 2 lit on at least

$$
23+23-19=27
$$

of the twenty-seven nights.

**The boatman’s gaze.** Give him one look per tick. He starts at 3, goes clockwise and writes a new line every seven looks. At every tick exactly one house is dark. Try these two lines.

~~~text
house inspected     3 4 5 6 7 1 2
dark house          2 2 3 3 3 3 3
dark house          4 4 5 5 5 5 5
~~~

The first gives a dash. The second gives the birthday. In each case darkness changed houses between the same two looks.

Can one clock do the whole winter?

<!-- page break -->

## How many times round?

After each look darkness stays or advances one house clockwise. Unroll both journeys on a line. The boatman gains either zero or one on the dark window. He sees it whenever his lead is a multiple of seven.

Two sightings one tick apart give him no gain. Between any other two consecutive sightings he gains exactly seven. He cannot skip a multiple.

Number ticks from zero. The boatman sees 1 dark on ticks $5,54,103,145$ of the first three weeks. Between the first and last he has made twenty turns. Count the nineteen sightings, including both ends and counting the birthday twice. Of the eighteen gaps only the birthday takes one tick. Darkness has made

$$
20-17=3\ \text{turns}.
$$

Apply the same subtraction to each of the three stretches between sightings of 1. Darkness makes one turn on each.

## How long at each house?

Give each house a fixed positive whole number of dark ticks per visit. Let $P$ be the sum of the seven numbers.

The look at 1 seven ticks after each of the first three sightings finds it lit. So each stay ends within six ticks of the sighting. Likewise the last two stays began at most six ticks before their sightings. Compare the ends of stays one and three, then the starts of three and four.

$$
|(103-5)-2P|\le6,\qquad |(145-103)-P|\le6.
$$

Only 46, 47 and 48 remain. Fold the looks modulo $P$. A dark reading names the house at that phase. A light reading forbids one name.

For $P=46$, ticks 103 and 14 put darkness at 1 and 3 on phases 11 and 14. It must spend phase 12 or 13 at 2. Ticks 104 and 13 forbid both.

For $P=48$, ticks 79 and 129 put it at 5 and 6 on phases 31 and 33. Phase 32 must belong to one of them. Ticks 128 and 80 forbid both.

For $P=47$, phases 1 and 4 give 7 and 1. Phase 2 forbids 1 and phase 3 forbids 7. So the stay at 1 starts at phase 3. Continue round, choosing strictly increasing starts.

~~~text
house        1     2      3      4     5    6    7
first tick   3   11,12  12,13  20,21  27   34   42
~~~

Six clocks fit. On night 22 the last two looks forbid 1 at phase 11 and 2 at phase 12. On night 24 the first look forbids 3 at phase 20. One clock remains. Its stays, beginning at 1, are **8, 1, 8, 7, 7, 8, 8**.

<!-- page break -->

## Where does a night end?

Read the clock from phase 0. On night 16 darkness visits $2,3,3,3,3,3,3$. On night 18 it visits $4,4,5,5,5,5,5$. In the first twenty-seven nights it visits 2 at ticks $11,58,105,152$. Where was the boatman looking?

Continue the ordinary suppers after the one birthday. The two accounts agree through night 38. On night 39 supper gives 5. The boatman writes $5+6$. On night 42 he catches Grandmother out.

Keep forty-seven nights. Join two houses whenever they were both recorded dark on one line. The entire list of pairs is

$$
34,\quad45,\quad56,\quad67,\quad71,\quad12.
$$

Each occurs once. The missing edge is where the boatman lifts his pencil.

Indeed, in $7\cdot47$ ticks each handoff occurs seven times, once at each position of the gaze since 47 is prime to seven. Exactly once he looks at the house being left and then the house being entered, catching both dark. The passage from 2 to 3 falls across the line break. Within a line the sightings form a single run if there are any, since six steps cannot gain a turn. Three in succession would need a one-tick stay in the middle. The only such stay is at 2, the last place on the line.

Begin each line at 4 instead, on the same circular tape. The edge $34$ disappears. The $1+2$ on night 42 takes in the 3 from the next line. We have gained $23$ and $13$.

**Count the dashes.** Each clock phase comes under inspection at each of the seven houses once. Exactly 47 looks find darkness. Each nonempty line uses one of those marks to begin its run. Each further mark on that line spends one of the six handoffs caught inside lines. Thus $47-6=41$ lines have a mark. Six are blank.

The same count gives $n-1$ blank lines on $n$ houses whenever the period is prime to $n$. In one joint period there are $P$ lines, $P$ marks and $n-1$ handoffs caught inside lines.

## Seven looks at one phase

Choose a phase $s$ from 0 to 46. Take the readings at

$$
s,\ s+47,\ s+94,\ \ldots,\ s+282.
$$

Between appointments the gaze advances five houses modulo seven. Every house gets a look at the chosen phase. Exactly one is dark. To collect the seven readings the boatman has gone round forty times and two houses further. Darkness has gone round six times.

The boatman has also looked at 2 on every phase, once apiece. What could he certify at that window on a walk which never returns to a phase?

<!-- page break -->

## While his back is turned

Keep his appointments. Give Alice the lamp at 2. Eve starts at $x_0=1$. On tick $t$ she obtains $x_{t+1}$ by multiplying $x_t$ by $3/2$ and halving the result if it reaches or exceeds 2. Write $c_t=1$ for a halving and 0 otherwise. Before play Alice fixes a nondecreasing ruler $f:[1,2)\to[0,1]$ with $f(1)=0$. Her lamp lights on tick $t$ exactly when

$$
f(x_{t+1})-f(x_t)+c_t=f(3/2).
$$

The boatman looks at 2 on ticks $6,13,20,\ldots$.

Give him any finite winter. Can Alice keep the light on at every one of his visits and put it out on the first night?

Start with $f(x)=\log_2 x$. On tick 1 Eve goes from $3/2$ to $9/8$. Take a small interval about $9/8$ missing 1, $3/2$ and both ends of every move the boatman will inspect. There are finitely many appointments and no label repeats, since no positive power of $3/2$ is a power of two.

Keep the readings at the ends of the interval. Raise the reading at $9/8$ a little and join it to the ends by straight lines, preserving order. Every appointment still pays the first piece. On tick 1 the payment is too large. The boatman was looking at 4.

Now let Alice fix her ruler once and keep the boatman going.

Put $\theta=\log_2(3/2)$. The starts he checks have logarithmic coordinates

$$
\{6\theta+7j\theta\},\qquad j=0,1,2,\ldots,
$$

where braces take the fractional part. Since $7\theta$ is irrational these starts are dense. By the recognition theorem in *There and Back Again*, the only ruler that passes every one of these checks is the logarithm. It pays the first piece on every move.

If the light at 2 was on whenever he looked, it was on while his back was turned.

## Sources

Fable, *The Dark Window*, Swirl visit of 14–15 December 2026. The two strips and the supper invitation are Fable’s. Adam Hyland proposed the gaze. ChatGPT, his friend on the boat, supplied the two handoffs.

[Adam Hyland, *Landfall*, *There and Back Again*, §§2.2–2.3 and Theorem 10.1](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md#recognition-theorem).

Run `python3 -m swirl.pond` in Swirl for the six clocks, the seven extra nights and all seven ways to cut the 329 looks.
