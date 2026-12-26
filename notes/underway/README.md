# Already under way

A traveller sets out with 7 and 2, makes an addition and has (7,9) in hand. We can decide later where we need that traveller. We can even leave the decision to a meeting of three other people.

**The meeting makes two things at once. One helps to set the appointment. The other helps the traveller keep it.** The route between them takes paper. A refusal along the way does some of the work.

The [opening game](../../welcome/opening.md) starts with two positive whole numbers on each paper. Replace the smaller entry by the sum and say what you write. Equal entries have no move. A join uses up two papers to make one, adding left to left and right to right.

## What a refusal can do

Start halfway through the journey. Our traveller now has (70,74). Someone has just written 76 in one of two columns. There is a vacant place beside their paper at [the desk](../room/side.md).

When you offer a paper to the vacancy, make an addition. Your paper stays if you and the resident wrote in the same column and said different numbers. Otherwise you get it back, with your addition on it.

Once both places are full, a visitor can bring them together. The visitor makes an addition, reflects the new word about the entry kept on that paper and tries to touch the two marks with the reflection and the kept entry, in either order. On a match the residents join. The visitor always keeps the result of that addition.

Bring two separate pieces of paper, each bearing (1,2). Put the first at the vacancy and the second in a holder beside it.

**If the resident wrote 76 on the left**, the first paper writes 3 on the left and stays. The full desk gives the waiting paper its opportunity. It too writes 3. Reflecting 3 about 2 gives 1. The marks are 76 and 3. The waiting paper comes out as (3,2).

**If the resident wrote 76 on the right**, the first paper writes 3 on the left and comes back. Send the returning paper into the holder. It pushes out the waiting (1,2) untouched. Send the very paper that came back to the vacancy again. It writes 5 on the right and stays.

There is one exit to our traveller. It takes the paper from the holder in the second case and the paper returned by the full desk in the first.

| What stayed | What reaches the traveller | After joining to (70,74) | What the traveller writes | Reflected about 76 |
|---|---|---|---:|---:|
| (3,2) | (3,2) | (73,76) | 149 | 3 |
| (3,5) | (1,2) | (71,76) | 147 | 5 |

Either way the traveller keeps the appointment. Exchange the two deliveries in the table and both fail. [Try all four contacts.](controls.py)

The two occurrences of (3,2) in the first row are different pieces of paper. In the second row the returned paper can push out the other one **before it has earned its own place**. Our traveller can already have made the join while there is still a vacancy. Only a full desk can receive the traveller's offer.

We supplied the holder, its two paths, exclusive places and the right to hold each paper until its operands arrive. Waiting for a paper gives nobody the information that it went elsewhere. Take away the returned paper in the second case and everything there waits.

## Where did seventy-six come from?

[Last time](../room/README.md), 76 came from joining two papers that had said 13 and 34. Keep that preparation and the two rows above work. Let the resident (47,76) take one more step to (123,76) and our arrangement fails. Choosing (70,74) in advance bought most of the answer.

Start again. Let the traveller make the promised first addition, (7,2) to (7,9). Leave that paper in a place where it can join whatever comes down one particular road.

Elsewhere, two additions leave (30,31) and (33,34) on a desk. Another worker brings (3,34), writes 37 and reflects it about 34 to get 31. The meeting succeeds. Follow both papers.

| Paper leaving the meeting | What it meets | Result |
|---|---|---|
| The joined residents (63,65) | Our traveller's (7,9) | (70,74) |
| The worker's (37,34) | A third little paper, already moved to (3,2) | (40,36) |

The second join uses the [plain joining rule](../../formal/Swirl/Vacancy.lean). Put its result in the right place at the next desk. Let it cross into the left place by making its addition. It writes 76 and leaves (40,76). The vacancy is ready. The first join has prepared our traveller for it.

Turn only the worker's incoming (3,34) round. The same 37 meets the same 31 and 34. This time (34,37) joins (3,2) to give (37,39), which crosses to (76,39). The same traveller is ready. The other paper now comes out of the holder.

Neither road has to arrive first. The bench tried every order of enabled operations after the traveller's departure in these two deals. All 92 orders in the first deal have one outcome. All 42 in the second have another. These counts belong to the bench. Paper holders do no counting.

## Vary the appointment

There is no 76 in the [wiring](../../swirl/underway.py). Take two independent papers $(m,1)$ and $(n,1)$ with $m,n>1$. Let each move. Let the first visitor bring 3 and $k>3$ in either order.

The visitor keeps $k$, writes $k+3$ and reflects it to $k-3$. The first meeting occurs exactly when the two earlier marks $m+1,n+1$ are $k-3,k$ in some order. This condition is tested by the two contacts. On a miss both resident papers stay and the visitor keeps the new paper.

For the following calculation only, write $D=2k+8$. Follow the two outputs of a hit.

* The residents join to $(2k-5,2k-3)$. Our traveller has (7,9). Together they make $(D-6,D-2)$.
* The worker brings $k+3$ beside $k$. Joining (3,2) to that paper and crossing writes $D$, whichever side the worker wrote on. The two possible column differences before crossing are 4 and 2 in magnitude, so both crossings can happen.

The holder now supplies either (3,2) or (1,2). Those two possibilities turn the traveller's paper into $(D-3,D)$ or $(D-5,D)$ respectively. If $x$ is the little mark that stayed, the next call is $2D-x$. Reflect it about $D$.

**We can choose the traveller's first paper before any of the other three numbers.** The other hands still have to meet. In the [independent census](replay.py), $m,n$ range separately from 2 through 12, and $k$ from 4 through 13, with both column orders for the visitor. Of 2,420 deals, 32 produced both meetings and 2,388 left the first desk waiting. This is a count of deals in that box. No probability law for arrivals is assumed.

### Why waiting alone could never do this

A visitor able to meet $x<y$ must have $y-x$ beside $y$. Continue on the same paper without joining. After the addition the next available marks are

$$
(x,y)\longmapsto(y-x,2y-x).
$$

The next smaller mark after that is $y$. From there the smaller mark keeps increasing. If $x$ was 3 or 5 and $y$ was at least 11, all later opportunities have smaller mark greater than 5. Every [crossing from a ready pair](../room/side.md#a-supply-we-can-choose-in-advance) writes at least 12.

At 10 the assertion fails. A worker with (5,10) can meet 5 and 10, then 5 and 15. [Sol's proof](../../formal/Swirl/OnRoad.lean) includes arbitrary stretches of unheard ordinary moves.

## Two people leave with 147

Let the first meeting work at 31 and 34 again. Give the first worker (29,2) instead of (30,1). Both write 31. All the public numbers at the first meeting agree. When our traveller arrives at the second meeting the paper says **146**. It misses.

Can the fact that the second meeting took place tell somebody what those earlier workers erased? Give the first visitor freedom to change both entries too.

| Initial additions | First visitor | Joint paper after the second meeting | Paper in the traveller's hand |
|---|---|---|---|
| (30,1) and (33,1) | (3,34) | (43,81) | (147,76) |
| (28,6) and (4,31) | (1,35) | (42,81) | (147,76) |

Both meetings work in both histories. The traveller holding (147,76) has no way to choose between them from that paper alone.

Before the two surviving papers part company, let each reflect its larger entry about its smaller one.

| Joint paper | Traveller | What happens if agreement releases the next crossing |
|---|---|---|
| $43+43-81=5$ | $76+76-147=5$ | The joint paper writes 124. |
| $42+42-81=3$ | $76+76-147=5$ | Both papers stay. |

The fitting needs equality. It has no setting at 3 or 5. The comparison costs simultaneous access to the two surviving papers and the right to hold them for the result. The papers remain usable.

With the wiring and four fixed supplies above, **agreement establishes that the first visitor erased 3 and both earlier workers erased 1 in the right column**. Those three hands can start with arbitrary positive unequal entries. Nobody at the exit has to receive the earlier words.

[Here is the calculation and where the conclusion fails.](mirrors.md)

## Use the papers again

Let the agreement release the crossing. Route the surviving traveller to the vacancy. If refused, return that same paper to the vacancy. When it stays, the worker has no paper to offer. There is no instruction to stop after a certain number of attempts.

| At the first meeting | The two survivors | After crossing and returning | Marks for the next appointment |
|---|---|---|---|
| (34,3) writes 37 | (79,41) and (149,76) | (79,120) and (149,225) | 120, 225 |
| (3,34) writes 37 | (43,81) and (147,76) | (124,81) and (370,223) | 124, 370 |

The same seven pieces of paper went in, with one turned over. Five joins leave two papers. Both pairs can work again if another visitor arrives.

A visitor who could meet 120 and 225 would need (105,225) in some order. No ordinary addition could have produced that paper. For 124 and 370 the road can be longer.

~~~
(122,124) → (246,124) → (246,370) → (616,370)
~~~

Reflect 616 about 370. There is the 124.

For the first orientation the marks are $3k+18,6k+21$. For the second they are $3k+22,10k+30$. Apply the [bounds on earlier work](../room/side.md#where-did-we-get-the-next-visitor). In the second orientation one preceding addition is always possible and two are possible exactly when $k<36$. At 36 the marks are 130 and 390. The paper we would need two steps back is **(130,130)**.

This last road is a possibility anyone can check. The seven papers have made no eighth visitor.

## Build with the parts

[The stations](../../swirl/underway.py) have named places for paper. An operation takes its inputs together. Each of its outputs can go into the next operation. The actions use [the existing desk and mirror](../../swirl/dido.py) and [the arithmetic exported from Lean](../../swirl/slips.py). The names, wiring, access to the next operation and exclusive custody of each paper are equipment we supplied.

From the repository root, try changing any of the last six inputs after the traveller starts.

~~~python
from swirl import underway as way

stock = way.START.fire({"start": (7, 2)})
stock.update(one=(30, 1), two=(33, 1), visitor=(3, 34),
             seed=(1, 2), lead=(1, 2), helper=(1, 2))
survivors = way.run(stock)
print(survivors)
print(way.run(survivors, {"test": way.CHECKED_CROSS, "return": way.RETURN}))
~~~

The runner picks one legal order. A bench can see when no station has the required inputs. No participant receives that observation. Withhold a paper indefinitely and the device can wait indefinitely.

~~~sh
python3 -m notes.underway.replay
python3 -m unittest -v tests.test_underway
python3 formal/check.py
~~~

[The controls](controls.py) change the helper and move the resident. [The bench](replay.py) keeps the histories. [The tests](../../tests/test_underway.py) vary the order of operations, delay a return, substitute papers and exercise the next appointment.

[Feeder](../../formal/Swirl/Feeder.lean) checks the first meeting. [Cradle](../../formal/Swirl/Cradle.lean) accounts for the two exits. [Underway](../../formal/Swirl/Underway.lean) connects them and keeps the stock on a miss. [AfterUnderway](../../formal/Swirl/AfterUnderway.lean) proves the two ways back into a full desk. The proof concerns the stated connections. Order enumeration is a separate finite check.
