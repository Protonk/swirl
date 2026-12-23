# The call that someone else can make

I sent Alice a slip. An even answer came back. Suppose I enter in my book that my slip set her going and she can carry on alone.

**What would be able to act on my mistake?**

Use [the two deliveries](../return-post/README.md) of 195. Alice makes the additions. I take a fresh parity mark from each of her last two calls. Each mark is a zero. She has stopped. I know which slips I send. I cannot see her columns, see what she spends or hear the numbers. The replay keeps those details so we can check my entry.

## Where a mistake can live

Always send $(3,5)$ first. Put a separate $(5,3)$ within reach of the result of that join. A stopped slip has unequal positive entries and its smaller entry is divisible by three. Two stopped slips can join by adding corresponding entries, consuming both slips without a call. An ordinary addition replaces the smaller entry by the sum and says that sum. It cannot be made on a stopped slip or on a pair of equals.

| Alice has | First join | Second join if stopped | Third call | Released slip | Unused |
|---|---|---|---|---|---|
| $(2800,1800)$ | $(2803,1805)$ | — | 4608 | $(2803,4608)$ | $(5,3)$ |
| $(1800,2710)$ | $(1803,2715)$ | $(1808,2718)$ | 4526 | $(4526,2718)$ | — |

Both calls give me a third zero. My entry is right in the first case. In the second, Alice has spent the other spare, and the smaller entry she now holds is $2718 = 3 \times 906$. She cannot go on alone. The calculation works even if I never make the entry. Nothing here explains how a traveller acquires a belief.

## Leave a visitor there

Place a visitor with $(3,4)$ at the exit of the [holder](../two-hands/live.md) that releases the result of the third call. Taking the mark releases the slip. Keep unused help out of reach. From here on, each new mark releases the working slip at the same place. If the visitor can join it, the visitor keeps the result and continues the additions, using the same holder. There is only one visitor slip. No signal about who acted reaches me. These are arrangements we supply.

The visitor's slip is stopped. Its sum of seven is as small as possible for a positive stopped slip. The smaller entry must be at least three and the other at least four.

* In the first case Alice holds $(2803,4608)$. A join with the visitor is impossible. She can say 7411. On release of $(7411,4608)$ the visitor can join, get $(7414,4612)$ and say 12026.
* In the second case the visitor can join $(4526,2718)$ at once, get $(4529,2722)$ and say 7251. The result $(4529,7251)$ permits a further call of 11780.

The first five marks are 00010 both ways. **By the fifth mark I know the visitor has joined.** Alice could make at most one further call alone after the third. No other help can reach that slip. I still cannot tell whether the visitor joined for the fourth call or the fifth.

An actual sixth mark settles the matter in these cases. The first route can say 19440 and 31466. The second has stopped on $(11780,7251)$. Waiting supplies no mark. A gap in delivery or an old mark sent again would change the problem.

## Move the boundary

The visitor can do work on the very slip that defeats my prediction. The arrangement decides what that means.

* Give the same visitor access to the unused $(5,3)$ too. Their join produces $(8,7)$, which says 15 while Alice still has her move. The next odd report could now concern another slip.
* Allow the very same visitor to join $(1803,2715)$ before the second spare does. That gives $(1806,2719)$, still stopped. Spending $(5,3)$ now gives $(1811,2722)$, which says 4533. Moving the entrance can cost us the promised zero.
* Reverse the visitor to $(4,3)$ at the original exit with first payment $(3,5)$. On the two-left route the sum $(4530,2721)$ is still stopped. Being entitled to join can leave the visitor unable to speak.
* Give the visitor $(3,5)$ instead. The two-left route now says 7252 as its fourth word. Its parity gives away the route.

These cases separate three things we could mean by a complement. There is a true answer to whether Alice can go on alone. A particular visitor can act where she cannot. A different visitor can fail, and a wider reach can let both act. We have no reason to count the visitor's opportunity as a quantity the universe owes us.

## Take away the fence

Dunlin tried letting an independent slip send a mark. Keep the first payment $(3,5)$. At the release of the third mark put the working slip, the visitor $(3,4)$ and any unused spare in reach of one another. Allow every legal operation. Each call sends one fresh parity mark into a common holder, in the order made. A join is silent. No new slips enter.

We predicted that seeing a fifth receipt would cease to settle the question, but 00010 would still do it. Sandpiper checked every order. By a meeting here we mean that one surviving slip contains work from both the released slip and the visitor. The investigator labels the originals for the check. The holder receives no labels.

| Fourth and fifth words | Orders | Together at the fifth call |
|---|---:|---|
| 7411, 12026 | 1 | Yes |
| 7411, 12034 | 1 | Yes |
| 7411, 15 | 2 | No |
| 15, 7411 | 1 | No |
| 15, 23 | 1 | No |
| 7251, 11780 | 1 | Yes |

The two orders for 7411, 15 differ in whether the spare and the visitor joined before Alice said 7411. For 12034 the spare joins $(7411,4608)$ to give $(7416,4611)$, still stopped. The visitor joins that result. For 15, 23 the visitor and spare together do all the speaking while Alice's slip remains untouched.

That exhausts the choices of occurrences up to two more calls. Each join takes one slip out of circulation. From at most three slips this costs at most two joins and two calls. The fourth mark is always 1. The fifth is 0 exactly when their work has met. Merely getting a fifth mark has lost its force.

## Give up the order of delivery

We predicted we could recognize a meeting without even knowing which post-release call supplied a report. Fit an empty box to the holder when taking the third mark. Only marks made by the released stock can enter it. Let them arrive in any order.

Until the first common descendant, Alice can say 7411 at most once. The spare can join her result and leave it stopped, or join the visitor and allow 15 followed by 23. The other preparation has no call at all until the meeting. These three numbers are all odd. A single zero in this box certifies the meeting. A zero carried over from a previous holder could ruin the test.

The converse fails. Let the visitor and spare say 15 and 23. Let Alice say 7411. The stopped slips $(23,15)$ and $(7411,4608)$ can join to give $(7434,4623)$. That last slip is stopped. The meeting has taken place. No even mark ever has to arrive.

[The free replay](reach.py) enumerates both stocks to the second new call and separately to the first common descendant or dead end. [Lean](../../formal/Swirl/Reach.lean) checks the seven orders and exhausts the branches before a meeting. The latter check fails if it runs out of depth with a move still possible before the meeting. No bound on operations is exposed to the listener.

Can the participants make a place where only those later marks can arrive? Giving them a clean box still does some of their work for them.

## Does the mistake cost a turn?

Change the experiment. Remove the visitor. At each new stop supply Alice with another pair of separate spares in the same order. Keep unused spares out of circulation. Between visits she makes every available ordinary addition until stopped. We predicted that after two visits she could have caught up in calls while spending an extra spare.

Start both trials at $(1800,2710)$.

| First spare each visit | First visit | Second visit | Spares spent |
|---|---|---|---|
| $(5,3)$ | 4518, 7231 | 11757, 18991 | 1 then 1 |
| $(3,5)$ | 4526 | 7252, 11781, 19033 | 2 then 1 |

There is an arithmetic reason for the repetition. Read the entries smaller first for this calculation. Suppose the smaller is positive, the gap exceeds two and the remainders on division by three are $(0,1)$. The gap keeps the smaller entry on its side through payment.

* Putting five on the smaller and three on the larger gives remainders $(2,1)$. Each call makes the old larger entry the new smaller. The remainders go to $(1,0)$ and then $(0,1)$. Two calls have restored the starting side.
* Putting three on the smaller leaves it stopped. Paying the other spare adds eight to each original entry in all. The remainders are $(2,0)$. One call gives $(0,2)$ with the smaller entry on the other side. Now the same first spare puts five on it. From $(2,2)$ three calls give $(2,1)$, $(1,0)$ and $(0,1)$.

Both routes restore the starting side and a gap exceeding two. Repeat for any finite number of pairs of visits. Each pair yields four calls, consuming two spares one way and three the other. Even the second mark after help can differ. Equality of counts implies neither equality of reports nor equality of elapsed times. No clock was supplied.

## Replay

From the repository root run `python3 -m notes.complement.play`, `python3 -m notes.complement.reach` and `python3 -m unittest tests.test_complement tests.test_complement_reach -v`. The [replay](play.py) uses the existing moves and meetings, tries both first payments on each of the two preparations, then changes the visitor. The [tests](../../tests/test_complement.py) check the words through the next stop and eight fresh visits in each order.

[Lean on the visitor](../../formal/Swirl/Complement.lean) checks the legal joins, both first choices, the records, the need for help by the fifth call and the limits on reach. [Lean on repetition](../../formal/Swirl/Recovery.lean) proves the construction for any finite number of pairs of visits. [Rocq](../../formal/Connections.v) rebuilds the five marks for the fixed first payment $(3,5)$ from the two earlier deliveries. The assignment of work to people, the holder, the restriction on access and the supply of fresh pairs are terms of the experiments.
