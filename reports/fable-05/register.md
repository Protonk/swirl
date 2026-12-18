# How to assemble the four appearances

[The visit](README.md) concerns two preparations of the [seven houses](../../growth/TURN.md#deal). In one the marks return after four periods on one village. In the other they return after one period on four villages. A period is the first return of the switches and occupied places with the seals covered.

## When four will do

Name the places at a fixed phase of the mail. Include the stop and the letter separately wherever a letter is waiting. Trace each bit through one period. Its place has a successor, a sign for transport and a signed count of crossings of the last road. The [circuit table](../../growth/INVITATIONS.md#can-we-get-everything-back-at-once) results from following successors until we meet the starting place.

On $n$ villages, ask for a return after $k$ periods. Each troublesome circuit takes ten periods, moves two villages one way or the other and complements the bit. To get back to the starting place at a multiple of $k$ periods, we must complete the least positive number $r$ of trips satisfying

$$
k\mid 10r,\qquad n\mid 2r.
$$

The other three circuits preserve the bit on every complete trip. A choice of signs exists just when $r$ is even. Indeed every cycle of the $k$-period permutation must have positive sign, and then its first sign is free. Here $r$ is the least common multiple of $k/\gcd(k,10)$ and $n/\gcd(n,2)$. So **four must divide $k$ or $n$**. Two of each will not do.

Taking the fourth power on one village splits each ten-cycle in two. Passing to four villages for one period does the same, since its winding is two in absolute value. The three other circuits stay whole in either calculation. Each preparation therefore has seven free signs and 128 openings.

## Where to put Tuesday

Write $f_j(q)$ for what the solitary village shows at place $q$ on appearance $j$, reading the four appearances cyclically. After ten periods the sign at any place on a ten-cycle has reversed. Hence $f_{j+2}(q)=-f_j(q)$ there. The places on the odd-length circuits are constant across appearances. They repeat after both four periods and an odd number of periods.

Suppose a hop of one period goes from $q$ to $q'$ with sign $s$ and shift of $m$ villages. Then $f_{j+1}(q')=s f_j(q)$. Put the following entry in village $v$ at $q$.

$$
f_{a(q)+v}(q).
$$

Starting anywhere on each ten-cycle with setting zero, prescribe

$$
a(q')=a(q)+1-m\pmod 4.
$$

The settings close because $10-2$ and $10+2$ are both divisible by four. At the destination the assigned date is $a(q')+v+m$, exactly one later. The sign that arrives is the one prescribed there. One can also reverse the numbering of the villages throughout. This is Fable’s construction. It suffices to transport the dates. Several dates can show the same sign.

Read down the four villages at each place and undo its offset. We have the original film. Thus the construction is injective and the equal counts make it onto. The [replay](wave.py) checks equality of the two sets of 128 openings in both directions and both launches.

Whole appearances fail already at this cut. Moving ahead one period in the solitary film changes exactly ten signs. Each place on a ten-cycle changes on exactly one of two successive hops, and the period map preserves the number of differences. Moving two periods changes twenty. Moving to the next village on the ring changes 7, 9, 11 or 13 signs, by enumeration. No two frames of any one film can supply adjacent villages.

## Can a single village be an appearance in some other film?

At each mail phase compare a run of consecutive roads, beginning with the corresponding road in both preparations. At each stop on a road require identical marks, and identical carried bits wherever a letter is present. For each preparation label the seven independent signs. Every required agreement identifies two of the labels up to sign. Stop at the first contradiction. Thus each trial allows the two openings to vary independently.

| Most consecutive whole roads that can agree | Phase and first-road choices per launch |
|---:|---:|
| 0 | 488 |
| 1 | 1,095 |
| 2 | 715 |
| 3 | 54 |
| 4 or more | 0 |

The [check](wave.py) covers $336$ phases times seven starting roads in each launch, with the same table for both. Translating the ring by one village merely permutes its allowed openings. If we use just the ends of each road and the letters there, 295 choices per launch permit agreement on all seven roads.

## How far five agreements reach

Index successive occurrences of the thirteen-visit signal at one fixed house by $j$. In village $v$ let $b_j(v)$ denote the mark at that door and $a_j(v)$ the incoming bit. Use signs. The verdict $x_j(v)=a_j(v)b_j(v)$ is positive for agreement. The [two journeys](five.py) give

$$
b_{j+2}(v)=a_j(v),\qquad b_{j+10}(v+w)=-b_j(v).
$$

The first path makes 13 and 11 turns of its sign in successive periods and has total winding zero. The second follows ten distinct places, turns its sign 133 times and has $w=-2$ on the back launch or $w=2$ on the through launch. The original mail repeats, so the same two paths apply at every signal for arbitrary marks. Consequently

$$
\prod_{i=0}^4 x_{j+2i}(v)=b_j(v)b_{j+10}(v)=-b_j(v)b_j(v-w).
$$

**Five local comparisons tell us whether two doors, two villages apart, held different marks at the same signal.** The house compares only what arrives with what is already there. Indexing the villages is our way of explaining its answer. It never has to lay them over one another.

Indeed $a_{j+8}(v)=-b_j(v-w)$. In four villages the opposite mark arrives at the house 40 knocks before that signal, then 20 knocks before, then at the signal itself. The [direct replay](five.py) tracks the actual mail on both launches independently of the period map. Two corresponding marks stay opposite because translating the mail and wiring by two villages preserves every dispatch and exchange, irrespective of the bits.

With $h=n/\gcd(n,2)$ the path returns to its village after $h$ trips. Thus

$$
\prod_{i=0}^{5h-1} x_{j+2i}(v)=(-1)^h.
$$

This also gives the exact first constraint on a run of alternate verdicts. The door lies on a cycle of length $10h$ in the one-period permutation. Read every other place backward to find the sources of the marks at alternate signals. The first $5h$ sources are distinct. Assign their signs to make those door readings identical. This gives $5h-1$ agreements. When $h$ is odd the next verdict must be disagreement. The other subsequence uses the other half of the same cycle and may be set independently. In particular an arbitrarily large odd ring can supply as many consecutive agreements as we specify in advance.

For $n=1$ or $2$, $h=1$. The first eight verdicts are free. The ninth closes the first chain of five comparisons and the tenth closes the second. The [replay](five.py) enumerates the ten input signs in both cases, and checks the remote comparison, distinct sources and final sign on rings of one through twelve villages in both launches. The argument for general $n$ uses only the cycle and its winding.

An indefinite run of agreements is possible precisely when four divides $n$. Even on four villages, such a run at this house does not certify a full return. Start with a returning assignment and spoil one sign on a three-place circuit of the original village, at one location on the ring. It moves to another location in a period. Neither of the marks in this comparison ever comes from that circuit.
