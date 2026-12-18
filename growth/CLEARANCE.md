# Room for a witness

At every switch put a camera. Give it the switch and both its neighbours.
Let it write the three digits at the opening and whenever any of them
changes. Keep every entry of every camera, in order at each.

How much of the day was the lamp at the first switch lit?

[Try the two exposures](clearance.html). Give the post more room.

[Which vacancy came back?](#which-vacancy-came-back) Each time the switch works, a vacancy passes it going the other way.

## A letter between two clocks

Take the rings of [Eight ticks and no bell](../onboarding/one-bit/README.md).
Each piece is `101` or `010`. Join the pieces end to beginning. The
switches are numbered from zero in the direction of travel. Call the
place **following** a switch occupied when the two ends differ. This is
place 1 in [Four letters home](CALLERS.md) if the switch is 0.

With a letter coming in and a vacancy going out, a switch may copy its
predecessor. It changes its digit. The letter advances one place. Take
any permitted change and consult the neighbours afresh.

Begin with the place between two switches vacant. Count alterations at
the first less alterations at the second. The place itself holds the
answer. The same bit prevents either party getting two ahead.

Try setting integer clocks all round the ring with the sender one ahead
at every occupied place and level at every vacancy. On coming home we
have lost one unit for every letter. With $k>0$ letters a circular hand
of $m$ positions will serve precisely when $m$ divides $k$. Start
anywhere and carry the differences round. Advancing just the hand at
the switch which copies preserves the arrangement. The two-position
hands are already installed. The others require an installation.

Suppose every switch has the same deterministic program, private
memory initially alike and the three-digit view. On repeated pieces
`101`, let the last switches of all pieces copy, then all the middles,
then all the firsts. Repeat. Switches three apart have identical local
journals after every round. They would set the same hand. Going three
places along the row costs two letters, so identical readings can
serve only for a hand whose size divides two.

This counts the lead across a place. Underhand's [§14 clock][underhand]
advances on **every** alteration of the ring and requires a reading of
the row. Its size answers a different question.

## Who opened the shutter?

Join three copies of `101`. The lamp shows the letter **entering** zero.
Here are two orders of copying. Read one digit at a time.

~~~text
8 2 1   0   5 4 3       7 6
8 2 1       5 4 3   0   7 6
~~~

Every switch changes once. Both rows of switches finish at `010010010`.
Repeat the instructions. Every switch comes home. Repeat as often as
you please.

Zero reads `110 → 010 → 011 → 001` in either first round. Its own copy
has passed three others. No camera sees both sides of any of these
exchanges of order. **All nine journals agree between the runs**, even
if we collect them afterwards and keep the name of every writer.

The investigator takes one exposure unit immediately after each copy
anywhere. Eight lights the lamp and zero extinguishes it. In one order
the lamp has three units of light, in the other six. The letter spent
three or six units between its arrival and departure. Reckoning one
place of travel over that interval gives two different speeds. Each
switch nevertheless passes one letter per nine copies over a round.

Let zero expose once after each change it sees instead. It gets light
on two of its three occasions in **both** runs. Even this reading costs
a recorder for changes of the neighbours. The switch itself needs
only their present settings.

### As near to a whole day as we like

Take $n=3d$ switches with $d$ copies of `101`, $d\ge3$. Start with
$n-1,2,1$. Finish with $n-2,n-3$. Between these take the triples
$5,4,3$ then $8,7,6$ and so on up to $n-4,n-5,n-6$. Put zero just
before all the triples or just after them.

An occupied place needs a departure before an arrival. A vacant place
needs them in the opposite order. These requirements on each pair of
neighbours suffice for a round with each switch changing once. Within
each piece its last switch precedes its middle, which precedes its
first. At a join the last of the preceding piece goes before the first
of the next. Both orders comply, including the wrap.

Every change passed by zero is at least three places away in either
direction. The cameras agree as before. The two fractions of light are
$3/n$ and $1-3/n$. The difference persists through arbitrarily many
complete rounds.

**Largest difference at 0.** The cameras at $n-1$ and zero both see
the lamp. Between them they can charge the light correctly on copies at
$n-2,n-1,0,1$. In a round with one copy per switch at most $n-4$
contributions can differ. We can attain the bound. Call the distant
triples above followed by $n-3$ the block $F$. Try

~~~text
2  n−1  1  n−2  0  F
n−1  2  1  n−2  F  0
~~~

Only 2 and $n-1$ cross one another at the opening. Only zero and the
members of $F$ cross at the close. Again none of these crossings shows
in any journal. The lamp has three units of light against $n-1$.

### Give them the clock

Stamp every entry with the reading of the largest hand in Underhand
§14, one advance per copy, modulo $2n$. Give the cameras the same
opening reading. They may keep all the stamps. They do not record
intervening ticks.

Take 78 switches and copy 77. Work 156 changes in switches 0 through
35 and 156 in 39 through 74, always taking the first available in
the section. Exchange the order of the two sections. No camera
sees both. Every entry which changes date has moved one whole turn
of the hand. Both runs finish with the same switches. The lamp has
**3 or 159** units of light in 313. Any common continuation will do.

<details>
<summary>Enlarge every camera</summary>

Give the two sections $s$ and $t$ whole pieces, with buffers of
whole pieces at least twice the camera radius on either side. After
the opening copy at $n-1$ the places from the entrance through the
exit of each section read

~~~text
1(110)ˢ       0(110)ᵗ
~~~

Within a section changing `10` to `01` spends one inversion. As
long as any remain, some adjacent `10` is available. The two budgets
are $s(s+2)$ and $t(t+1)$. Spend one whole turn in the first section
and as many whole turns as possible in the second. The first begins
by copying 2, 1, 0. Only the opening copy can light the lamp and the
first copy at zero extinguishes it.

For example take $s=24$, $t=74$, buffers of three switches each.
In 6,001 copies the two exposures are 3 and 5,403. For a fixed
radius let $t$ grow, take $s$ to be the least integer at least
$3\sqrt{t}$ and keep the buffers fixed. Eventually the first budget
covers a turn and the turn is a vanishing fraction of the second
budget.

</details>

## The ninth tick

Return to three pieces. Did the three ends agree? Give zero one tick
for every copy anywhere. If the first **nine** ticks go by without a
copy at zero, yes. Eight will not do. The [old calculation](../onboarding/one-bit/README.md)
counts inversions in the places starting just after zero. A copy away
from zero removes one inversion. While one remains some such copy is
available. The maximum is twelve with agreement and eight without it.

Try the first line with agreeing ends, moving the vertical stroke
anywhere in the last four digits. Insert zero at the stroke.

~~~text
8 7 5 4 2 1 3 2 | 6 5 4 3
8 7 6 5 4 3 2 1 |          (pieces 101, 010, 101)
~~~

All five placements in the first line have identical journals at every
switch. The ninth quiet tick can be included or omitted without leaving
a trace in any of them. Zero also sees the same three changes through
its first copy in the second line.

Give zero its own journal for ever. With agreeing ends repeat
`852741630`. With the mixed pieces repeat `876543210`. Each complements
its own row. Both show zero the same three changes, then their
complements, indefinitely. This last comparison concerns zero alone.

Zero can sometimes do better. On the agreeing ring copy 2 and then
1. Zero sees `111`. The two vacancies this requires are impossible
with mixed ends. Can we arrange for such a report to arrive?

## Which vacancy came back?

Allow an ordinary ring with at least one letter and one vacancy. A copy at $i$ moves the vacancy from place $i$ to place $i-1$. Give it a bit and turn the bit over on the way. No switch has priority. No vacancy has a name.

When the two ends of a vacant place are both 0, the two ends of the place it moves into will both be 1, and conversely. **Whether the travelling bit agrees with its two ends travels with the vacancy.** It can keep this distinction without knowing where it is.

Vacancies cannot pass one another. At any one switch they present themselves in cyclic order, beginning with the nearest vacancy at or ahead of it. This order is independent of which other copies go first. Indeed, some copy is always possible at a boundary between a letter and a vacancy. The two ends of any link must take turns. In an infinite run some switch works infinitely often, hence so do both its neighbours, and so on round the ring.

At one's own successive copies one's own digit alternates. If the incoming mark ever **repeats**, two different vacancies have been here. A single remembered mark suffices to make [this comparison](../swirl/dido.py) once we have had a first visit.

Try the following two orders, repeating each row.

| Switches | Vacant places | Order of copies |
|---|---|---|
| `1101010` | 0 | `0654321` |
| `1100010` | 0, 2, 3 | `0623541` |

With a camera at zero the three digits agree even after **every** copy anywhere. Check two rows of instructions apiece. All the switches have come home. In the second ring the vacancies now at 0, 2, 3 were formerly at 3, 0, 2. Only after six rows have both switches and vacancies come home together.

Let every vacancy take its bit from its ends. Zero now sees `101010` on six occasions of its own in either ring. On the second ring there are 83,572,893,013,555 ways of ordering six copies at each switch. Every one gives zero that same word. A camera watching the neighbours between copies could see the order change.

Set all three bits to 0 instead. Zero reads `001110`. On its second copy it has evidence of another vacancy. In fact every switch will get such evidence by its third copy for six of the eight openings. In the other two the vacancies all agree with their ends or all disagree. A bit can keep the parity of its journey exactly and confirm us in a mistaken identity.

Run `python3 -m growth.vacancies`. The [enumerator](vacancies.py) adds the numbers of continuations from each permitted next copy, reusing identical subproblems. Six is the investigator’s stopping rule. [The checks](../tests/test_vacancies.py) also try a single contrary bit at each vacancy of every moving binary ring of three through seven switches.

## Ask for room

Let zero withhold its copy until switch 1 offers it room. Switch 1 may
make the offer when **both** its incident places are empty. It already
sees the three digits that settle this. We supply a return connection
and an initially empty latch at zero. Writing the offer and making
the copy are separate actions. The latch takes one offer and is
emptied by the copy. Fix all requests before the first action.

Can the offer go stale? The first vacancy can only be filled by zero.
Until then switch 1 cannot move, so the second vacancy cannot be filled
either. An offer can wait even for the arrival of the letter it will
serve. Other switches need no instruction to wait.

With agreement there are three vacancies at the joins. Without it
there is just one. The first offer certifies agreement. The copying
rule spends it without consulting a tally. In the mixed case the post
comes to rest. We gave zero no means of announcing that it will never
receive an offer.

Install more requests. A number names the switch which **waits** for
the next one to offer. Play until no action is possible, or go on for
ever. Count copies separately from offers.

| Waiting switches | Three copies of 101 | 101, 010, 101 |
| --- | ---: | ---: |
| 0 | for ever | 8 |
| 0, 3, 6 | 6 | 2 |
| 0, 2, 4 | 9 | 4 |
| 0, 1, 4 | for ever | 4 |
| 0, 1, 2, 3 | for ever | 5 |

In the second line with agreement all three witnesses wait in vain.
In the third, zero never copies, though the other switches have
supplied exactly the old nine ticks. Move the request at 2 one place
back. Now every switch must copy again and again.

**Withdraw the return connection.** Leave zero shut. Try this in the
player by requesting room at zero alone and playing only copies.
The line sorts all its vacancies to the front. With agreement, switch
1 must see three equal digits and will keep them. With mixed ends
it never can. The post has supplied a durable positive answer at 1
at the cost of coming to rest. Give 1 a wire which maintains the
answer at zero and the two vacancies themselves can do the holding.
The separate offer in the player lets us charge for sending it.

## How many witnesses will stop the post?

Take a ring with at least one letter and one vacancy. **Every order
stops if and only if we can choose as many pairwise non-neighbouring
waiting switches as there are vacancies.** Neighbours include the two
ends of the written row.

In a stopped post a run of two or more vacancies would let the letter
behind it proceed, with an offer first if necessary. Each vacancy must
therefore stand alone, immediately after a waiting switch. Conversely
any such placement is stopped. The number of letters is still even.
Setting the first digit either way and reversing it at every letter
closes the ring. It remains to show that the mere
availability of a stopped arrangement obliges us to stop.

### An area

Write $x_i$ for the initial occupancy following switch $i$ and $y_i$
for the occupancy there in **any** proposed stopped arrangement with
the same number of letters. Lay out two staircases of cumulative
occupations. Their difference comes home. Raise it until its lowest
point is zero. The heights $u_i$ satisfy

$$
u_{i+1}-u_i=x_i-y_i,\qquad \min_i u_i=0.
$$

No switch can be the first to exceed its height. Suppose $i$ has
spent $u_i$ copies and wants another. Let $v$ be the counts actually
spent. The place after $i$ holds $x_i+v_i-v_{i+1}\ge y_i$. It must be
empty for the copy, so $y_i=0$ and $v_{i+1}=u_{i+1}$. Consequently the
next place too holds at least its proposed occupancy, which is one.
But $i$ is a waiting switch. It cannot have an offer with a letter
there.

Thus the area $\sum_i u_i$ bounds all the copies. Each waiting switch
can receive at most one offer beyond those it has spent. This proves
termination even counting the work of the witnesses.

Take for $y$ the actual final arrangement. The actual counts solve
the same difference equation, so they equal the heights plus a
nonnegative constant. The bound forces that constant to vanish.
Every order therefore spends **exactly the same number at each
switch**, the least of the bounds there. In particular the smallest
area is the exact total. Each switch reverses once per copy, so
even the final digits are fixed. At rest there are no two consecutive
vacancies, so every latch is empty. Each waiting switch has received
exactly as many offers as it has made copies. At 0, 2, 4 with agreement
the nine copies cost two further actions. We can omit both staircases
from the post.

When no stopped arrangement exists, a continuing run must have
infinitely many copies. Counts at neighbours can differ by at most one
over any interval, by the accounting of the first paragraph. So every
switch participates indefinitely. We needed no promise of fair service.

<details>
<summary>How the referee finds the least area without playing</summary>

Cut at height zero just after a final letter. This is possible at the
end of a descent to zero, or after any letter if the heights vanish.
Read both rows from the cut. The $j$th final vacancy must occur no
later than the $j$th initial one, since the height counts the excess
of final vacancies over initial vacancies so far. Each place the
vacancy comes forward contributes one square.

Work from the last vacancy back to the first. Give each the latest
possible requested place, leaving the last place full and at least one
letter before the next vacancy. Each choice leaves at least as much
room for the earlier vacancies as any other choice would. Discard
failed cuts and take the smallest area. Two cursors travel once down
the line for each cut. The browser instead plays one order until it
stops or repeats.

</details>

## Two answers at the third switch

The third switch in [the old game](../onboarding/one-bit/README.md)
could never decide by the length of its opening silence. Allow it to
retain one digit. Give it no ticks. Take away the return connection.

At the join, **zero stays shut permanently if the place entering it
is vacant**. Otherwise it works as usual. This costs a local decision
at installation. Nobody tells switch 2 what zero decided.

At 2 remember the opening centre digit $s$. Read switches 1, 2, 3
at the opening and on each change of those digits.

* Three equal digits certify agreement.
* The centre showing $s$ between two copies of its opposite certifies
  mixed ends.

Here are the readings through the verdict in two runs, paired by
entry alone. In the first, `101, 101, 101`, copy `218754326543`.
In the second, `101, 101, 010`, copy `21087654321`.

~~~text
011   001   101   100   110   111
011   001   101   100   110   010
~~~

With agreement, zero stays shut. The three vacancies gather at the
front of the line. Switch 1 changes exactly once, from the opposite
of $s$ to $s$. Before that change, 3 cannot change until 2 has changed
and 2 cannot change back. Afterwards 1 rules out the negative verdict.
Once all three vacancies are in place, 1, 2, 3 agree.

With mixed ends there is only one vacancy. If the first two pieces
differ the opening gives the negative verdict. Otherwise zero works.
The vacancy following 2 drives `21087654321`, giving the negative
verdict at the second change of 1. Both answers are earned by a
present reading. Neither requires recognizing a last move.

Let zero work unconditionally and restore **every** tick. With pieces
`101, 101, 101` copy `218708543` once, then repeat `210678543`. With
`101, 101, 010` repeat `210876543`. Even the five digits 1 through 5
agree at every tick. Check through the first three rounds. Both rings
return to their own ninth rows and repeat from there.

Put the decision back at zero and try those very same instructions,
passing over any switch which cannot act. This gives the two accounts
above. The investigator can count twelve copies against eleven.
Switch 2 settles the matter without knowing either count.

### Who appointed the opening?

Try one more installation. At 0, 3, 6 wait for a fresh arrival before
copying. The preceding switch's first change clears the wait. There
are no return wires. With agreement all three places start vacant so
this instruction excludes no legal move. With mixed ends a switch
already has a letter. Its predecessor cannot deliver until it copies,
and it will not copy until delivery. The post stops.

Begin with agreement. Let 8 copy just once before installing the
waits. We have stopped the very motion which was to certify agreement.

## Replay

~~~sh
python3 -m growth.clearance
python3 -m unittest -v tests.test_clearance
~~~

[The post and the referee](clearance.py) use [the same copy](callers.py)
as the two roads. The [checks](../tests/test_clearance.py) compare
moving letters on all binary rings of sizes three through seven and
every installation, then follow the reachable graph with separate
offers from all eight three-piece starts and all 512 installations.
The exposure check tries three through twenty pieces. The third switch
is checked on every order up to a verdict, including 1,779 prefixes
for each agreeing start. [Dido](../swirl/dido.py) receives the opening
digit and her three present digits.

Can the joining of two pieces itself install the wait in time?

[underhand]: https://github.com/Protonk/underhand/blob/759f9e7249f5939256ad402184c5162cc69c0523/paper/one-bit-is-all-you-need-and-you-aint-got-it.md#14-the-dissenting-clerk
