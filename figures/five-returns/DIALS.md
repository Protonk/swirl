# A fifth point · The dials

[Open the drawing](dials.html) · [The roads](README.md) · [Motion and observation](returns.js) · [Checks](check.cjs) · [The two roads in Swirl](../../notes/IN-PASSING.md)

From the Swirl root on a Mac, run

~~~sh
open figures/five-returns/dials.html
node figures/five-returns/check.cjs
~~~

Choose **Five**, then **Reset**. Press **0**, **Turn one place**, **2**. Look for the edge with two equal readings. Now try **Reset**, **0**, **2**. A single still photograph taken at zero would have given you no way to tell which edge was going to light up. Continuous watching through the turn is a different experiment.

## What we kept

The [three-point note](https://github.com/Protonk/widdershins/blob/82939e6ed4f86fb5c4df3985f94eec694b41100f/notes/three-point-construction.md#what-the-points-can-compare) asks what comes back with the traveller. [The joined strips](https://github.com/Protonk/widdershins/blob/82939e6ed4f86fb5c4df3985f94eec694b41100f/notes/closed-diagrams.md#one-inner-vertex-one-free-value) distinguish one history from the family of possible settings. Here we take the unmarked square with alternating readings from the four-clock experiment and add a corner. We use a regular pentagon to keep the early return of the outline. Five non-collinear points alone supply no such symmetry.

There is a useful control. Follow the [ordered segments](https://github.com/Protonk/widdershins/blob/82939e6ed4f86fb5c4df3985f94eec694b41100f/notes/three-point-construction.md#a-planar-similarity-control) of any closed polygon with nonzero sides. In complex coordinates put

$$
T_i(z)=P_{i+1}+\frac{P_{i+2}-P_{i+1}}{P_{i+1}-P_i}(z-P_i).
$$

After one lap both endpoints of the first segment are back. The composite is a direct similarity fixing two distinct points, hence the identity everywhere. This holds for four and five alike. The reversal in the square comes from the dial assignment and what the observer can recognize.

## Two questions for five dials

Our producer retains a circular setting $s$ modulo 12, a rigid figure and the assignment of signs to its dials. It can set $s$ and turn the figure continuously. The viewer sees the outline and all numerical readings in a fixed oriented room. Positions have no names. We compare two snapshots by equality of every reading in place. The observer gets a snapshot on request. The window at the top gives just one number on each whole step. A step is a counterclockwise turn of $1/n$ of a revolution. The animation speed and red highlights belong to the drawing.

1. **Require every neighbour to be the negative of the last.** After five handoffs $s=-s$ modulo 12. Only 0 and 6 work. Each gives a circle of poses. This is the entire answer under the strict rule.
2. **Write the five readings in order, then inspect the last edge.** The word is $(s,-s,s,-s,s)$. This permits at most one exception. For ordinary $s$, the sole equal pair reveals its own position and the value of $s$. Every placement with at most one exception arises this way. Start just after the exception and propagate the rule. The same argument works for any odd number of corners.

At setting 2 the clockwise lists from the top window run as follows.

| Steps | Square | Pentagon |
|---:|---|---|
| 0 | 2 10 2 10 | 2 10 2 10 2 |
| 1 | 10 2 10 2 | 10 2 10 2 2 |
| 2 | 2 10 2 10 | 2 10 2 2 10 |
| 3 | 10 2 10 2 | 10 2 2 10 2 |
| 4 | 2 10 2 10 | 2 2 10 2 10 |
| 5 | 10 2 10 2 | 2 10 2 10 2 |

The square at step one agrees with the initial square at 10. The pentagon at step one disagrees with the initial pentagon at 10 in exactly one place. At step two the window says 2 in both cases. Look at the entire rim.

## The configuration space

In the square every snapshot is covered by one strip with the join $(1,s)\sim(0,-s)$. This is a Klein bottle. See [Toledo, definition 4.5](https://www.math.utah.edu/~toledo/4510notes.pdf#page=46).

The [hexagon](dials.html#six) has the same join. Going one place now takes a sixth of a revolution. The row $(2,10,2,10,2,10)$ becomes $(10,2,10,2,10,2)$, and a second step restores it. At 0 and 6 a single step suffices. For any even number of corners, walking along all but one edge already forces the last edge to satisfy the rule. Every setting works. Compare the [fifteen roads on six stations](SIX.md), where the traveller chooses a new road at each arrival.

In the pentagon keep the second rule and measure $t$ in steps. The machine has the torus of settings $(t,s)$ modulo $(5,12)$. Away from 0 and 6 a snapshot recovers the setting, the equal edge and thus the physical angle. At either exceptional setting the outline alone survives. The **space of visible snapshots** is precisely

$$
X=\big((\mathbb R/5\mathbb Z)\times(\mathbb R/12\mathbb Z)\big)/
\big((t,c)\sim(t+1,c)\text{ for } c\in\{0,6\}\big).
$$

This lists all coincidences. The observation into unordered sets of positions with readings is continuous. Its domain is compact and the space of such sets is Hausdorff, so the quotient also gives the topology of the image.

Hold the outline fixed. There are five choices for the equal edge. For each choice follow $s$ from 0 to 6 in either direction. The resulting ten open arcs are disjoint. They all have the same two endpoints. Along a short interval of outline angles this picture is a product. At either end ten half-discs meet along a diameter. A small link has two vertices joined by ten arcs instead of a circle. The two exceptional circles are singular. Remembering the edge even when its readings disappear separates the sheets and restores the machine torus.

### A difference of order five

We can count directly with walks. Name the one-step loops of the outline at 0 and 6 by $A$ and $B$. Name the ten paths from 0 to 6 in the fixed outline $e_{j,\pm}$, where $j$ counts whole steps modulo five and the sign chooses the direction round the dial. Advancing the outline by one step takes each path to $e_{j+1,\pm}$. Sweep each path through that step. This accounts for the whole space, with two vertices, twelve edges and ten rectangles. Thus $\chi(X)=2-12+10=0$.

Add closed walks as signed edge counts. Cancel the boundaries of swept rectangles. Going around one gives

$$
A+e_{j+1,\pm}-B-e_{j,\pm}=0.
$$

Sum five such equations for one sign. Then $5(B-A)=0$. To see that no smaller positive count works, give $A$ weight 0, $B$ weight 1 and each $e_{j,\pm}$ weight $j$ modulo five. Every boundary has weight zero and $B-A$ has weight one.

This comparison is in first homology. It does not declare five actual trips equivalent to no trip. Taking one path from 0 to 6 as a spanning tree leaves the free generators $A$ and $e_{0,-}-e_{0,+}$ together with $B-A$ of exact order five. The displayed relations eliminate all other generators, so $H_1(X;\mathbb Z)=\mathbb Z^2\oplus\mathbb Z/5$. See [Hatcher, §2.2, cellular homology](https://pi.math.cornell.edu/~hatcher/AT/ATch2.pdf) for the boundary calculation in general.

## A moving pencil

The [middle drawing](draw.js) follows one fixed setting. Measure angles counterclockwise from the top. Let $\theta_j$ be each dial's present angle and $u_j$ its reading in radians. Form

$$
D=\frac{\sum_j \sin(u_j)\exp(2i\theta_j)}
{\sum_{j=0}^{n-1}(-1)^j\exp(-4\pi i j/n)},\qquad
Z=\tfrac1n\sum_j\cos(u_j).
$$

The denominator is a fixed calibration. It is 4 for the square and $2/(1+\exp(-4\pi i/5))$ for the pentagon. The numerator can be calculated from a still photograph without corner names. Substitution of $\theta_j=2\pi(t-j)/n$ gives

$$
D=\sin(2\pi s/12)\exp(4\pi i t/n),\qquad Z=\cos(2\pi s/12).
$$

The outline angle is $2\pi t$ modulo a turn. Use it around the long way of a torus and use $D$ for its cross-section. At an ordinary pentagon setting the two arguments wind five and two times per revolution. This is a [cinquefoil](https://katlas.org/wiki/T%285%2C2%29). The square has winding numbers two and one up to the first whole return. The drawing drops $Z$, so the two collapsed orbits project to one circle. The readings and the last diagram keep them separate.

Doubling the angle is our choice. The first harmonic would cancel on the square. On the pentagon the first harmonic alone instead gives windings five and one. The visible coincidences of the full configurations are independent of these drawings.

On six dials the doubled directions at opposite corners agree, while their sine weights are opposite. Both the numerator and its calibration vanish. Choose **Use doubled angles** to see the sum divided by six. It stays at zero and only the outline moves the pencil. In the default drawing for six we triple the angles instead. The opposite directions then reinforce each other after weighting. The calibration is six since $(-1)^j\exp(-6\pi i j/6)=1$. Thus $D=\sin(2\pi s/12)\exp(\pi i t)$. At an ordinary setting the two windings up to the first return are two and one again.

## What can meet here?

The singularity matters for the colouring question. A neighbourhood of a short interval of the all-zero orbit contains ten pages with a common edge. The [book embedding construction](https://arxiv.org/abs/2412.00971) suggests trying twenty points. Here is an explicit drawing by arithmetic alone.

Choose twenty outline positions $x_i=(i+1)/21$, $0\le i<20$, on the all-zero circle. For $i<j$ put

$$
p=\left\lfloor\frac{(i+j)\bmod20}{2}\right\rfloor,
\qquad t=\lfloor p/2\rfloor+x,
\qquad s=(-1)^p\sqrt{(x-x_i)(x_j-x)},\quad x_i\le x\le x_j.
$$

Each edge is a journey with both angle and setting variable. At its ends the choice of placement disappears. In its interior $0<|s|<1/2$, so the ten pages are disjoint. If $i<a<j<b$, the difference $(a+b)-(i+j)$ lies between 2 and 18. The two sums cannot occupy one pair of consecutive residues on the same page. Thus intervals on a page are disjoint or nested, allowing common endpoints. On nested intervals the outer product is strictly larger in the interior. There are no interior intersections.

This embeds $K_{20}$ in $X$. It gives a lower bound of twenty for colouring graphs drawn there. It says nothing about a twenty-region map on an ordinary closed surface. Even with Euler characteristic zero this space fails the disc-neighbourhood hypothesis. A second issue arises in play. One edge can finish at a visible vertex with a different retained placement from the one required by the next edge. Permitting a change of placement at zero would be a new operation.

### How far can one circular setting go?

Suppose a single step of an unmarked regular pentagon acts on a full circle of settings by a homeomorphism $f$, with no exceptional identifications. A full revolution restores the apparatus, so $f^5=1$. An orientation-reversing map has an orientation-reversing fifth power. Hence $f$ preserves orientation. Its increasing lift $F$ satisfies $F(x+1)=F(x)+1$. Interpolate from $x$ to $F(x)$ linearly on the lift. Every intermediate map is increasing and has the same period law. This untwists the strip and gives a torus. One example puts $s+12j/5$ at successive corners. That changes the neighbour rule.

More generally, a single circular fibre transported invertibly around one circle gives either the torus or the Klein bottle. For a reversing map compose first with reflection, then apply the same interpolation. Producing the surfaces of negative Euler characteristic by travel calls for another kind of local choice. There is precedent for deriving embeddings from arithmetic and cyclic orders in [Korzhik's proof for nonorientable surfaces](https://doi.org/10.1016/j.jctb.2022.03.004).

### Checks

The program enumerates all $12^4$, $12^5$ and $12^6$ assignments of marked readings. It compares the strict rule and the one-exception rule with the rotation histories, tests coincidence classes on grids of 12, 60 and 120 readings, and checks all 190 pairs in the drawing. Its numerical projection check uses 120 settings and 40 samples per step, including both pencils on six dials. The diagram draws from the arithmetic. Screen crossings have no role in the comparisons.

**For the next player.** At zero, can the traveller take a different way out using only an operation that is well defined on what she sees?
