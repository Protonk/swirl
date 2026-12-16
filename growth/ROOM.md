# Too much room

Take the 384 letters of the side-four post. Give them infinitely many copies of their town in all three directions. There is only one copy of the mail.

[Open the local player](room.html) or run `open growth/room.html` on a Mac. In [the mail](room.html#warm=80&t=2048), try **Fold by address** without advancing the clock. In [the lamps](room.html#lamps), select the outer ring and switch to **Mail now**.

**Which happens first, the first arrival at a new address or the invention of a route to it?**

## When to open

Play the [ordinary mixed post](README.md) with seed 4, straight launch. On a chosen knock, copy the forwarding table everywhere and leave the letters in one town. Crossing a face now takes the letter to the next town. Each copy keeps its own switches. Use the original rule, including the order in which letters leave and exits change. No further letters, routes, draws or forces enter. Call the opening knock $s$ and the number of knocks since opening $t$.

Open at launch and the experiment fails quickly. Each occupied square can cross a seam and come back. In five knocks all the slots that will ever be visited have been visited. All those empty copies offer very little room.

Now give the post time to prepare. Here are three consecutive openings. A slot is a particular entrance or a private wait in a particular copy. Many slots can share one cell.

| $s$ | Occupied circuits with winding on the release map | Distinct slots reached by $t=2048$ | Eventual reach |
|---:|---:|---:|---|
| 89 | 0 | 5,390 | 5,390 slots |
| 90 | 2 | 27,390 | Unbounded, eventually 12 new slots per knock |
| 91 | 0 | 4,870 | 4,870 slots |

On 90 one circuit takes 282 hops to wind $(0,1,1)$ and one takes 54 to wind $(0,-1,-1)$. The whole choice between confinement and unlimited travel fits inside a single knock. We found these openings by searching the small world.

## The first letter

Compare the local post with a second copy in which all exits are held fixed from opening onward.

**Every slot ever visited has exactly the same first visitor at exactly the same knock in both posts.**

Here is the proof. Mark each slot when first occupied. At the opening the marks agree, including the names. On its first departure an input still has its opening exit. Only an earlier departure through that input could have changed it. On every later departure the destination has already been marked. Each time two exits trade places, both have just been used, and both destinations will be marked by the time the new instructions can apply.

Consequently all new marks at the next knock come from the present first visitors using their opening exits. Cross out destinations already marked. The remaining addresses and names agree by induction. The opening table is a permutation, so no two inputs compete for a destination. The same argument works on the unopened post, starting at any chosen knock with a fresh set of marks.

This strengthens [the distinction between maps and journeys](LAP.md). The map can be perfectly right about **who first gets there** and wrong about who goes round.

### How much room?

Follow a frozen circuit of length $L$ and winding $w$. After $L$ hops it returns to the same slot number translated by $w$ towns. With zero winding its copies are finite cycles. Otherwise they are doubly infinite paths. The initially occupied copies of one circuit can include several different paths.

To count them, pick a reference slot on the circuit. Record the translation $u_i$ from there to slot $i$ along one lap. A letter starting in town zero at slot $i$ belongs to the path with reference town $-u_i$, taken modulo integer multiples of **the whole vector** $w$. Two such letters share a path precisely when the difference of their reference towns is an integer multiple of $w$. [The classifier](room.js) groups them that way.

Each occupied infinite path has a foremost letter. Its next slot is always new. By the first-visitor result it follows the opening map forever. Every finite gap behind it gets marked in finite time. Each occupied infinite path then contributes one new slot per knock. Every occupied finite cycle fills and stops contributing. This proves the eventual claims in the table.

### Opening a record

There is another experiment that sounds almost identical. Keep the old post running and record the unwrapped journeys of its letters. Two copies of the same junction now **share** a switch even when the letters are in different towns. Calling the visits local would silently give the players a long-distance connection.

Open at knock 64. Sharing first changes a first-arrival record at $t=6$. At $t=96$ it has produced 4,743 distinct slots against 2,710 locally. Local travel is bounded by 2,996 for all time in this opening. A counter on our side of the glass and an extra address on theirs have different consequences.

## How crowded is it?

Open at 80. In every occupied unit cell, ask for one report of the number $c$ of letters present. A wait counts in the half-open cell containing its midpoint. Pick a letter uniformly and count the other letters sharing its cell. [Dido's mean](../swirl/dido.py) from the reports is

$$
K=\frac{\sum c(c-1)}{\sum c}.
$$

A large value means company. The comparison requires a second permission. Let the counter add reports for the same address in different towns **before** computing $K$. This folds only the reading. The post keeps its local switches.

| Knocks since opening | Local $K$ | Held $K$ | Local, folded | Held, folded | Distinct slots reached in either |
|---:|---:|---:|---:|---:|---:|
| 0 | 6.078 | 6.078 | 6.078 | 6.078 | 384 |
| 64 | 2.391 | 3.969 | 6.375 | 6.010 | 2,955 |
| 256 | 1.115 | 3.839 | 7.250 | 5.875 | 3,826 |
| 2,048 | 0.458 | 4.016 | 13.693 | 6.229 | 10,994 |
| 65,536 | 0.542 | 3.943 | 15.724 | 5.839 | 264,946 |

At 2,048 the two posts reach the same outer radius, 317 cells. The central cube containing 90% of the mail needs radius 265 locally and only 3 with the exits held. The reach of the first arrivals tells us remarkably little about where the population has gone.

Shift the three cuts **before** release by all $4^3$ integer offsets. This changes which letters become neighbours across the opening. At 2,048 the local post is less crowded than the held one for all 64 placements. Fold the readings and the comparison reverses for all 64. From 15 to 149 letters remain in the opening town depending on the cut.

That reversal can fail. At the same side and time, the [earlier survey's twelve seeds](survey.py) give it 6 times at opening 0, 11 times at 80 and 12 times at 256. For all 36 pairs the local post is less crowded with copies distinguished. These are finite comparisons. Changing the cut of one world does not supply 64 independent worlds.

## What stays together?

Stop the local post at [4,096 knocks after opening at 80](room.html#warm=80&t=4096). The mail has separated into three groups. A [finite check](packets.py) settles their fate for all later knocks.

| Letters | What repeats |
|---:|---|
| 6 | Every 80 knocks the same letters move four cells left. |
| 317 | These stay forever within a fixed set of 1,942 slots. |
| 61 | Every 52 knocks the same occupied slots move eight cells right. |

Cover the seals on the right and the pattern repeats after 52 knocks. Uncover them and three pairs have traded places. They are 24 and 273, 87 and 347, 219 and 326. The named letters return to their relative places after 104 knocks.

**Why the check suffices.** Number the opening town zero on the $x$ axis. Take the towns at or below $-32$ for the left group and those at or above $128$ for the right. All remaining towns form the middle. These cuts pass through gaps. They impose no walls.

Start afresh with the actual wiring at 4,096. Follow the middle letters along these frozen exits until every destination is already in the set. This closes after 1,942 slots, with axial cell coordinates from $-43$ through $298$ measured from the middle of town zero. Any trade inside that set merely exchanges two exits into the set. The middle cannot send the first letter out.

On each side, check one block of the length in the table. All the letters stay on their side throughout. At the end translate the entire starting half-space outward by the indicated distance. Compare its occupancy and **every switch** with the starting state after undoing that translation. Only finitely many entries differ from the periodic opening table, so comparing the two lists of exceptions suffices. They agree. The switch rule ignores seals.

The next block therefore repeats on a smaller half-space farther out. At every intermediate knock the letters consult only switches inside that half-space. Neither the middle nor the other group can supply the first interference. This proves the separation and the translated returns by induction.

### Two clocks for expansion

The central motion is a permutation on a finite state space. To reverse a knock, read the occupied destinations through the current wiring. Both exchanged exits have occupied destinations, so this recovers the occupied inputs. Undo each exchange and bring the letters back. This works within the closed set. Its motion is periodic, though we have not computed the period.

Consequently the entire sequence of mean neighbour counts $K$ repeats from knock 4,096 onward. Translations by whole towns preserve each group's counts. The groups never again share a cell. Even the folded counts repeat, since whole-town translations disappear in that reading.

Meanwhile the radius enclosing 90% of the letters obeys

$$
R_{90}(t+52)=R_{90}(t)+8,\qquad t\ge 4096.
$$

To check the ordering, give a cell index $d$ if it first enters the centred cube at integer radius $d+1$. In its first block the left group has indices between 198 and 212 and the right between 549 and 638. Each successive block adds 4 on the left or 8 on the right. The right group stays outermost. We need 346 letters. The other two groups supply 323, so the radius follows the 23rd nearest letter on the right.

**A density reading can repeat forever while a radius grows without bound.**

## A star in the record

BIDDER's [corona](https://github.com/Protonk/BIDDER/blob/46c652004073b6d53fc74ad1e406bb68db220571/experiments/acm-champernowne/base2/art/rle/RLE.md#corona_attempt) gives the long, rare runs an enormous amount of paper. Its [drawing program](https://github.com/Protonk/BIDDER/blob/46c652004073b6d53fc74ad1e406bb68db220571/experiments/acm-champernowne/base2/art/rle/corona_attempt.py#L49-L107) uses angle for monoid, radius for run length and colour for frequency. Here we can put a price on the paper.

Give each slot a lamp that comes on at the first visit and stays on. Keep a second count of the mail actually present. At opening 80 there are four occupied infinite paths. Two run left along $x$, taking 80 hops to advance one town. Two run right, taking 26. Eventually exactly **four lamps light per knock**. The four leading letters are 190, 187, 110 and 285.

Place the origin at the middle of the opening town. Write $B_R=[-R,R)^3$ in cell coordinates. Compare $B_{2R}$ with $B_R$ removed to two narrower windows. In the slab hold $z$ inside $[-8,8)$. In the tube hold both $y$ and $z$ there. All three windows contain **the same lit slots** for the eight shells tested. Every mark lies inside this transverse strip.

By $t=65{,}536$ both fronts have passed those shells. Over each additional four axial cells the two left paths contribute 160 distinct slots and the two right paths 52. In these shells that makes exactly $53R$ marks, split $40R$ and $13R$. Count just one light per unit cell and the measured total is $53R/2$.

| Window | Available cells | Lit slots per available cell |
|---|---:|---:|
| Tube | $512R$ | $53/512$ |
| Slab | $192R^2$ | $53/(192R)$ |
| Box | $56R^3$ | $53/(56R^2)$ |

The same marks give a constant, an inverse law and an inverse-square law. In the last two shells, $R=512$ and $1024$, there are 27,136 and 54,272 lit slots. **There is no letter in either shell.**

The [three plates](room.html#lamps) assign each shell's mean to every angle. This puts light in directions the letters never took. One ring stands for a doubling of radius. The colour scale is logarithmic, black at or below $10^{-8}$ per cell and brightest at $10^{-1}$ or above. The two axial paths in each direction, the equal flow of new marks and the differing speeds were supplied by the post. The angular averaging, the space charged for a reading and the lifetime of a light were supplied by us. The inverse square here describes a density of records. No force has been inferred.

### The last letter

The two empty shells will **never receive another letter**. For each phase of a travelling group, let $d$ be its cell index, $P$ its period and $a$ its outward advance. After $k$ whole blocks its index is $d+ka$. In that phase the last block below the outer edge of a shell is $\lfloor(2R-1-d)/a\rfloor$. The [check](packets.py) takes the latest such visit over the phases and letters. The middle cannot reach either shell.

| Inner radius | Last knock with mail | Age of that visit at 65,536 |
|---:|---:|---:|
| 512 | 20,608 | 44,928 |
| 1,024 | 41,088 | 24,448 |

Give each lamp a clock. A visit resets its age to zero. Keep it lit through age $A$ inclusive. The [exposures](room-data/exposures.csv) come from recording the last visit to every slot in the long replay, independently of the return check.

At [32,768 knocks of memory](room.html#lamps&age=32768) the nearer shell goes dark and the farther shell still has **16,630 lit slots**. The gap is a property of the exposure. Set the memory to 24,447 and the outer ring goes dark too. Give it one more knock of memory and exactly one light returns.

## Checks

[Release data](room-data/releases.csv) · [Shell counts](room-data/shells.csv) · [Study](room-study.js) · [Independent integer referee](room.py)

The 241 runs include local and held controls, shared switches, the shifted cuts, the seed panel and larger sides 8 and 16. The [503 snapshots](room-data/releases.csv) include repeated measurements of the same runs. The opening digest covers the original post before re-cutting. The cut lists the three offsets. The columns from `open` through `finite_slots` classify the opening map with local addresses. The shared control can leave that set. `squares` and `fold_squares` are sums of squared counts, so divide by $6n^3$ and subtract one to recover $K$. Radii are the least integer half-widths enclosing the reported shares. `fresh` counts first arrivals on that knock.

Run from the repository root. The Python checks use the standard library. The long replay uses Node and the same integer engine as the browser.

~~~sh
python3 -m growth.room
python3 -m growth.packets
python3 -m unittest -v tests.test_room
node growth/room-study.js /tmp/swirl-room
cmp growth/room-data/releases.csv /tmp/swirl-room/releases.csv
cmp growth/room-data/shells.csv /tmp/swirl-room/shells.csv
cmp growth/room-data/exposures.csv /tmp/swirl-room/exposures.csv
cmp growth/room-data/lamps.js /tmp/swirl-room/lamps.js
~~~

The [tests](../tests/test_room.py) also recover the long exposure from the release table alone, advancing only first visitors. The address space in the argument is infinite. The player allocates visited addresses on demand. The motion view runs through 4,352 knocks. The lamp view reads the saved measurements at 65,536.
