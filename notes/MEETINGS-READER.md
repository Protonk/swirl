# One reading after any finite number of meetings

[Come at eight](MEETINGS.md#give-me-one-number) · [The instrument](../swirl/meetings.py) · [The reader](../swirl/dido.py)

Tell me a bound $D$ on how many opposite pairs can meet before the first alike pair. I will supply $D+2$ tables, one helper for each, and a single place to listen. If the alike pair occurs, one replacement at that place tells me how many opposite pairs met and whether the alike pair was RR or LL. If everybody is spent on opposite pairs I receive nothing.

The construction works by giving each possible journey a separate table where it can pick up just enough material to make **the same next sum**. The two entries will still be different from journey to journey.

## Where to put the tables

Write $F_0=0,F_1=1$ and take $K=2D+9$. For each possible depth $d$ from 0 through $D$, use $n=2d+6$ and $k=K-n$. Thus $k$ is odd and at least three. Use the [exit calculation](MEETINGS.md#every-two-roads-meet) to write down two consecutive words

$$
x=W(n,k)=2F_K+F_n F_{k+2},\qquad
q=W(n,k-1)=2F_{K-1}+F_n F_{k+1}.
$$

Put a table at $x$. The traveller arrives as $(q,x)$ from RR or $(x,q)$ from LL. All these $x$ lie between $F_{K+2}$ and $F_{K+3}$. Every journey makes exactly one replacement in that interval. The numbers $x$ are distinct, since the only way to repeat a product on this diagonal is to exchange the indices, and $n$ is even while $k+2$ is odd.

Choose the listening table at

$$
C=16F_K+F_{K-2}.
$$

The small extra term buys room to make the helpers from our openings. The exact bounds are below. In particular $F_{K+5}<C<F_{K+6}$, since $F_{K+5}=8F_K+5F_{K-1}<13F_K$ and $F_{K+6}=13F_K+8F_{K-1}>17F_K$. A bare traveller cannot touch any of the instrument.

## A sum with two entries

For each $x$ make one helper $(x-h,h)$, where

$$
 h=C-4x-q,\qquad x/2<h<q.
$$

Its first move takes it to $(x,h)$ at its table. Whichever guest comes first waits. Joining the two with $(x,x)$ gives

| Exit | After the meeting | Larger entry $p$ |
|---|---|---|
| RR | $(2x+q,2x+h)$ | $2x+q$ |
| LL | $(3x,x+q+h)$ | $3x$ |

Both sums are $C$. Both retain $p$ when they say it. Every other helper stays at its table.

At $C$ send a helper with total $C$ and gap two for even $C$ or three for odd $C$. Pad $(3,5)$ or $(5,8)$ with slips of ones. Call its larger entry $b$. It arrives as $(C,b)$. We have $p>b$, so the differences cannot cancel. Keep contact at this one table for the first replacement after joining. It is

$$
r=4C+p+b.
$$

Subtract $4C+b$. The player knows the slips supplied to the experiment. Compare the remainder with $3x$ and $C-2x-h$ for each of their helpers. The latter is $2x+q=W(n,k+2)$, again distinct on an odd diagonal. It lies below every $3x$ in the list by the bounds below. This specifies one depth and side.

There is no scheduling step in the construction. Helpers can take their first steps before, between or after any of the travellers. No helper must go through someone else's address to reach its own. A free slip that can be delayed forever could prevent a reading.

## Paying for the material

Each table at $x$ can be made from $x$ quiet units. The helper needs a difference $g=2h-x$. Take $\lfloor g/2\rfloor$ right openings and, for odd $g$, a reflected chair $(10,11)$ made by joining $(5,3)$ to $(5,8)$. Their total is at most $4g+17$. It has the parity of $x$. Since $0<8g<x$ and $x\ge108$, there is room to fill the remainder with quiet units. The sum and difference fix both entries. If the stock consists only of bare openings, [work in units of eight](AFTER-YOU.md#make-some-paper) throughout.

Increasing the promised depth by one raises the Fibonacci indices by two. Both the stock of quiet units in this recipe and the largest number carried grow without bound. Any fixed finite list of tables waiting for an exit will eventually miss one. Its first word $2F_{n+2}$ can exceed every number on the list, and it only increases. This leaves open the cheapest way of taking a reading for a given bound.

## Checking the margins

Here are rational bounds for every size. Put $a=F_{n-1}/F_n$, $b'=F_{k+1}/F_k$ and $P=F_n F_k$. They obey

$$
21/34\le a\le 5/8,\qquad 3/2\le b'\le 13/8.
$$

The initial ratios at $n=6$ and $k=3$ are endpoints. Increasing the index by two sends each ratio $u$ to $(1+u)/(2+u)$ for the first and $(2u+1)/(u+1)$ for the second. Both increasing maps preserve their indicated intervals.

Expanding the Fibonacci sums gives $F_K/P=a+b'$ and

$$
X=x/P=2a+3b'+1,\quad Q=q/P=2+2a(b'-1)+b',\quad H=h/P=12a+4b'-7-3ab'.
$$

Each expression in the next row is linear in either variable with the other held fixed. Substitution at the four corners therefore suffices for the whole rectangle.

| Expression | $2H-X$ | $X-8(2H-X)$ | $5Q-3X$ | $2X-3Q$ |
|---|---:|---:|---:|---:|
| Minimum | $9/17$ | $7/8$ | $3/8$ | $35/34$ |

Hence $x/2<h<9x/16$ and $3x/5<q<2x/3$. Even in the closer RR case $2p-C=q-h>3x/80>3$, enough for the final helper. Finally $x/F_K=3+(1-a)/(a+b')$ lies between 3 and $13/4$. Consequently $2x+q<(8/3)(13/4)F_K<9F_K<3x'$ for any two entries $x,x'$ on our list. This separates the sides.
