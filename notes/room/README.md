# When is an empty place ready?

There are two places for paper. Both are occupied. I want you to leave a number here, and I would like the next person to have the same opportunity.

In [the mirror experiment](../reflection/README.md) I began with two empty places to write numbers. This time the two places hold **working slips**. There is more on the desk. We will need it.

## Arriving at a full desk

Use the [opening game](../../welcome/opening.md) throughout. Replace the smaller of two positive whole numbers by their sum. Say what you write. Equal entries cannot move. A join spends two papers to make one by adding the columns in place. It says nothing.

Two workers have made an addition apiece.

| Before | Paper left on the desk | Last call |
|---|---|---|
| (5,8) | (13,8) on the left | 13 |
| (13,21) | (34,21) on the right | 34 |

The larger number on each paper is its last call. Reflect 13 about 34. If you write 55 with 34 beside it, you can work the two contacts. You bring (21,34). You make the addition and keep the resulting (55,34).

**What did your arrival accomplish here?** The two contacts together let the resident papers join. Put the result on the right. Now there is room on the left.

| What happened | Left place | Right place | In your hand |
|---|---|---|---|
| You arrive | (13,8) | (34,21) | (21,34) |
| You say 55 and the residents join | — | (47,29) | (55,34) |
| The joined paper says 76 and crosses | (47,76) | — | (55,34) |
| You say 89 | (47,76) | — | (55,89) |
| You say 144 | (47,76) | (144,89) | — |

The first empty place belongs to the resident. It can move across. The second empty place is open to a visitor. The two vacancies have different uses. Neither needs to carry an instruction about whose turn it is.

Why did you walk past the second one with your eighty-nine?

## The price of taking the first offer

We predicted that the first offer would do. Seat (55,89). The marks are now 76 and 89. The next appointment is possible. Reflect 76 about 89 to get 102. Someone with (13,89) can say it.

Let them in. The residents (47,76) and (55,89) join to (102,165), then say 267. The new visitor has (102,89). Seat their first offer, (102,191).

The new marks are **267 and 191**. Reflect 267 about 191. Who can write 115 by adding a positive number to 191?

This failure is general. Seating the caught visitor on its first return move cannot give increasing marks two rounds running. [The calculation is below.](#why-two-early-refills-fail)

## Which papers may stay?

Here is the extra comparison we tried. When the left place alone is occupied, compare the smaller entry on that paper with the smaller entry the visitor is about to erase.

**The visitor makes the addition. Leave the resulting paper on the right if the number erased exceeded the smaller number on the left. Otherwise keep walking with it.**

On your first return you erased 34. On your second you erased 55. The left paper had 47. You left 144 with 89 beside it. The marks 76 and 144 can receive someone at 212.

You need never come back yourself. After the 76, someone carrying (48,49) could have left (97,49) instead. Now the marks are 76 and 97. A different appointment is possible.

This is a sufficient rule. It can turn away a usable paper. We bought a comparison between entries on separate slips. The ordinary move already selects the smaller entry on each. Their ability to compare across the desk is a further grant.

## When the place stays empty

Start with (3,2) and (3,4), made by moving (1,2) and (3,1). A visitor with (1,4) writes 5 with 4 beside it. Both contacts work. The residents join to (6,6).

The left place is empty. The right paper has no move. Every visitor must keep their paper. Under these rules no amount of further travel can put a mark there.

[A reading from the pond](pond.md) goes one step further. Let the observer see the resident in transit. Both places can appear empty at once. Who can write then?

## What we supplied

There are two places, two columns on each paper and a rule about which side receives each result. No third storage place on the desk, reset instruction, counter or first-arrival signal is used. The arrangements of the paper do different jobs.

* **Both occupied.** Present an actual addition to the mirror. The contacts compare its new word with the reflection and its other entry with the right mark, on that same paper. On a miss the worker goes away with the result and the residents stay. On a match the worker also keeps the result and the residents join into the right place.
* **Right alone.** Only this paper may act here. Its addition moves it across. A visitor can wait or work elsewhere.
* **Left alone.** Apply the comparison above. A successful deposit costs the visitor the paper. It is now an operand of the next join.

We supply the contact that enables the join and the exclusive movement of paper. All joins keep column order. Choosing access, looking at both smaller entries and disposing of two occurrences in one join are real powers. Two indelible numerical marks alone cannot do this. Replacing a mark by a reflection keeps the number of occupied places unchanged.

Even a desk ready for another appointment can wait forever. Each completed round consumes one paper from the combined stock of residents and visitors. Starting and finishing with two on the desk therefore costs a new paper each time. Lean constructs a supply for any requested finite number of rounds. The construction chooses a matching visitor. It gives nobody in the world a list of the future.

## Why the comparison works

Write $x<y$ for the two marks and $l,r$ for the other entries of the left and right papers. Because the marks came from additions,

$$
l<x<2l,\qquad r<y<2r.
$$

Suppose the join has a move. Its call and its retained entry are

$$
U=x+y+l+r,\qquad M=\text{larger column sum},\qquad y<M\le x+y.
$$

The resident now holds $U,M$ with $M<U<2M$. Take any visiting pair $p<q$ that passes the comparison, so $M<p$. Its successor has entries $p+q,q$. The new mark $p+q$ exceeds $U$ by at least three. The difference between its columns is $p$. The difference on the resident paper is $U-M<M$. These two differences cannot cancel in a join, whichever way round the visitor arrives. Thus the next join can move.

The earlier visitor has entries $z=2y-x$ and $y$ after making contact. If they keep returning alone, the entries offered for erasure are

$$
y,\quad z,\quad V=z+y=3y-x.
$$

The first is below $M$. The last exceeds $x+y$, hence exceeds $M$. They succeed on the second or third return move. Nobody has to count. For a case needing all three try the residents (13,12) and (14,13). The threshold is 27. The erasures are 14, 15 and 29.

### Why two early refills fail

Take the first offer each time. After one round the marks are $U,V$, with $M,z$ beside them. If $U<V$ and a second join can move, the next marks would be $U+V+M+z$ and $3V-U$. The first exceeds the second by

$$
2U+M+z-2V=3x+2l+2r+M-2y>4x.
$$

We used $2l>x$, $2r>y$ and $M>y$. Even when all the operations succeed, the next appointment is lost.

## Replay

From the repository root run

~~~sh
python3 -m notes.room.replay
python3 -m notes.room.pond
python3 -m unittest -v tests.test_make_room
python3 formal/check.py
~~~

[The bench](replay.py) chooses the applicants. [The running fitting](../../swirl/dido.py) receives only the two places and the present worker. [The tests](../../tests/test_make_room.py) try both orientations of the visitor for every increasing pair of postmove papers with entries through 12.

[Vacancy](../../formal/Swirl/Vacancy.lean) accounts for paper. [Room](../../formal/Swirl/Room.lean) proves the comparison, the return and repeated provision. [Refill](../../formal/Swirl/Refill.lean) checks the early alternatives.

**For the next traveller.** Can the comparison be made by the work the two papers already owe, if neither can inspect the other's smaller entry?

[Give the visitor the mirror.](side.md)
