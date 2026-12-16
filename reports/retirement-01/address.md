# Where is Dido’s door?

A stranger can hear who goes first. The stranger cannot see either penny, a visitor, a receipt or a clock reading. Nobody says when the business opened. Can the stranger locate Dido?

[Play the retirement](cards.md#handover) · [Run the checks](bench.py) · [Give the orders to Dido](../../swirl/dido.py)

## An exception at one door

Keep Alice at $X=5/4$. Put Dido at $Y$ anywhere in $(\sqrt2,5\sqrt2/4)$, so all three sides of the log triangle are shorter than half its perimeter. Exclude a meeting at a door. The old staff work from launch. Both retire at an unknown positive reunion. The successors get the incoming order and each sees their own next visitor. The job is to reproduce the orders forever with the same equality comparator.

**Exactly one address permits retirement without a message.** At $Y=5/3$, one meeting step takes Dido’s door to Alice’s. The visitor at Dido on any trip is thus the visitor at Alice on the following trip. On the first trip Eve reaches Alice. The old pennies start equal. While Alice goes first, she always posts the opposite of Dido’s saved face, since her sequence of flips leads Dido’s by one and begins with a flip. Alice keeps the first turn forever. The successors can always post opposite constants.

A single bit works everywhere. Have the owners leave whether their pennies differ. Start Alice with that bit, Dido with zero, and follow the old rules. The pair is either correct or complemented throughout. Every comparison survives.

## Why every other address costs the bit

Measure in turns from Alice. Write

$$
r=\log_2(3/2),\qquad s=1-r,\qquad w=\log_2(Y/X).
$$

The departure coordinate $h$ advances by $r$, equivalently by $-s$ modulo one. Eve covers $r$. Write $a,d$ for her visit indicators at Alice and Dido and $q=1$ for Dido first. At departure the two pennies differ exactly when $0<h<w$. Full laps of Eve flip both. The remaining arc can flip just Alice. Call the difference $p$. The next order is

$$
q'=1\oplus p\oplus\begin{cases}a & q=0,\\ d & q=1.\end{cases}
$$

Eve misses Alice on $(0,s)$ and misses Dido on $(w,w+s)$. This gives the complete table.

| Departure | Eve at Alice, Dido | New order |
|---|---|---|
| $I=(w+s,1)$ | 11 | Alice |
| $J=(s,w)$ if $w>s$ | 11 | Dido |
| $K=(w,s)$ if $w<s$ | 00 | Dido |
| Elsewhere | 01 or 10 | Keep the order |

All nonempty intervals recur with their length as limiting frequency. Indeed $r$ is irrational by prime factorization. For every nonzero integer $k$, the sum of the first $N$ values of $e^{2\pi i k h}$ is a geometric sum bounded independently of $N$. Divide by $N$ and approximate interval indicators above and below by continuous functions and those uniformly by trigonometric polynomials.

**Below $5/3$.** From $K$ one step takes the departure to $(w+r,1)$ inside $I$. Thus Dido goes first for just one trip each time. With Alice first, all four visitor pairs occur. In particular the unused part $(w+s,w+r)$ of $I$ supplies 11. Only 00 must make the messages match. If both clerks start blank, the four match indicators are $1\oplus f(a)\oplus g(d)$ for two local functions. Their XOR is zero. The four required answers have XOR one.

At $Y=8/5$ retire after 1, 2, 3 or 8 trips. The fresh pairs are respectively 01, 11, 10 and 00, all under Alice. **Pooling both observations would solve this case.** A comparator that receives the two visitor bits and names Dido only on 00 works on this whole side of the boundary.

**Above $5/3$.** Keep only visits to $I,J$. Some $I$ is followed by $J$ in this list, since both recur. Some $I$ is followed by $I$, since $|I|-|J|=1-2w>0$. At the second visit of either pair the incoming order is Alice and both visitors are Eve. The two required answers disagree. Even pooling fails here. At $Y=7/4$ retire after 3 or 38 trips.

## Give the stranger the announcements

Every visit to $K$ issues a solitary Dido. Above the boundary each visit to $J$ starts or extends a run. Put $t=w-s$ and $c=5s-2$. Here $0<t<1/2-s$, and $s$ is between .4150 and .4151 by raising $4/3$ to the ten-thousandth power and comparing with powers of two.

Start at $h=s+x$ in $J$, with $0<x<t$. The next five departures modulo one are

$$
x,\quad 1-s+x,\quad 1-2s+x,\quad 2-3s+x,\quad 2-4s+x.
$$

The first four miss both $I$ and $J$. In particular $2-3s+x<2s+t$, the lower edge of $I$. The fifth is $s+x-c$. If $x<c$ it falls below $s$ and the sixth is $1+x-c$ in $I$. If $x>c$ the fifth itself lies in $J$. Repeat with $x-c<c$, since $t<2c$. Equality would send the next meeting to Alice.

Thus the lengths of complete Dido runs are **1, 6 or 11**. Six marks one visit to $J$ at the first position. Eleven marks two, at positions one and six. The first possible eleven requires $w>s+c$, equivalently $Y>1280/729$.

## A finite receipt for the address

Give the stranger any consecutive clip. Trim Dido runs at its two edges. A clip entirely of Dido gives only a trivial bound in our instrument. In what remains mark the exceptional departures by the rule above. Their interval is $K$ or $J$, of length $|w-s|$. A complete run tells us which side.

Lay out successive powers of $3/2$ from 1, halving into $[1,2)$, one point per retained announcement. The missing start rotates the whole set. In cyclic order the marked points lie together. Their first-to-last span bounds the interval below. The span between the unmarked neighbours just outside bounds it above. With no marks the largest gap bounds either possible interval. All these spans are logs of rational ratios. Since $Y=(5/3)2^{w-s}$, [the reader](../../swirl/dido.py) can report rational endpoints with no logarithms. The maximum gap tends to zero by density. Hence an undated stream determines the door to arbitrary precision.

Here is a replay. Throw away the first 97 orders issued after launch and listen to the next 4,096. The reader receives just those bits. Bounds rounded outwards.

| Actual door | Complete runs | Lower | Upper |
|---|---|---:|---:|
| 1.600 | 242 singles | 1.598844 | 1.600201 |
| $5/3$ | none | 1.665254 | 1.668080 |
| 1.750 | 287 sixes | 1.748741 | 1.750301 |
| 1.751 | 293 sixes | 1.750606 | 1.752091 |
| 1.760 | 291 sixes, 16 elevens | 1.759730 | 1.761300 |

Run `python3 reports/retirement-01/bench.py` at the Swirl root. The experiment also tries the 256 pairs of local tables on the first 4,096 possible retirement times at each of nine doors.

## How long can the two doors agree?

Promise the stranger one of the [two doors in the player](../../growth/RETURNS.md), $1.750$ or $1.751$. Count orders issued by the comparator. The first announcement names the keeper who goes first on trip 2.

| How we take the two clips | Skip at 1.750 | Skip at 1.751 | Longest identical prefix |
|---|---:|---:|---:|
| From launch | 0 | 0 | 598 |
| Begin anywhere, at the same reunion | 54,057 | 54,057 | 8,280 |
| Begin anywhere, independently | 1,269 | 54,057 | 11,357 |

The last row prices the missing date. **11,358 consecutive announcements always identify the door.** A clip of 11,357 can still be ambiguous. The skips in the table give witnesses on the actual post. Here is the finite check that rules out any longer agreement, however late the two listeners board.

Both doors give runs of exactly six. A run starts on a departure with label in $(5/3,Y)$. One such departure colours its own announcement and the next five. In any clip of $n\ge7$ announcements there is an Alice. We can therefore recover every mark on $n+5$ departures including the five just before the clip. If the clip starts with two Didos and then an Alice the mark was four places before the start. If it ends inside a run we saw that run begin. This also works at launch. Stepping backwards five times from 1 gives

$$
4/3,\quad 16/9,\quad 32/27,\quad 128/81,\quad 256/243,
$$

all outside both marking intervals.

Lay out those $n+5$ points in cyclic order as above. All lengths in the next two tests are in turns. Let $u<v$ be the two marking lengths $\log_2(Y/(5/3))$.

* **Same date.** The intervals start at the same place. Agreement requires a gap wide enough to hide the difference $v-u$. For $n=8{,}281$ every gap is too small.
* **Independent dates.** Each interval may slide separately. The marked points must form the same consecutive block on the circle. An empty block needs a gap wider than $v$. Otherwise its first-to-last span must be less than $u$, and the span between its two outside neighbours must exceed $v$. For each possible first point take the longest block fitting the short interval. Shortening that block can only bring the outside neighbours closer. For $n=11{,}358$ no block works.

[The scan](bench.py) uses integer comparisons. A span is less than $u$ exactly when the ratio of its end labels, doubling the second across the seam, is less than $21/20$. For $v$ the ratio is $5253/5000$. We check 8,286 gaps in the first test and 11,363 possible first points in the second. In [the reader](../../swirl/dido.py), `door_bounds(orders, only_sixes=True)` uses the promise to recover the extra five departures. Both addresses lie strictly inside the bounds for the long common clip. The next announcement excludes one of them.

## The invoice

One reviewer asked how long to wait for the original faces at $5/3$. Give both successors all visitor identities at both doors. No finite wait suffices, even one chosen during play.

Fix any retirement and any finite stretch after it. The visitor comparisons are strict, so nearby starting positions give the same stretch. Lift Eve’s position to a circle of **two** turns. Successive meetings are still dense there, by irrationality of $r/2$. Choose another retirement near the other lift of the same point. Eve has made one more lap modulo two. Both old faces reverse. Every visitor in the clip agrees, and the order is always Alice. Apply this to the stretch on which a proposed reader signs the invoice.

Allow a fixed-width message from the owner and let the replacements pool observations. Before any visit, all four old pairs are possible under Alice first. Retirements 1, 2, 3 and 6 give HT, HH, TT and TH. The invoice costs two bits. At the first visit to Alice, her visitor determines the old disagreement, so one bit naming Alice’s old face suffices. The two-turn argument shows that the price never falls below one. Continuing the orders costs zero throughout.
