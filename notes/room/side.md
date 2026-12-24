# Could you have walked here?

Two people have made room for me. One of them has written 76. I have a piece of paper with 2 and 1 on it. I can write 3.

In [our last arrangement](README.md) I would have to erase a number greater than 47 to earn a place here. This time three will do. It changes who can come after me. The person who meets us at 76 and 3 could have made an ordinary addition on the way here. The person who meets us at 76 and 89 could never have arrived by that route.

We gave up the comparison of the two smaller entries. **We can keep the next appointment possible without settling which of us wrote the larger number.** We use the columns we wrote in and a test of whether our words agree. We also let either place on the desk meet the centre of a mirror.

## A number in its place

Take two columns on each slip of paper. Replace the smaller entry by the sum and say what you wrote. If the entries are equal the paper has no move. A join spends two papers, adding left to left and right to right. The two places on the desk each hold a paper.

Start with the [same two additions as before](README.md#arriving-at-a-full-desk). They left (13,8) and (34,21). A visitor with (21,34) writes 55 beside 34. The visitor keeps that paper. The residents join to (47,29). In the act of crossing into the empty place, the joined paper writes 76 on the right.

~~~
          first place    second place    in my hand
before      47   76           —             2   1
after       47   76         2   3             —
~~~

I write 3 on the right. We wrote in the same column and we said different numbers. I leave my paper there.

Why care about a column? Every successful addition on a positive paper puts the larger number where the writing happened. When we next join, both papers contribute more to the right. The join will have a move. Our numbers could be very far apart indeed.

Why care about different words? We need somebody to be able to work the two marks. Equal marks would require a zero on the incoming paper.

## Who brings the mirror?

When both places are occupied, the visitor reflects the number just written about the entry kept on that same paper. The image and the kept entry must touch the two displayed marks, in either order. A match lets the residents join. The visitor keeps the result of the addition whether it matches or misses.

At the first meeting, reflecting 55 about 34 gives 13. After I leave my three the desk holds 76 and 3. Watch another visitor make **two** additions.

| Where | Paper coming in | Paper going out |
|---|---|---|
| On the road | (73,3) | (73,76) |
| At the desk | (73,76) | (149,76) |

Reflect 149 about 76. The image is 3. The residents join to (49,79) and cross by writing 128. Someone else can now leave a mark.

There is one mirror operation on the arriving paper. We supplied the ability to make the two contacts in either order. Nobody sorts the papers or turns one over. The two contacts must be made together. [A second 55 can miss.](counterfeit.md)

This recovers a case we had written off. Let the visitor who wrote 55 take the vacancy with 89. Give the next visitor (89,13). Both can leave their first offer.

| Marks on the desk | Visitor before contact | Contact | Crossing | First offer left behind |
|---|---|---:|---:|---:|
| 13, 34 | (21,34) | 55 | 76 | 89 |
| 76, 89 | (89,13) | 102 | 267 | 191 |
| 267, 191 | (76,267) | 343 | 725 | 610 |

The old mirror was fixed to the right place. After the second row it asked for 115 beside 191. With the mirror in the visitor's hand, 343 reflects about 267 to give 191. The two residents stay where they are until the join.

## What became of the old comparison?

Turn the first resident (13,8) round before the first meeting. The same visitor still writes 55. The joined resident still crosses by writing 76 on the right. Offer (46,44) to the vacancy in both trials.

| Resident after crossing | Visitor after addition | Old decision | New decision |
|---|---|---|---|
| (47,76) | (46,90) | Keep walking. 44 falls short of 47. | Stay. |
| (42,76) | (46,90) | Stay. 44 exceeds 42. | Stay. |

Give the reader the visitor's entire paper. With only the resident's current word and written column the old decision is impossible to reproduce. Both new joins can move.

Now turn **all** the papers over together, leaving the two places where they are. The same callers stay and go. Every resulting paper is turned over too. Turn the visitor alone and an 89 that would have stayed now leaves. The join already pairs columns across papers. We have given the entrance access to that pairing before the papers are spent.

[Try removing either test.](counterfeit.md) With just two answers available, whether columns agree and whether words agree, each other combination has a genuine pair that would lose the next meeting. This limit concerns a decision made from those answers alone.

## How much of the road must reach the desk?

A visitor taking ordinary steps writes on alternating sides. The words strictly increase. Among four consecutive additions two write on the resident's side, and at most one of those can repeat its word. **Any live stranger** given those opportunities can fill the vacancy. Nobody counts to four.

Four can be necessary. Start with (4,5) and (5,6). A visitor with (1,6) writes 7 and keeps (7,6). The residents join to (9,11), cross and leave (20,11).

| Visitor's next word | Column | What happens |
|---:|---|---|
| 13 | Right | Other column |
| 20 | Left | Same word |
| 33 | Right | Other column |
| 53 | Left | Paper stays |

Two different words offered on the required side suffice even if they come from strangers to one another. The first one that fits ends the vacancy. The entrance never has to establish that two offers occurred.

Here is the danger in saying that a visitor keeps returning. Go back to (47,76) and let the holder of (55,34) make an addition away from the desk between visits.

| Written away | Offered here |
|---:|---:|
| 89 | 144 |
| 233 | 377 |
| 610 | 987 |

Every offered word lands on the left. This can go on for as long as we please. The desk hears nothing of the other additions. There is no signal that the visitor has missed an opportunity.

## Where did we get the next visitor?

Each round still consumes a paper. We can provision any finite number of rounds by choosing a matching visitor each time. That freedom conceals a difficulty.

Write the two distinct marks as $x<y$ for the calculation. The visitor must keep $y$ and write $2y-x$. Its **input** therefore has entries $y-x$ and $y$. The desk at 76 and 89 can be opened with (13,89). No ordinary move on a positive paper can produce (13,89). It would have to erase 76 while keeping 13.

How far back can we follow an uninterrupted series of ordinary additions on the arriving slip?

| What we require before contact | Exactly when possible |
|---|---|
| A live paper supplied as it stands | $0<x<y$ |
| One previous addition | $2x<y$ |
| Two previous additions | $2x<y<3x$ |

For one previous addition the paper before it must have been $(y-x,x)$ up to order. It can erase $x$ only if $x<y-x$. For another earlier addition that paper must itself be obtainable. Erasing $y-2x$ while keeping $x$ requires $0<y-2x<x$. Each calculation also constructs the required inputs. These are possibilities. A silent join or a supplied opening changes what we can infer.

At 3 and 76 the traveller can have made one previous addition. Two are impossible. We chose (73,3) on the bench. Nothing in this construction brings that worker to our door.

## A supply we can choose in advance

The least two different calls are 3 and 4. Their papers must carry at least 2 and 3 beside them. Every successful crossing from two such distinct genuine marks therefore writes at least 12, the sum of all four entries.

Give the vacancy a fresh (1,2) in **either** order. It will say 3 and, if it has to, 5. Neither can equal the resident's word. One will be written on the required side. For this supply we can even dispense with the equality test. We paid for that economy by choosing what kind of paper could approach.

Since twice five is less than twelve, the new appointment always allows a visitor with a previous addition. The little paper can be chosen without knowing which desk it will reach. The appointment it makes still asks for a particular visitor.

**Can we arrange for that visitor to come from work already under way, before anyone knows which vacancy the little paper will find?**

[Let the traveller set out with 7 and 2.](../underway/README.md)

## Replay and proofs

From the repository root run

~~~sh
python3 -m notes.room.side
python3 -m notes.room.counterfeit
python3 -m unittest -v tests.test_written_side
python3 formal/check.py
~~~

[The desk](../../swirl/dido.py) receives the places and the current worker. [The bench](side.py) chooses access and supply. [The tests](../../tests/test_written_side.py) try every live visitor and every resident produced by a move with resulting entries through 12. They exercise the next contact and crossing. The test of earlier moves checks both orders for marks through 20.

* [Knock](../../formal/Swirl/Knock.lean) proves equivalence to the two placements of the original grip on one move. [OpenDesk](../../formal/Swirl/OpenDesk.lean) proves actual admission, repeated provision, the hidden comparison and the four-offer example.
* [Side](../../formal/Swirl/Side.lean) checks the admission rule, the limit of the two answers and missed visits. [TurnDesk](../../formal/Swirl/TurnDesk.lean) turns all the papers together.
* [PreviousMove](../../formal/Swirl/PreviousMove.lean) gives both strict bounds. [SmallHand](../../formal/Swirl/SmallHand.lean) checks the lower bound on a crossing and the two orientations of (1,2).
