# Do we see the same sky?

Open [index.html](index.html) in a browser. On a Mac, from the Swirl root, run `open figures/starry-night/index.html`. To take the sky with you, download [the single HTML file](offline/do-we-see-the-same-sky.html). Both work offline.

The opening picture holds all 256 readings. Press **Play**. The telescope keeps its aim on the hidden star while the trails pass. After ten seconds [three circuits](#what-happens-after-ten-seconds) take up the last change in the shear. **Pause** holds the current picture. **Reset generation** makes the long exposure again.

We supplied the [horizon](night.css). It covers the lower edge of the developed picture. A path can pass all three bends and disappear behind it.

### When we come back

Watch the broad bands and the little spools together. Can you tell when the first ten seconds are up without counting? In an earlier trial we held every bearing fixed and let the mail decide when a point could shine. The spools lit up, but we missed the sweep of the sky. Here the bearings themselves keep changing. Give it a few minutes on the Mac before judging the motion.

Work from [index.html](index.html) and the files it loads. [night.js](night.js) sets the pace, [ink.js](ink.js) operates the shutter and [circuits.js](circuits.js) carries the motion beyond the record. Run `python3 figures/starry-night/pack.py` from the Swirl root to refresh the offline copy.

### What moves?

The eye and the hidden star ride the same layer of the shear. Their separation vector stays fixed. A relay on another layer can change its bearing even if the same path stays open throughout.

Watch the little spool just left of centre. Stop the film. How much of a turn can we see if we open the shutter for **one reading**?

At reading 192 we hear from 422 different marks on the negative arm of strand 2259. Put them in order along the strand. Their bearings wind just over three times around the original direction of that arm. The two waves of the shear vary with height, so we can see a curl before we have waited for anything to move.

Here is a way to count. Write $(s_x,s_y,p)$ for the original direction of increasing height and $(x,y,z)$ for each last bearing from the eye towards a relay. Follow $(px-s_xz,py-s_yz)$ from mark −1777 to −194, using only the marks heard from. Add the signed shorter angles between successive pairs. The largest step is under half a radian. The sum is about −3.078 turns. [The check](check.cjs) does this before projection and checks that all 422 marks reach the plate. Ordering the marks is our operation. The telescope receives no connecting lines.

### Two exposures

The [shutter](ink.js) takes 49 consecutive readings of the ordinary paths. To soften the ends of the trails we average eight such exposures, each starting one reading later. The first frame uses readings 0 through 55. The last frame made entirely from the record uses 200 through 255.

Give the [winding paths](#roads-that-go-round) just the central four readings. With the shutter open for all 56 the turns tend to fill in. In the first frame we use 26 through 29. We count each sixteen times against the 392 ordinary readings with repetitions. In the opening print we give them 126 through 129, ten times each against the full 256. We chose the proportions and the angle of the frame about the star to show the curls above the horizon.

Advancing by one takes back the ink of the departing reading in each exposure and adds the one entering it. The [check](check.cjs) compares that running sum with fresh exposures at five stops.

The shutter advances twenty readings a second. Between two whole frames we give the entering and departing readings their fractions of a reading, to the nearest $1/256$ below, before developing the picture. No new direction is drawn between two received directions. The viewer keeps 57 ordinary readings and five winding readings at most. The full print uses up to 4.2 million pixels and playback up to 2.25 million.

### What happens after ten seconds?

The unforced shear has only a finite displacement left to give us. Even if we take infinitely many more readings, eventually both coefficients stop changing in the store. If we want to keep watching the spools unwind, we owe the reader another rule.

Take the difference between the last two readings of the recovered coefficients.

~~~text
254     22,472,294     7,549,747
255     22,560,768     7,549,747
change      88,474             0
~~~

Keep the second wave where it is. Divide the 88,474 units of change among [three circuits](circuits.js) through the hidden star. We chose the circuits and the division. Each has one outgoing relay, a stretch of consecutive marks and one returning relay. The numbers in the last column count legs, including both legs at either relay.

| Strand | First mark | Last mark | Share | Legs |
| --- | ---: | ---: | ---: | ---: |
| 46 | 1,186 | 1,956 | 55,296 | 774 |
| 1171 | −1,200 | −186 | 22,119 | 1,018 |
| 3347 | 610 | 1,070 | 11,059 | 464 |

Let a letter advance one leg on each circuit per reading. Each share turns once per lap. At place $j$ of $L$, the angle is $2\pi j/L$, read on the 65,536-place dial. Add the share times the cosine to $a$ and subtract the share times the sine from $c$, rounding the two increments separately. Start at reading 255 with $c=0$. In the units of the stored coefficients the displacement is now

$$
2^{-24} \big[a\,e(z) + c\,e(z+\pi/2) + b\,e(2z)\big],
\qquad e(z)=(\sin z,\cos z).
$$

All three letters start at the star. The first step repeats the last change exactly. Already on the next step the letters disagree about the direction in which to spend their shares. This is an added arithmetic rule for motion after the record. The Toromi calculation covers the original passage.

Opposite places on each circuit cancel exactly. We can store the partial sums for a lap apiece and read off the displacement at any date. The three letters first get back together after 91,400,112 readings, about 53 days at the chosen pace. This says when the letters return. A camera might give us the same picture sooner.

The [check](check-circuits.cjs) visits every step of that joint period. The change in $(a,c)$ never vanishes and always turns the same way after the handoff. It also checks that all three circuits remain open. Enclose the partial sums on each circuit in a disk and add the disks. On a leg the variable part of the displacement difference is a scaled rotation or reflection of this disk. Allow for both position stores, then bound the dot product of successive legs. For nearby marks on the same strand it helps to compare the lengths of the sum and difference of the legs.

## The hidden star

Two seats ride abreast at mark 288 on threads 319 and 198. Neither can send the other a report by relay. The rule below refuses every pair at the same height. Can we aim from one seat towards the other anyway?

Give the telescope two pairs to recognise. On each thread take the senders at 998 and 2046. Their relays stand at 643 and 1167 respectively. The eye on thread 319 receives all four reports on every reading. Join the two bearings on one layer and extend the line. Do the same on the other layer.

On each layer the shear gives both marks the same displacement. The line joining them stays parallel to the line joining the seats. For example, the separations at 288, 800 and 1312 are 9, 25 and 41 times the same vector, $2^{11}(-2603,486,0)$ in the integer units below, going from thread 319 to 198.

Each pair of bearings determines a plane through the eye. Both planes contain that common direction. [The telescope](star.js) crosses their normals on reading 96, takes the end towards the first sight and holds that aim. Choosing the pairs and which end to face was our doing. The wide lens is stereographic, so a plane through the eye containing the aim gives a straight line on the plate.

At reading zero the planes coincide. On each of the other 255 readings their intersection recovers the same bearing. The crossing gives us no distance. The other seat happens to lie on that bearing. We draw neither a guide nor a light at the crossing.

## One star

Every path starts at mark 288 on thread 198 and ends at mark 288 on thread 319. The eye is a mark in the shear. It moves with the other marks, including the one we have just aimed at.

The seats cannot reach one another by the ordinary relay rule. Let each try to reach a third mark. Where both roads exist, join them there. Insist on the same test at the join as at the other two bends. The incoming and outgoing displacements must have a positive dot product. On an ordinary path both relays have the same height. The vertical displacement therefore changes sign at the join. Forget that sign and even a path that doubles straight back can get through.

We started with 512 strands. On reading 51 both roads to mark 1790 on thread 10 are open. The join refuses the turn. On reading 52 all three bends pass. It is one of 3,370 paths on that reading before the camera crops the field. Each contributes once along its last bearing. Of the original paths, 919 stay open throughout. [The count](check.cjs) includes both directions as a check. Reversing all four legs preserves every decision and can change every bearing on the photograph.

The picture now uses 4,096 strands. The [full enumeration](index-joints.cjs) tries all 16,777,216 marked addresses as joins on ordinary paths. Of these, 30,684 pass at least once and 6,557 pass on every reading. Together they deliver 4,444,183 reports. The [index](joints.js) keeps those addresses and enough others for the continuation, 58,642 in all. For the continuation we discard a join only when the [disk bound](envelope.cjs) keeps it outside the ball with the two relays as diameter. The browser repeats both relay choices over the entire fan for each such address. It tests the three bends afresh on every reading.

A dozen reports can arrive along one last leg. The [receiver](field.js) saves the three integer components and how many came that way. This leaves 1,185,360 entries over the run. At 1280 × 696 the opening view admits 3,579,962 ordinary reports. [The check](check.cjs) splits them apart and prints them in reverse reading order. All the deposits and developed pixels agree.

### Roads that go round

Across all 256 readings the last relay on every ordinary path is within 0.154 of a vertical period of the eye. How do we see a strand turn several times?

Unfold the box. Keep the eye at height $a$. Take the copy of the same star eight periods above or below it. Put the join at a marked height $h$ at least one period from the eye and strictly between the two ends. Let $K$ be the signed eight periods in height units. Seen from the eye the join is at $h$. Seen from the star in its original box the same join is at $h-K$. Its horizontal coordinates stay exactly the same.

The [two appointments](roads.js) are now at $m=(a+h)/2$ and $w=m-K/2$ in the respective boxes. Restore the lift before testing the bends. In order from eye to star the heights are $a,m,h,w+K,a+K$. The two relays differ by four whole periods and receive identical shear displacements. This time the path can continue in the same vertical direction through the join.

We chose eight periods and kept paths whose last relay has a spacing of 64 or 128 layers. Those strands sample a full turn in 1,024 or 512 marks respectively. Every strand competes for the appointment before we make that selection. This leaves 73,370 candidates for the three bend tests. On reading 192 the check reconstructs each open path from its marks, tests all three bends with integer products and receives it in reverse as well.

### Can one of those paths give us the motion too?

The original path was

~~~
(198,288) → (402,799) → (70,572) → (166,799) → (319,288).
~~~

Suppose we keep every one of these marks and add more strands. A newcomer can win the appointment halfway along a road. The path through (70,572) passes on 256, 53, 0 and 0 readings respectively with 512, 1,024, 2,048 and 4,096 strands. At 2,048 the same mark wins both appointments. The middle bend would have to turn all the way back.

In the denser sky [this path](fine-passage.js) passes on all 256 readings.

~~~
(198,288) → (1411,397) → (2088,1174) → (1345,397) → (319,288)
~~~

At each end look towards the adjacent relay. The two sights differ. Subtract each sight at preparation from its later value. **The changes agree.** Both seats receive one displacement, both relays another. We give the instrument the initial sight, the identity of its neighbour, the signed height difference and the two slopes before they reach a pixel. Multiplying the change in each slope by the signed height difference gives the two entries of one row of the record.

The [preparation](certificate.py) uses the shear below to make the record. The [reader](flow.js) knows the two waves and their phases. It can recover the two integer coefficients from an individual row without its date. The ordering of the rows is supplied separately.

Write $M$ for the two columns of differences of the stored wave vectors between the relay and the seat. For a recorded change $v$ and coefficient pair $w$, each component of $v-Mw/2^{24}$ has magnitude less than one. This follows by subtracting two separately rounded positions. The largest absolute row sum of $2^{24}M^{-1}$ is less than 0.876 for the new path and less than 0.813 for the original. Thus each coefficient is within one of its estimate. Try the neighbouring integers and repeat both position stores before subtracting. Exactly one pair survives on every reading. Rounding the estimates outright misses ten readings here and eight in the [original record](passage.js). [Independent calculation](../../tests/test_night.py)

One local record therefore suffices to rebuild this particular two-wave shear, including the path used to make the record. The shear remains unforced. Either end can furnish the record. Nothing in that record tells us which end lit the picture.

## The earlier experiments

The original 512-strand fan is still available in [the checks](check.cjs). Its guide pairs at 1312 and −1550 reach both seats through relays at 800 and −631 on the same threads. The comparisons of two clocks, a direct sight and a relayed sight below use that preparation.

## A road

Here is the entire [rule for the relay](roads.js). The two ends are an eye and a mark. Use their heights in the unfolded box. Find the layer exactly halfway between them. Among the marks already there, take the one nearest their original midpoint, measuring ordinary squared distance. If the ends have equal height, the layer is empty or the nearest place is tied, there is no road. The unmarked crossing in the middle of the fan is a particularly large hole in this arrangement.

Keep that appointment. All three places move with the shear. On each reading the middle mark compares the two successive displacements along the road. It passes one report if their dot product is positive. A turn of a right angle or more stops it. Exchanging ends negates and exchanges the displacements, so an open road is open both ways.

The eye sees the bearing of the middle mark. A dozen reports through one mark pay a dozen times at that bearing. A sender outside the frame can pay. A sender in the frame can fail to pay. None of these decisions consults the picture, its resolution, or when the shutter will close.

The preparation supplies the halfway rule, the distance comparison and contact on each of the two legs. The decision at the bend uses the three current positions. This is one experiment with a road. No speed of transmission is assumed or measured. An investigator can name the contributors by replaying the preparation. The eye receives no such list.

## Where did the star come from?

Hold the frame, seat and readings fixed. Any pixel that receives ink by relay must receive ink in the direct view. The relay itself was a source there. Its own deposit reached the same pixels in the same proportions. The converse can fail.

At 1440 × 900 the [rear seat exposure on 174 through 228](check.cjs) takes 78,218,428 reports directly and 40,033,215 by relay. Before colour and spreading, 337,438 occupied pixels empty out. Another 251,846 get brighter, of which 157,255 receive at least twice as much ink. Where the direct view put nothing, the relay view still puts nothing. A threshold for seeing a star can make the difference between an empty place and a faint one matter.

## The appointment at 57

The two original hands on thread 198 have relays at 800 and −1248. Their two roads differ by one period in height. Corresponding marks therefore have identical displacements. Both roads stay open on all 256 readings.

To read the clock use the original frame below. Divide each transverse coordinate of the arriving bearing by its forward coordinate, multiply by −512 and round to the nearest integer. To look back, turn both the forward and right axes around. The dial uses this fixed calibration at every zoom.

| Direction read | 57 | 58 | Distinct pairs in 256 readings |
| --- | ---: | ---: | ---: |
| Direct to the hand | (93, −8) | (94, −8) | 256 |
| Through the relay | (27, −78) | (27, −78) | 255 |
| From the hand back through the same relay | (155, −59) | (158, −59) | 256 |

The horizontal coordinate alone gives 225 values through the relay. Reading both leaves exactly one pair of dates together. For these hands, the oddness of the return's horizontal coordinate settles that pair. The coincidence concerns the rounded dial. The exact bearings differ, and the rest of the sky is free to differ with them.

Who answered? There are **two** senders for the first seat and **four** for the rear whose individual contributions through the clock relay agree at every reading. To find them, double the relay height and subtract the eye height. This fixes the only possible layer. Check every thread there against the original appointment and every opening of the gate. From the first seat, thread 317, mark 256 supplies the same report as the chosen hand. Its return reads **181** and **183** horizontally. Both are odd.

There is also a road which opens between these readings. From thread 198, mark 288, look towards mark 395 on that same thread. The relay is thread 461, mark 1366. The turn fails the test at 57 and passes at 58. Other senders already use that relay. Opening one road need not light a new point.

## What was put there

Start with 512 straight threads through a common point. On each thread put 2,048 equally spaced marks on either side. Leave the common point unmarked. There are 2,097,152 addresses. A seat is one of them. Extend the same rule to 4,096 strands for the current exposure. The larger fan has 3,952 distinct slope pairs. Strands on a shared line have different spacing.

I chose the fan. The [initial slopes](flow.js) gather around 17 directions, with offsets from two short cycles cubed. I also varied the spacing from thread to thread. This gives some threads a much longer reach than others. Look at reading zero to see the work already done by the arrangement.

Use the [Toromi convention](https://github.com/Protonk/toromi/blob/d057c9b6ae80e2086d0f9bee5a69ebe109687915/spec/conventions.md) with viscosity one. Write $q=\exp(-t)$ and $e(z)=(\sin z,\cos z)$. The horizontal velocity in radians is

$$
\frac{27}{20}q\,e(z)+\frac95q^4\,e(2z).
$$

Vertical velocity is zero. Every wavevector is vertical and every velocity horizontal. All the ordered products in the advection vanish before pressure projection. The pressure can be constant. Each mode decays at the square of its frequency, so this solves the unforced equation at every time. The horizontal displacement from the preparation is

$$
D(z,q)=\frac{27}{20}(1-q)e(z)+\frac9{20}(1-q^4)e(2z).
$$

These are the two rates and amplitudes from [the chess picture](../in-plain-sight.md). Here both phases start at zero. The threads replace the chess tree. We retain the lift of every mark through the periodic box. Reducing a displacement to the nearest copy would change the direction of sight.

For the finite edition take $q=(256-n)/256$ with $0\le n\le255$. The person preparing the instrument chose this spacing and which exposures to make. Equal steps in $q$ take unequal intervals of Toromi time. The check visits these addresses in both orders.

## The mark behind you

![The first and rear seats looking directly in the same direction on readings 105 through 126.](plates/two-seats.jpg)

| Place on the initial thread | Thread | Mark |
| --- | ---: | ---: |
| Rear seat | 198 | −1760 |
| Its hand | 198 | −736 |
| First seat | 198 | 288 |
| Its hand | 198 | 1312 |
| Side seat | 239 | 1536 |

The first four marks are equally spaced on a straight line. Consecutive heights differ by half a turn. The side seat is at the height of the first seat. All three seats therefore receive the same horizontal displacement. Point away from the rear seat through the first. Use the side seat to say which way is right. This supplies a frame that any of the three can carry.

Let $B,E$ be the rear and first seats and $M,V$ their respective hands. Initially $M$ is the midpoint of $B,E$. It leaves the midpoint. The two seats receive the same displacement, and so do the two hands. Hence at every reading

$$
V-E=M-B.
$$

The two eyes can have the entire history of that bearing in common while attending to different marks. Elsewhere in the picture even a shared mark can be differently placed. In the original frame, moving back by a length $L$ multiplies both image coordinates of a mark at forward depth $d>0$ by $d/(d+L)$. Marks at different depths move by different amounts. More marks enter the frame.

![The same exposures again. Each eye follows its own mark, keeping it at the centre.](plates/two-hands.jpg)

The second harmonic agrees across a half turn. The first reverses. Subtract the motion of the eye from that of its hand and the change in the sight vector is exactly $-2(27/20)(1-q)e(z_E)$ in the horizontal plane. Its vertical component stays at half a turn. Two such vectors with the same direction must be equal. Thus one bearing suffices to distinguish the readings, given this calibration.

There is a finite check using only the horizontal position on the original image plane. Divide the right component of the sight vector by its forward component, multiply by −512 and round to the nearest integer. The results increase strictly from 0 to 378. The [checker](certificate.py) tests the four corners of each position error rectangle. The forward component is positive throughout. Each rounding interval pulls back to two linear inequalities, so the corners suffice. The codes depend on a convention for the frame and a table of permitted readings. The record of a direction alone supplies neither the name of the seat nor the decision to read the table forward.

## Where the ink stops

[The arithmetic](flow.js) gives an integer address in units of $2^{-30}$ turns. For thread $i$ and signed mark $j$, put $h=j\,\mathrm{stride}_i$. The initial integer coordinates are

$$
(s_{xi} h,\ s_{yi} h,\ (10880+h)\,16384).
$$

The slopes and strides are integers chosen once by the rules in `threads`. Heights are exact. Only the phase used to look up a displacement wraps. The viewer encloses the sines by repeated half angles with integer square roots. Independently, the Python checker bounds twice pi by Machin's identity, encloses one small rotation by alternating series and repeats it with outward rounding. Both routes must settle every rounded entry.

The sine and cosine tables include the conversion from radians to turns. Write $S$ for the largest absolute integer table entry. In the original passage the two coefficients of the integrated motion are rounded in units of $2^{-24}$. Each horizontal coordinate, including the last rounding, has error in output units at most

$$
\tfrac12+\tfrac9{10}+S/2^{24}<13.
$$

The three payments are for the store, the two table entries weighted by the exact amplitudes, and the two amplitude errors applied to the stored entries. All integer products fit exactly in a JavaScript number. Each address is calculated directly. Reading another plate incurs no debt from the previous one.

[The paper](ink.js) takes differences from the moving eye. It uses floating point for aiming, projection and colour. The error bound above concerns the positions. A small change in bearing near the edge of a pixel can still change a deposit.

The halfway search and turn test use the stored integers. The browser takes close comparisons back to integer arithmetic before deciding. The [independent checker](certificate.py) also tests the error boxes at the clock. For other roads the gate is a decision about the finite edition.

For each opening of its shutter, each admitted report whose last leg projects into the frame supplies 65,536 shares split among four pixels. The shares sum to exactly that number. The paper adds integer deposits, spreads the ink over several widths and applies a single colour scale. We use one sixteenth the former sensitivity. Counting repetitions of both exposures gives a denominator of 296 in the finished print and 456 in each frame of the film. These are counts of paths with the shutter weights we chose. We have supplied no law for dividing a stock of energy among them.

## Replay

From the Swirl root, with [Toromi at d057c9b](https://github.com/Protonk/toromi/tree/d057c9b6ae80e2086d0f9bee5a69ebe109687915) next door and Node on the path, run

~~~sh
python3 figures/starry-night/certificate.py --toromi ../toromi --node node
node figures/starry-night/check.cjs
node figures/starry-night/check-circuits.cjs
~~~

Python checks the full Fourier right-hand side against the time derivative at all 256 readings and compares the browser's factors with the integer calculation. Node checks every displacement table, the bearings and deposits, and compares forward and reverse exposures with a fixed and a following sight. The ordinary offline suite includes [the two hands, the alternative senders and a gate that opens](../../tests/test_night.py).

To repeat the exhaustive search for the [index](joints.js), run `node figures/starry-night/index-joints.cjs`. This takes about a minute on the development machine. It compares the resulting addresses with the travelling index. To rebuild after changing the preparation, run the certificate with `--write-passage`, the indexer with `--write`, then `python3 figures/starry-night/pack.py`.

A saved record from the earlier telescope needs only Python.

~~~sh
python3 figures/starry-night/certificate.py --record ~/Downloads/sky-record.json
~~~

This checks each position, the relay choice and its decision on every listed reading, and the clock when selected. Older direct records are still accepted. The viewing angles and the choice of which mark to follow belong to the visitor.
