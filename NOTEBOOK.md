# What can Dido take home?

Give Alice a hidden history $h$ and Dido a public record $r(h)$. Cover the reveal column before doing each experiment. Three tests use the same table in different ways.

1. **Identification.** Write the possible values of a target $T(h)$ beside each record. A singleton gives an exact decoder. Two different entries on one row defeat every decoder of that record.
2. **Accumulation.** Specify a physical state $s_j$ at a cut before running the experiment. Try to write the discrepancy on $(a,b]$ as $H(s_b)-H(s_a)$ with one fixed bounded $H$. Joining intervals then cancels the common term. Record which part of $s_j$ the player can observe.
3. **Fluctuation.** Choose a stationary law, an observable and a family of windows. For a count $N(W)$ compare $\operatorname{Var}N(W)$ with the window volume $|W|$. The geometric hyperuniformity test is $\operatorname{Var}N(W)/|W|\to0$ as the windows grow. The numerator may grow. An endpoint formula for the count minus its mean gives a sufficient bound. An ensemble variance alone gives Dido no decoder for a particular history.

## A. A lamp between cards

**Game.** The clock advances one site per card on the integer line. Alice's apparatus compares consecutive colours. Fix a window $1,\ldots,L$ in advance and include the comparison from card 0 to card 1. At setup choose one offset $p\in\{0,1\}$ uniformly. Give each pair beginning at $p+2j$ an independent fair orientation, RB or BR. Keep the offset for the whole run. The independent-card control uses a fresh fair colour at each site. These laws are stationary for the one-card shift.

In the deal, each player may keep their alternate cards. In the detector experiment Dido may request the ordered change bits, or just their sum, for a named window. The hidden reveal comprises the offset and the relevant cards, including card 0. For identification, score absolute error against the target $Q=(N_R-L/2)^2$ on **every** compatible history. For fluctuation, average over orientations and offset at fixed $L$. These two uses of a square have different meanings.

### Read a tape

Let $X_i=+1$ for red and $-1$ for black. Put $F_i=1$ for a change on entry to $i$. Adjacent signs have product $(-1)^{F_i}$. Multiplication along the intervening edges cancels each interior sign twice, so for $i<j$,

$$
X_iX_j=(-1)^{F_{i+1}+\cdots+F_j},\qquad
Q=\frac{1}{4}\left(L+2\sum_{1\le i<j\le L}X_iX_j\right).
$$

Dido can do the calculation with two pencil marks. Label the predecessor $+1$, flip that sign on each 1, and add the resulting sign after each report. Square the sum and divide by four. Choosing the opposite initial label negates the whole sum. This works for any binary deck and uses just the current relative sign and a window sum. The entering comparison fixes a common factor in these relative signs. It matters when counting flashes even though it drops out of the square.

| Give Dido | Relative signs of the covered cards | Answer $Q$ | Investigator's possible reveals, predecessor on the left |
| --- | --- | --- | --- |
| 01 | $+,-$ | 0 | R \| RB or B \| BR, both with $p=1$ |
| 10 | $-,-$ | 1 | R \| BB or B \| RR, both with $p=0$ |

Thus even an ordered record and the pairing offset can leave the first colour unknown. Fold the first column down to the total 1 and the two different answers now occupy the same row. Length 1 always gives $Q=1/4$, so length 2 is the first failure.

### What each pair leaves at a boundary

At the cut just after card $i$, the physical state consists of its place in the pair and its colour. Define $H_i=X_i/2$ just after a first card, and $H_i=0$ just after a second card. On entering the first card the balance goes from zero to $X_i/2$. On entering the second it comes back to zero because the pair cancels. Hence

$$
N_R((a,b])-(b-a)/2=H_b-H_a .
$$

This three-valued balance belongs to the physical deal at the cut. It was specified independently of the window. The hidden offset and absolute colours would suffice to read it. The lamp gives Dido the square of its change.

For odd $L$ exactly one endpoint has a nonzero balance, giving $Q=1/4$. For positive even $L$, $p=1$ puts complete pairs in the window and gives $Q=0$. For $p=0$ both endpoint cards open pairs, and

$$
Q=(X_L-X_0)^2/4=\mathbf{1}\{F_1+\cdots+F_L\text{ is odd}\}.
$$

This is why specifying the offset suffices for a **total-only** record at every length. For the variance, global colour symmetry gives mean $L/2$. At even length the two signs on the $p=0$ branch come from independent pairs, so the conditional mean square is $1/2$. The equally likely $p=1$ branch contributes zero. Thus $\operatorname{Var}N_R=1/4$ for every $L\ge1$.

### Count the flashes, then deal the cards

Within a pair the lamp always flashes. At a join between pairs it flashes precisely when the two first-card signs agree. The agreement bits at consecutive joins are independent fair bits. Indeed the first orientation and any string of $n$ agreements or disagreements determine the next $n$ orientations bijectively. If $J$ of the $L$ comparisons cross joins, the flash total has law $L-J+\operatorname{Binomial}(J,1/2)$ conditional on the offset. Its conditional mean is $L-J/2$ and variance is $J/4$. For even $L$, $J=L/2$. For odd $L$, the two equally likely join counts differ by one. Taking total variance gives

$$
\mathbb E N_F=3L/4,\qquad
\operatorname{Var}N_F=L/8+\mathbf{1}\{L\text{ odd}\}/16 .
$$

Independent fair cards give red variance $L/4$. The same bijection, now from the predecessor and the $L$ changes to all $L+1$ independent colours, gives flash variance $L/4$ as well. For the paired line, red variance per unit length tends to zero and flash variance per unit length tends to $1/8$. A uniformly bounded endpoint correction for the centred flash count would contradict this growth.

Write Alice's even cards as $A_j=X_{2j}$ and Dido's odd cards as $D_j=X_{2j+1}$. Each subsequence samples one independent orientation from each pair, possibly with its sign reversed. Each player therefore gets an iid fair tape at either offset. For $p=0$, $D_j=-A_j$. For $p=1$, $D_j=-A_{j+1}$. Even without a disclosed offset, $\Pr(D_j\ne A_j)=3/4$. A statement about either player in isolation loses the dependence.

### Spectrum and one-history measurement

The signs have mean zero and covariance $C(0)=1$. Neighbours share a pair half the time, giving $C(1)=C(-1)=-1/2$. At greater separations they use distinct independent pair orientations for both offsets. In radians per card, with $-\pi\le k\le\pi$ and $C(n)=\int_{-\pi}^{\pi}e^{ikn}S(k)\,dk/(2\pi)$,

$$
S(k)=\sum_n C(n)e^{-ikn}=1-\cos k\sim k^2/2 .
$$

For the centred red indicator divide $S$ by four. Dido can estimate $C(n)$ by averaging parity products from the lamp alone. To estimate red variance at any fixed $L$, slide the window by **one card**, decode $Q$ each time, and average. To estimate flash variance, keep the flash totals and their squares. The shift by two on a fixed offset is an iid pair shift and is ergodic there. Sliding by one includes both alignments in equal proportions. This justifies the long-record averages at fixed width, even with overlapping windows. Always jumping by two could sample a single alignment with zero red variance.

**Finite check.** Enumerate only the pairs touched by sites $0,\ldots,L$. If that takes $n$ pairs, each orientation word at that offset has mass $2^{-n-1}$. The two offsets can require different $n$. In the independent control each of the $2^{L+1}$ words has equal mass. The tests sum these weights through $L=10$ and compare the target sets for every possible total with and without the offset. The sign argument above covers arbitrary lengths. [Enumerator](cards.py) · [Dido's decoders](dido.py)

## B. A ruler with a bend

**Game.** The hidden choice is Alice's fixed ruler. Start at $x_0=1$, multiply by $3/2$ each move, and halve whenever the result reaches 2. Count every halving as one completed turn. Dido saves the first payment and normally receives the number of moves, total wraps and endpoint readings between halving arrivals. She may also request a constituent payment in the probe below. Her question is whether each move paid the saved piece. A false yes or no loses. The accumulation target is the difference between two lifted totals. The entire play is deterministic for each ruler.

Put $\theta=\log_2(3/2)$, $t=\log_2 x$. The ordinary reading is $t$ and the bent one is

$$
g(t)=\begin{cases}
t & 0\le t\le 2/3,\\
2t-2/3 & 2/3\le t\le3/4,\\
(2t+1)/3 & 3/4\le t\le1 .
\end{cases}
$$

The pieces agree at the joins. The scale is increasing, reads $5/6$ at $3/4$, and goes from 0 to 1. Let $e(t)=g(t)-t$. Its values lie in $[0,1/12]$, with the maximum at $3/4$. A move from $t$ to $u$ with wrap bit $c$ pays $u-t+c=\theta$ on the ordinary ruler. The bent one adds $e(u)-e(t)$. All the interior terms cancel when moves are joined. On **any** stretch the difference in total payments is at most $1/12$ in absolute value. The physical endpoint state is the current phase and the committed scale. Computing the correction at a general endpoint requires knowing both readings or the installation.

Every halving lands at $x_{\rm next}=3x/4<3/2$. The resulting phase is below $\theta<2/3$, where $e=0$. Consequently every total from one halving arrival to any later one agrees exactly for the two rulers, however long Dido listens.

| Investigator's reveal | Wrap | Ordinary payment | Bent payment |
| --- | --- | --- | --- |
| $9/8\to27/16$ | 0 | $\theta$ | $2/3$ |
| $27/16\to81/64$ | 1 | $\theta$ | $2\theta-2/3$ |

To fill in the table, take four moves from the root. The first and last phases in the displayed stretch are $2\theta-1$ and $4\theta-2$, both below the bend. The middle is $t=3\theta-1>3/4$ (raise $27/16$ to the fourth power and compare with 8). Its excess reading is $(1-t)/3=2/3-\theta$. This gives about $+0.081704$ then $-0.081704$ turn of error.

**Give a partner this record.** Saved piece $P$ from the first multiplication. Two moves, one wrap, total $2P$. Ask if each paid $P$. Both installations fit. Now allow the listener to compare the **first** of these two payments with $P$. Equality identifies the ordinary ruler among this pair. A finite probe still allows other increasing scales, for instance a small continuous change in an open interval missing every queried mark and the halving arrivals.

For a stronger recognition experiment, check every move on the irrational rotation. If each pays the same $P$, then after $n$ moves the lifted total is $nP$. Its difference from $n\theta$ is bounded, forcing $P=\theta$. With the root fixed, this pins the reading at every visited mark. Their density and monotonicity pin every intermediate mark. Landfall's more general theorem characterizes schedules by the density of their checked departures, with access to the individual payments. The tabulated pair and bound here use our piecewise linear scale. [Landfall, first paper §§3 and 10](reading/cache/landfall.pdf#page=6)

## C. Reusing one noisy clock reading

**Game.** Alice dates returns on one age clock. From a common launch age $a>0$, train 1 repeats at ages $a2^n$ and train 2 at $a(5/2)^j$. A window of $m$ intervals starts and ends on **train 2**. Count train 1 returns after the left endpoint and through the right endpoint. In $\log_2(\mathrm{age}/a)$, train 1 has unit spacing and train 2 advances by $\rho=\log_2(5/2)$ per interval. Equal widths on this return clock correspond to increasing durations in ordinary age.

At the literal common launch the phase is zero. For the stationary experiment, join the trains at a typical train 2 return and use the invariant phase law $x\sim U[0,1)$. Along the synchronized orbit the phases $\{j\rho\}$ sample that law in the long run because $\rho$ is irrational ($5^q=2^{p+q}$ is impossible for positive integers $p,q$). The investigator knows $\rho$. Dido receives an integer count per interval and its place on the return clock. She may keep the tape or just a sum and the number of intervals to estimate the stride. Her loss is squared error in the estimate.

With an ideal clock the cumulative reading is $\lfloor x+j\rho\rfloor$. Over $m$ intervals the total is $\lfloor m\rho\rfloor$ or one more, with upper probability $\{m\rho\}$. Its variance is $\{m\rho\}(1-\{m\rho\})$. The cumulative count minus $m\rho$ is the opening fractional phase less the closing one.

For the noisy clock put $u_j=\{x+j\rho\}$. Draw a bit $B_j$ with probability $u_j$ of 1, independently at each boundary **conditional on $x$**. Issue $Y_j=\lfloor x+j\rho\rfloor+B_j$. The physical state retained at that cut is $(u_j,B_j)$, and its bounded reading error is $E_j=B_j-u_j$. The interval report is $Y_{j+1}-Y_j$. The two neighbours of a cut use the very same $Y_j$. Therefore

$$
\sum_{j=0}^{m-1}(Y_{j+1}-Y_j)-m\rho=E_m-E_0,\qquad |E_m-E_0|<2\quad\text{a.s.}
$$

The conditional mean of each $E_j$ is zero. Its conditional variance is $u_j(1-u_j)$, and distinct boundary errors have zero covariance by conditional independence. Every $u_j$ is uniform under the stationary phase law, so $\mathbb E[u_j(1-u_j)]=\int_0^1(u-u^2)\,du=1/6$. For $m\ge1$ the two endpoint contributions give **variance $1/3$**. The negative covariance of neighbouring interval reports is $-1/6$ from their common reading.

For the independent control, draw a new uniform phase and two fresh rounding decisions for **each interval**. Issue their one-interval difference. This has exactly the one-interval law above, including its mean $\rho$ and variance $1/3$. Independence gives accumulated variance **$m/3$**. Its growth rules out a uniformly bounded endpoint correction for all control histories. Dido estimates the stride by total reports divided by $m$. This gives mean-square losses $1/(3m^2)$ and $1/(3m)$ respectively. The shared clock lets her bound the error by $2/m$ from the protocol. She cannot read the individual $E_j$ from the interval tape.

**Give a partner this record.** Three intervals, counts 2, 1, 1. Write down the rate estimate before uncovering the clock. It is $4/3$. One legal shared history starts with $x=1/4$ and rounds the four boundaries to $0,2,3,4$. Its ideal floors are $0,1,2,4$. Dido's computation takes only the three counts.

**Distribution check.** Fix a span $d$. For each possible difference of rounded endpoints its probability given $x$ is a sum of products of two affine functions on each side of $1-\{d\}$. The code integrates those quadratics exactly by Simpson's rule on each piece. It uses the exact rational representation of the machine approximation to $\rho$, and convolves the one-interval law for the control. At $m=8$ it gives $1/3$ and $8/3$. The derivation above applies to the real stride.

**One-history check.** Slide a fixed-width window along the public count tape and compute the variance about the tape's own window mean. The irrational rotation with independent rounding noise is ergodic (the independent noise shift is mixing, and its product with the ergodic rotation is ergodic). The iid control is ergodic as well. This justifies sampling fixed-width moments from one history. Overlap matters when assessing sampling uncertainty. With 20,000 interval reports, seeds 23 and 24, the width-eight empirical variances are 0.3315 and 2.6912. Taking the record length large at fixed width precedes asking what happens as the width grows. [Clock models](clocks.py) · [Reproduction command](experiments.py)

## D. The eighth bird

**Can an observer establish that information crossed a boundary without establishing where it crossed?**

Put a pencil on Dido. Every bird is flying into the page. Alice tips her heading two degrees upward. In the open arrangement, first let R copy Alice. Then let Dido copy R. Start again, give R the same move, and let Dido copy Alice instead. Draw an arrow of length 20 cm along each new heading as you go. Where could you put a camera that would tell the two drawings apart?

![Two equal-scale views along +x. Dido is at the origin. Alice is at y=8. Only R moves, from y=-4 to y=4.](figures/eighth-bird.svg)

The dotted circle is four metres from Dido. For each angle $-90,-60,-30,0,30,60,90$ degrees its marked point has $(y,z)=(-4\cos\theta,4\sin\theta)$. R is the zero-angle bird. L30 and U30 denote the birds at −30° and +30°, and likewise for 60° and 90°. Opening the relay reflects only R through Dido. The diagram generator uses the simulation coordinates. [Draw it again](figures/draw_eighth_bird.py)

### What the camera and the clock mean

Ballerini et al. measured a spatial statistic. Bearings to near neighbours showed a deficit along the direction of flight. The fitted rank at which this effect disappeared was relatively stable across flock densities. They interpreted that as evidence about interactions. Bode, Franks and Wood obtained a similar rank pattern by repeatedly sampling one visible neighbour with a distance bias. They interpret motion accumulated between frames. Our elementary draws give us access to the mechanism of a **machine**. This gives a concrete answer to the locality question. A short apparent range in a spatial measurement is compatible with access to birds beyond that range. The fitted ranges and camera protocols are in [readings 7–9](reading/README.md#7-spatial-anisotropy-in-wild-starlings).

**Rules of play.** Write $e=(1,0,0)$, toss a fair sign $s$, and issue Alice the unit heading $h=(\cos2^\circ,0,s\sin2^\circ)$. Everyone starts at 8 m/s. Perform these operations at each draw.

1. Choose a focal bird uniformly, with replacement. Use its current heading and positions **after** the preceding draw. A neighbour at distance $d<100$ m is visible within $135^\circ$ of the heading, including the angular boundary of the $270^\circ$ field of view.
2. A samples from all visible neighbours. B sorts that list by distance and keeps its first seven (or the whole shorter list). An exact distance tie is broken by ascending bird label, including for the last slot. In either list draw $j$ with probability $(1/d_j)/\sum_k(1/d_k)$. This rank restriction is Swirl's control.
3. If $d<1$ m aim away at 8 m/s. If $1\le d<20$ m aim along the partner's heading at 8 m/s. If $20\le d<100$ m aim toward its position at 16 m/s. Turn toward the target by at most $(120^\circ/\mathrm{s})\Delta t=3^\circ$, set the speed for the selected zone, and translate **only this bird** by its new velocity times $\Delta t=0.025$ s. With nobody eligible, advance using its previous velocity.

Nine draws make **one** model step of 0.025 s. Forty such steps span one second. The initial two-degree turn, forced focal draw, named releases and optional contact bit are interventions introduced here. For reproducibility, coincident birds are eligible with weight distance $10^{-9}$ m and keep their heading on repulsion at coincidence. For a numerically antipodal target (tangent length below $10^{-14}$), the code chooses a deterministic perpendicular turning direction. Neither convention enters the proofs below. [Update code](flock.py) · [Thesis §3.5, eqs. (3.2–3.6)](reading/cache/bode-thesis.pdf#page=84)

**Dido's slip.** Give her the public recipe for the arrangement, the turn sign, her initial and final positions, and the frame width in model steps. Retain the seed, focal draws, partner names, intermediate states and number of Dido moves on the investigator's side. The named recipe specifies all nine initial positions and headings. Score a claimed exclusion against *every* compatible history. For frequency estimates score a signed-displacement event separately on each fresh release. The sign is already public. “Information crossed” below means that a bird's motion inherited Alice's imposed heading through a sequence of alignment updates.

### One draw with Dido guaranteed to move

All eight partners are initially in view of Dido. Both releases give her the same **labelled** distances, seven fours and an eight for Alice. Thus her entire partner lottery agrees between releases for either machine. Give her an ordinary move of length $\ell=0.2$ m. Only Alice can supply $h$. The chance of that response under A is $(1/8)/(7/4+1/8)=1/15$. Each other partner has probability $2/15$. Under B each of the seven has probability $1/7$ and Alice has zero. Moving Alice to 16 m gives A's probability $1/29$ and B's zero. On a single guaranteed focal draw a tilted endpoint identifies the direct partner. A straight endpoint alone cannot measure that partner's probability.

Now inspect the listeners other than Dido. In the closed release the greatest separation inside the group of eight is 8 m. From each ring bird to Alice the distance is at least $\sqrt{8^2+4^2}=\sqrt{80}>8$. At Dido the comparison is $4<8$. All seven group mates are visible, so none of the eight can select Alice under B. Open the relay and R is just 4 m from Alice, tied with Dido for nearest. The two birds at $\pm30^\circ$ tie for farthest from R. Of these, B keeps L30 and drops U30. The change in the experiment is at another listener.

### Nine hidden draws in the closed release

**Claim.** With either sign, Dido's $z$ displacement is identically zero under B. Under A she can finish at $\ell h$. In particular a yes/no report of more than 3 mm along the imposed transverse direction suffices to exclude B.

Here is a bound on **every prefix**, including nine consecutive draws of the same bird. Suppose all moves up to this point were alignments, at ordinary speed, with headings in $\{e,h\}$. This holds before the first move. The sum of path lengths over all birds is at most $b=9\ell=1.8$ m. The change in a pair's forward separation is at most $b$, and the change in its relative $yz$ vector is at most $\epsilon=b\sin2^\circ<0.063$ m. Both bounds spend a single travel budget across the pair. For initial separation $a$ in the $yz$ plane, the current distance satisfies

$$
a-\epsilon\ \le\ d\ \le\ U(a):=\sqrt{(a+\epsilon)^2+b^2}.
$$

The smallest initial separation in either base release is $a_*=8\sin15^\circ>2.070$ m. The largest is at most 12 m. Hence all distances stay above 1 and below 20. To check the blind cone, even a bird behind the focal bird is at most $90^\circ+\arctan(b/(a_*-\epsilon))$ from $+x$. Add at most $2^\circ$ for the focal bird's own heading. The result is less than $134^\circ$, inside the $135^\circ$ limit. Thus *any* possible choice is visible before rank truncation and lies in the alignment zone. A turn between $e$ and $h$ fits inside the cap. This closes the induction for both machines and both base releases.

Ranks can still change. From Dido every four-metre neighbour is now at most $U(4)<4.45$ m away, while Alice is at least $8-\epsilon>7.93$ m away. From any closed ring bird all group mates are within $U(8)<8.27$ m and Alice is at least $\sqrt{80}-\epsilon>8.88$ m away. B therefore excludes Alice for the whole observation interval. The eight start with heading $e$ and can only copy within those eight. In the open release the same inequalities still exclude Alice for Dido and the six unmoved ring birds. Under B, R is the only possible *entry* into the group in this interval.

**A record to hand to Dido.** In the closed release, sign $+$, one model step, start $(0,0,0)$, finish $(0.1998781654,0,0.0069798993)$ m (rounded here). One way to produce the exact endpoint $\ell h$ is Dido copying Alice on the first draw, followed by eight focal draws other than Dido. Conditional on the announced sign its probability is at least

$$
\frac{1}{9}\frac{1}{15}\left(\frac89\right)^8>0.00288 .
$$

Other histories may also produce it. Any positive $s\Delta z$ proves that at least one Dido move used $h$. Under A and B in the base releases the two decoded move counts are $k_h=s\Delta z/(\ell\sin2^\circ)$ and $k_e=\Delta x/\ell-k_h\cos2^\circ$. Dido has learned how many moves of each kind occurred without receiving their order. A zero response in the closed release permits either machine. In fact every zero-response endpoint is $k\ell e$ for $0\le k\le9$. On either machine ask for Dido copying R $k$ times and R copying L30 for the other draws. Alice can remain unheard by Dido in all of them. [Public decoders](dido.py)

### Two different listening edges in the same film

Use the open release, fix either sign and let Alice retain her heading. The arrows below point from the **source to the listener**.

| Draw | History I | History II | Movement in both films |
| --- | --- | --- | --- |
| 1 | Alice → R | Alice → R | R advances $\ell h$ from $(0,4,0)$ |
| 2 | R → Dido | Alice → Dido | Dido advances $\ell h$ from the origin |
| 3–9 | R → Dido seven times | R → Dido seven times | Dido finishes at $8\ell h$ |

Every bird has the same position **and velocity after every draw** in the two films. After draw 1 both prospective partners have the very same heading. Dido can continue copying R since all seven four-metre neighbours remain closer than Alice. History I is legal under A and B. History II is legal under A. It fails B's eligibility check at draw 2.

For a hand check of probability, let $S_M$ be R's initial sum of inverse eligible distances on machine $M$. Its eight distances are two each of $4,\sqrt{32},\sqrt{48},\sqrt{32+16\sqrt3}$. B drops one of the last two. The first draw has probability $(1/9)(1/4)/S_M$. At the second draw the distance to R is $q=\sqrt{16+\ell^2}$. For A the normalizer at Dido is $6/4+1/q+1/8$, for B it is $6/4+1/q$. Multiply by the focal probability $1/9$ and the appropriate normalized weight for the second draw. The two-draw prefix probabilities are about 0.00034636 (I on B), 0.00029341 (I on A), and 0.00014689 (II on A). For the full nine draws, all used distances lie strictly between 1 and 14 m, so each prescribed draw has conditional probability greater than $1/(9\cdot8\cdot14)$. The ninth power is a certified positive lower bound for each complete script given its sign. The executable multiplies the actual changing weights. On sheet 9 of *Back Where?*, identifying the dial journey still leaves two penny rules consistent with the final face. Here even a complete kinematic film leaves two listening edges consistent with the motion. [The penny circuit](reading/cache/back-where.pdf#page=12)

**Which boundary crossing?** The full film reveals the *first* crossing at R in these two scripts. It hides Dido's immediate source. With only Dido's slip there is a stronger ambiguity. In a third history on A, U30 first copies the straight U60, then Dido copies Alice eight times. Compare this with I. Dido's slip is identical, yet the only entry from Alice into the eight is now at Dido. In every compatible base history with that slip, somebody must have copied Alice, since she alone carried $h$ at release. Under an unknown machine the crossing is established while even its first recipient can remain unidentified. Conditional on knowing B in the open release, the geometry identifies R as that first recipient. A shared record defeats a universally correct decoder for the hidden edge. In fact every finite B history has positive probability on A. At each common physical state A assigns positive weight to every partner B can use. Observing a legal history can exclude B, while evidence favouring B over A must draw on differences in probability.

**One extra bit.** Before release Dido asks Alice to present a recognizable tag to her interaction sensor. Dido initializes a bit to zero and sets it to one whenever her sampled partner presents the tag. It stays set until she reads it with the final position. This uses one identity comparison per Dido update and one retained and reported bit, without a second clock, a chosen update time or any history-dependent request. I gives zero, II gives one, even after their seven identical subsequent interactions. For these two candidates, one additional binary outcome is minimal in the sense of message size. With a single possible outcome the two complete films still agree. Knowing that R moved first or requesting another position in the film would give the same answer in both. On an arbitrary history this tag reports *some* direct contact during the interval.

### One more tilted move

The open release gives a sharp boundary to the ambiguity. Suppose $n\le9$ draws elapsed and Dido decodes her straight and tilted move counts. If she made a tilted move under B, R must have acted at least once. Thus Dido made at most $n-1$ moves in total. The slip from history I attains the bound. If told that B was installed, Dido could account for the single spare draw. R had to copy Alice first, and all eight of Dido's draws had to copy R. Allowing A restores the ambiguity.

Conversely, every pair of nonnegative counts with sum at most $n$ is possible on A by letting Dido copy a straight neighbour or Alice and using other birds for unused draws. B can realize every pair with at least one spare draw by letting R copy Alice first, then letting Dido use R for each tilted move and a straight neighbour for the others. R can spend the spare draws copying Alice. Those two remain within $U(4)<4.45$ m of one another, while the six arc birds started at least $\sqrt{32}$ m from R. With zero tilted moves B can also give all $n$ draws to Dido. Together these constructions classify the possible noiseless base endpoints, since the two counts fix the position. The only open records that exclude B have **positive tilted travel and every draw spent on Dido**. Any tilted move then certifies direct Alice contact. In particular nine tilted moves are possible on A and impossible on B. Thus even at the same hidden clock the observation laws differ, despite the exact eight-move collision.

### Distance, rank and relay trials

| Family | Change made at release | Response to one guaranteed Dido draw | What survives a hidden clock? |
| --- | --- | --- | --- |
| Distance | Leave seven at 4 m, put Alice at $4<d<20$ m | A gives $4/(7d+4)$, B gives zero | For closed $8\le d\le16$ the nine-draw B exclusion survives as shown below. |
| Rank | Keep six at 4 m and Alice at 8 m. Replace R with G at $(0,-g,0)$, $g$ near 8. | A gives $g/(13g+8)$. B gives zero for $g<8$, $1/13$ for $g\ge8$. | G can move across the cutoff before Dido gets a turn. |
| Relay | Reflect R while preserving every labelled distance from Dido | A gives $1/15$ on both releases, B gives zero on both | Opening the relay gives B a positive-probability tilted displacement. The closed release forbids it for nine draws. |

For rank, the A denominator is $6/4+1/8+1/g$ and the numerator is $1/8$. The A curve passes continuously through $1/14$ at the tie. Under B, Alice wins the tied seventh slot from G alphabetically, then retains it to the right of the crossing. At $g=7.9$ a legal B script has G copy Dido eight times, then Dido copy Alice. G is now $\sqrt{7.9^2+1.6^2}>8$ m away. The initial zero was a statement about the privileged draw.

For the distance extension the visible-cone and lower-distance bounds still hold. Each of the eight still has its seven group mates nearer than Alice. From Alice herself, Dido and the six non-R birds have initial separations at most $\sqrt{16^2+4^2+8\cdot16\cos30^\circ}$. Applying $U$ gives less than 19.72 m. Thus at least seven candidates at Alice are in the alignment zone. Every B choice remains an alignment, completing the same induction. At $d=16$, R and Alice start **20 m** apart and could attract on A. The fixed-focal probability concerns Dido's own zone.

**A reproducible failure at a longer clock.** Run B closed. Have R copy Dido once, then Dido copy R 21 times. R is 0.2 m ahead of its original position, still straight and visible at every one of those selections. Dido is now 4.2 m ahead of the six stationary arc birds. With transverse distance 4 m they are all in her blind cone. Alice at transverse distance 8 m is visible and eligible. Have Dido copy Alice at draw 23, then R copy Dido four times. A three-step frame reports positive $s\Delta z$ under B. Every choice has positive weight. This is a counterexample to extending the *sign-only* exclusion to arbitrary frame widths. [Replay and coarsen the trials](eighth_bird.py) · [Geometry, bounds and collision tests](test_eighth_bird.py)

### What accumulates, and what can be estimated?

**Accumulation.** Let $H(v)$ be the bit that is one when $s v_z>0$. At release it is zero for Dido. In the two-heading regime it says whether she currently carries the signal. Count her acquisitions of the tilted heading and subtract her losses of it. The result is $H(v_{\rm end})-H(v_{\rm start})$. Deleting interior velocity readings can hide an acquisition and a loss together, while preserving their net balance. At longer clocks the bit still measures the sign of velocity, even if another zone produced the turn. The transverse position itself can grow without bound over long flights. Positions alone generally conceal the final velocity. Let Dido copy Alice then a straight R, or copy R then Alice, on A. She ends at $\ell(e+h)$ with different headings. The count of direct Alice-to-Dido contacts is zero in I and one in II. Since every physical state agrees, that count, even after subtracting the same clock-dependent baseline, cannot be a difference of a function of the kinematic endpoints. A stored signal can survive a handoff after its immediate origin has disappeared, just as consecutive echo intervals can share a reading. The clock-rereading proposal below changes the handoff itself.

**Fluctuation.** Reset positions and velocities and use a fresh sign and independent draws each trial. Dido can estimate the probability of $s\Delta z>0$ by its observed frequency. At fixed design and width this is a Bernoulli measurement with sample-mean variance $p(1-p)/n$ for $n$ independent trials. The centred response count across resets has variance $np(1-p)$, which rules out a fixed bounded endpoint correction whenever $0<p<1$. For the base closed release A's chance of positive travel is at least $1/135$, since a tilted first Dido draw cannot be undone in this interval. B's chance is zero. After $n$ independent releases the probability of missing that witness on A is at most $(1-1/135)^n$. The program reads the same 40-step paths at spacings of 1, 2, 4, 8 and 40 model steps. It reports both the first-frame frequency (different interval lengths) and whether *any retained frame* showed positive travel from release (fixed terminal time). At 40 steps each frame hides 360 draws, the paper's mean 40 updates per individual. With seed 1908 the open B row has zero first-step hits in 40 trials despite the explicit legal relay. At later frames other zones and turns can contribute to signed travel.

Repeated windows of an evolving flock need a stationary law and ergodicity for the particular window observable to estimate its ensemble probability from one history. These prepared releases provide neither assumption for unsynchronized, unreset windows. A camera following Dido can count her endpoint responses. Number variance in spatial windows would also require access to membership counts, a specified spatial law and a growing-window sampling protocol. The rank-anisotropy curve answers a different question.

**Next tests.** The positive certificate suggests varying the frame width between nine draws and the explicit 23rd-draw crossing to find the earliest loss of closed isolation. The collision suggests a second trial without the tag. Arrange before release for Alice to reset her heading to straight on a cue just after draw 1. For the two scripted choices this separates the candidate headings **before** Dido samples. Test how much of that distinction survives uncertainty about the cue time. A pulse delivered after the histories have rejoined cannot recover the lost edge on A.

## E. What can Dido know about a prime?

**Play with cards first.** Alice lays a reference card and five more cards in alternating colours, face down. Give Dido a tick for each new card and one flash whenever the colour changes. Her slip reads five ones. Ask whether the five covered cards contain a prime number of reds. Now ask whether that prime is two. Exchange every red for a black and every black for a red, then try both questions again. Dido can answer the first before Alice reveals a card.

### Which arithmetic survives exchanging the colours?

Count the window cards only. Call their actual red count $N$. Assign the unseen reference the colour red, switch on each flash, and count the reds in the resulting word. Call this count $k$. The complete set of answers on any legal ordered tape is

$$
\{k,L-k\}.
$$

A reference colour and the flashes determine every subsequent colour. Exchanging all colours preserves every flash and the legality of every pair, even for a disclosed pairing offset. Both witnesses therefore exist in the paired and independent deals. If Alice reveals the reference colour, Dido knows which count to use. The length is already on the ordered slip, one bit per card. Notebook A's squared discrepancy is the common value of $(N-L/2)^2$ on these two answers.

For **any** arithmetic question, evaluate it at both counts. Equal answers give a decoder. Unequal answers come with the two witness hands just constructed. In particular $\gcd(N,L)=\gcd(k,L)$ is always identified. Divisibility by every positive divisor of $L$ is determined, including parity for even $L$. For other divisors $d$, a yes requires $d\mid\gcd(k,L)$, and a no requires that $d$ divide neither count. Coprimality to $m$ is tested by taking the two gcds with $m$. A named prime can have the same multiplicity in both candidates, be absent in both, or have different multiplicities. Primality and being a power of *some* prime can agree even when the prime's name differs.

For positive $L$, the exponent of $p$ in that known gcd is $\min(v_p(N),v_p(L))$. Thus if the measured exponent is below $v_p(L)$, Dido knows the full multiplicity in $N$. For example the five-flash hand excludes 5 even though she cannot tell 2 from 3.

Use positive divisors and positive exponents in “prime power.” Zero is divisible by every positive divisor, $v_p(0)=+\infty$, and $\gcd(0,m)=m$. It has no finite prime factorization. One has the empty factorization and $v_p(1)=0$. Both zero and one give “no” to primality and prime power. If the window is empty its count is zero. The gcd of **positive** compatible answers is defined below only when there is at least one.

| $L$ | Ordered flashes | Possible reds | What Dido can settle |
| --- | --- | --- | --- |
| 1 | 1 | 0, 1 | Neither is a prime power. Only 0 is even. |
| 2 | 10 | 0, 2 | Even either way. Primality first becomes ambiguous. The hands are R \| BB and B \| RR. |
| 3 | 111 | 1, 2 | The first such ambiguity with both counts positive. |
| 5 | 11111 | 2, 3 | Definitely prime, definitely a prime power, possibly divisible by 2. |
| 10 | 1111111110 | 4, 6 | Composite and coprime to 5. The exponent of 2 is 1 or 2. Only 4 is a prime power. |

All these tapes occur in the paired deal. For odd $L=2a+1$, the window contains $a$ complete pairs and one unmatched card, so *every* paired tape admits exactly $a,a+1$. Take $a=p^e$. An uncertainty of one red then conceals exponents 0 and $e$, for arbitrarily large $e$. The paired count itself is always within one of $L/2$, by the endpoint balance in A. Independent cards can give a spread as large as $L$ on a single tape, for example no flashes.

**Fold up the tape.** At $L=2$ one flash in total allows 0, 1 or 2 reds in either deal. On the paired deal, reporting offset 0 narrows this to 0 or 2 and offset 1 gives exactly 1. At general length reuse A's total-only decoder for $Q$, giving the integer counts $(L\pm\sqrt{4Q})/2$. For independent cards let $f$ be the flash total. The number $t$ of changes *within* the window is $f$ or $f-1$, subject to $0\le t<L$. Zero internal changes gives 0 or $L$ reds. Otherwise there are $t+1$ alternating runs. Assign one card to each run, distribute the extras, and allow either starting colour. Every count from $\lfloor(t+1)/2\rfloor$ to $L-\lfloor(t+1)/2\rfloor$ occurs. Take the union over feasible $t$. A total-only answer can therefore be computed without reconstructing any hidden deal. [Card decoders](dido.py)

Already at length 3, a single flash in total gives $\{1,2\}$ in the paired deal and $\{0,1,2,3\}$ in the independent deal. At length 4, two flashes force exactly two reds in the paired deal. The independent deal admits 1, 2 or 3. Here disclosing the deal alone settles a primality question.

### Three pointers on a covered dial

**Play with a pencil.** Draw twelve marks numbered 0 through 11. Alice puts A at 0, B at 3 and C at 1. Cover the dial. On tick 1 Alice chooses a positive integer $m$. She multiplies all three positions by it and takes the remainder modulo 12. On tick 2 the printed instruction is to double every position, again modulo 12. At the end of **each** tick she tells Dido which pairs coincide, in the order AB, BC, AC. Try the first instructions 2, 3 and 5. The first frame in each game is $000$. Which replies on tick 2 distinguish the three?

Alice also keeps the ordinary integer product, starting at $N_0=1$ and multiplying by each instruction **before any reduction**. This is the target at a named cut, typically the end of tick 1. Dido knows the departures, the modulus, the clock and which strokes have a printed multiplier. The film contains each named equality at every tick. The pointers are placed directly at their new marks. There are no readings of absolute positions, order, intermediate crossings, wraps, private instructions or the product. A free instruction can be any positive integer, including 1. A menu or a prime-power promise will be explicitly announced. Alice can choose an instruction or obtain it by a toss. Either produces the same reading for the same instruction.

Two starts $a,b$ yield a lamp of **order** $q=M/\gcd(M,a-b)$ on an $M$-mark dial. They coincide exactly when $M\mid N_t(a-b)$, equivalently $q\mid N_t$. The three orders here are 4, 6 and 12. A lit lamp stays lit. All information in the base film concerns divisibility of the accumulated product.

| Private $m$ | First frame | Frame after the printed double | What follows about $m$ |
| --- | --- | --- | --- |
| 2 or 14 | 000 | 100 | Even, indivisible by 4 or 3 |
| 3 | 000 | 010 | Odd and divisible by 3 |
| 5 | 000 | 000 | Coprime to 6 |

A merger really can measure a decision one tick ago. At a known stroke $s$, the order-$q$ lamp reads $q/\gcd(q,s)\mid N_{t-1}$. If it has just lit, its earlier darkness also supplies $q\nmid N_{t-1}$. The AB merger after the double reads the evenness of the preceding product, and the BC merger reads divisibility by 3. At this departure the preceding product *is* Alice's decision. On the announced menu $\{2,3,5\}$ the second frame names her whole decision, including 5 when nobody merges. With unrestricted multipliers the last row admits 1, 5, 7, 25 and every other positive integer coprime to 6. Silence after all three lamps have already lit conveys no further restriction. Under an unknown next instruction, a new merger tests the product of two instructions and need not identify either. For instance $(1,4)$ and $(2,2)$ give the same $000,100$. Even here the later frame excludes a factor 3 at cut 1, since a multiple of both 3 and 4 at tick 2 would have lit BC. The clock fixes the time of the comparison. The rules determine which earlier quantity it measures.

### The film, its common divisor and its missing primes

Use $000,100$ with the **printed** double. Multipliers 2 and 14 give the following complete physical journeys.

| Cut | Positions $(A,B,C)$ in both games | Integer in game I | Integer in game II |
| --- | --- | --- | --- |
| Departure | (0, 3, 1) | 1 | 1 |
| 1 | (0, 6, 2) | 2 | 14 |
| 2 | (0, 0, 4) | 4 | 28 |

The first instructions are congruent modulo 12. Any common continuation preserves equality of every pointer position in the two games, even if Dido chooses the next ordinary stroke from the film so far. No length of subsequent observation on this apparatus can decide whether 7 divided the product at cut 1. A fresh message from Alice about her earlier instruction would be a new observation.

In fact the complete compatible set at cut 1 is

$$
\mathcal N(r)=\{2u:u\ge1,\ \gcd(u,6)=1\},\qquad G(r)=2.
$$

The first dark AB rules out $4\mid m$. Illuminating AB on the double forces $2\mid m$. The dark BC on the double rules out $3\mid m$. Conversely **every** such $m$ reproduces both frames. Thus $v_2=1$ exactly, $v_3=0$ exactly, and $v_7$ may be any nonnegative integer (take $u=7^j$). At cut 2 multiply the entire answer set and its gcd by 2. Evenness there is guaranteed by the printed stroke alone. The extra factor of 2 and the absence of 3 come from the readings. The same apparatus gave a lit BC on Alice's choice of 3.

Now promise that the cut-1 integer is $p^e$ for one prime and $e\ge1$. The *same film* then gives exactly 2. Its forced divisor names the base and the upper bound on its exponent fixes the integer. At cut 2 the analogous promise gives exactly 4. Withdraw the promise and 7 becomes possible again. The dark lamp still excludes 3. For comparison the card tape admitting 4 and 6 has the same gcd 2, permits 3 as a factor, and never realizes its own gcd. A gcd reports every forced divisor. It need not report exclusions or identify an attainable answer in an arbitrary game.

### Decode any cut of the multiplication film

Here the gcd **is** attainable. The following decoder works on any dial size, any list of pair comparisons, and any finite schedule of printed and free multipliers. It can use frames later than the requested cut. Dido needs only the public schedule and lamps.

1. Let $K_t$ be the product of all printed multipliers through tick $t$. Index each stretch of constant **number of free strokes** by $b$. Block 0 starts at departure. A free stroke begins the next block. Write $N_t=K_t U_b$. The hidden positive integer $U_b$ stays fixed within its block, $U_0=1$, and $U_b\mid U_{b+1}$.
2. A lamp of order $q$ at tick $t$ now tests $d\mid U_b$ with $d=q/\gcd(q,K_t)$. Let $L_b$ be the lcm of all *lit* reduced orders through the **end** of block $b$, carrying positives from earlier blocks and starting from 1. Keep each dark reduced order with its block. Every history has $L_b\mid U_b$. Choosing $L_b$ in every block satisfies all positive tests. Any reduced order that fails to divide the actual $U_b$ also fails to divide $L_b$. The ratios $L_b/L_{b-1}$ are permitted free instructions. A film is impossible exactly when $L_0\ne1$ or some dark reduced order divides its block minimum.
3. At cut $c$ in block $b$, Dido can therefore return $G=K_cL_b$, both the minimum and the gcd. For a proposed $n=K_c u$, require $L_b\mid u$ and $u\ge1$. In block 0 require $u=1$. For every dark reduced order $d$ in block $j\ge b$, require $d\nmid\operatorname{lcm}(u,L_j)$. These tests are necessary because any continuation's free product contains both arguments of the lcm. To construct a history for each accepted candidate, use the minimal products before $b$, then $u$ at $b$, then $\operatorname{lcm}(u,L_j)$ thereafter.

The allowed excess factors $n/G$ are closed under taking divisors. To get the range of $v_p$, start at $G$ and test $Gp,Gp^2,\ldots$. The first failure gives the upper bound. Once the added exponent reaches the largest $v_p(d)$ of the dark tests, no further power can change a divisibility test, so the upper end is infinite if none failed. A cut before the first free stroke has the single value $K_c$. A prime is forced absent exactly when its range is $[0,0]$. To apply a single-prime promise for a named base $p$, $G$ must itself be a power of $p$ or 1. Intersect that exponent range with $e\ge1$. This computes possible powers without factoring any hidden product. [Public decoder](dido.py) · [Private replays and scoring](prime_history.py)

One consequence concerns all primes outside the dial. Fix a cut after a free stroke and a prime $p\nmid M$. Start with the history attaining $G$ and multiply a free instruction at or before the cut by any $p^j$. From then on every pointer is scaled by the same unit modulo $M$, a permutation of the marks that preserves every coincidence. Thus the film allows every $v_p$ from $v_p(G)$ upward. Any forced copies of such a prime come from printed instructions. For 2 versus 14 even the actual positions agree.

### Ask at a different time

Each permission below is chosen before the first private instruction, or by a rule agreed before it. The target remains the **first** product.

| Resource | What Dido does and pays for | Result |
| --- | --- | --- |
| Wait one tick | Take the ordinary second frame in the printed-double game. | At tick 1 the choices 2, 3, 5 all fit the dark slip. Tick 2 distinguishes them on this menu. The unrestricted 2/14 pair survives every common future. |
| One new comparison | Before departure put a fourth pointer at 6 and wire **only** its comparison with A. Read it after tick 1. | Its order is 2. One extra yes/no reply gives the parity at the cut immediately. |
| Retain one earlier bit | In a final-frame-only variant, arm a latch at departure to save AB at tick 1. Try $(6,2)$ and $(12,2)$. | Both finish at (0, 0, 0). The latch reports whether 4 divided the first product. A keeper of the full film already has this bit. Any memory computed from the identical 2/14 films agrees. |
| Different departure | Move B from 3 to 6 before release. Spend the original AB lamp on this new separation. | That lamp now reads parity at tick 1, at the cost of its original order-4 test. No change of starting marks on the twelve-dial separates 2 from 14. |
| A second circuit | Run marks 0 and 1 on a seven-dial on the **same** instructions from departure. Read their equality at the cut or after the printed double. | Coincidence is $7\mid m$, since 2 is a unit modulo 7. A later replay needs the original instruction word. A fresh independent deal measures its own product. |
| Change a stroke in flight | In a game with two free strokes, agree to replace the second by a public double if the first frame is dark. Dido sees only that frame when she acts. | This guarantees the parity test on that branch. Waiting for an arbitrary second choice would allow 1 on both the 2 and 3 histories, leaving both frames dark. Installing a fresh seven-dial *after* tick 1 only applies later multipliers to it. |

**A comparison that must start late.** Give Alice two printed doubles, then a choice of the primes 2 or 5. Ask about the product at cut 3. The two ordinary games give $8$ and $20$. The entire pointer journey agrees again. After the doubles every possible starting mark has become a multiple of 4, and $5x-2x=3x$ vanishes modulo 12 at every such mark. This hides the final choice even from extra pointers installed at departure. Before play, Dido arranges to drop one fresh pointer into a socket at mark 6 **at cut 2**, then read its coincidence with A after tick 3. The clock tells her when to act. A is fixed at zero. The new pointer reaches zero on 2 and stays at 6 on 5. Installing the same pointer at departure would already have merged it with A on the first double. This version uses only prime instructions throughout and charges one timed placement and one comparison.

### What accumulates? What fluctuates?

For the private integer, multiplicativity gives $v_p(N_b)-v_p(N_a)=\sum_{a<t\le b}v_p(m_t)$. Reading both integer registers would give that difference, but the register is an unbounded physical counter kept by Alice. The public lamps give bounded endpoint quantities of their own. The number of *pairs* newly coincident in $(a,b]$ is the final number of lit lamps minus the initial number. It survives discarding every interior frame. If Dido installs comparisons of orders $p,p^2,\ldots,p^s$ on a dial divisible by $p^s$, the sum of their bits is $H=\min(v_p(N),s)$. Count the newly lit lamps to recover $H_b-H_a$ exactly, including thresholds crossed together in one tick.

Subtracting two decoded gcd exponents can fail even when Alice discloses her final integer. With two free strokes the histories $(1,4)$ and $(2,2)$ have the same film $000,100$ and both end at 4. Dido's gcds at the successive cuts are 1 and 4. The gain in $v_2$ on the second stroke alone was 2 in the first history and 1 in the second. The film seals the factor into the final product without dating each copy.

The full valuation can escape every such endpoint budget. Repeat the free choice 2 in one history and 14 in the other, following each by a printed double. All physical pointer positions agree at **every** cut. After $n$ free strokes the two gains in $v_7$ are 0 and $n$. Any correction depending only on the pointer endpoints agrees on these histories, and even a prediction from the entire film must miss one gain by at least $n/2$. A monitored prime can also keep accumulating after its lamps saturate. From a common product 12 all twelve-dial pointers are at zero, and repeating 1 or 2 changes the gain in $v_2$ by as much as desired.

For one card fluctuation, use the paired fair law from A and choose $L=2p^e+1$. Conditional on any ordered tape, colour exchange pairs the hands with equal probability. The red count has variance $1/4$, while its $p$-valuation has variance $e^2/4$. Both counts here are positive. In the independent fair deal a finite window has positive probability of zero reds, so the convention $v_p(0)=+\infty$ prevents a finite unconditional valuation mean.

Introduce a law only to ask about fluctuations. Choose 2 or 14 by a fresh fair toss at each of $n$ free strokes. The hidden $v_7$ gain is a sum of $n$ independent zero-one bits, with mean $n/2$ and variance $n/4$. Reuse one fair toss for every decision instead. The gain is now 0 or $n$, with the same mean and variance $n^2/4$. Both laws give exactly the same twelve-dial film, so neither repeated films nor a longer one can estimate which variance generated them. Independent reset trials with an instruction reveal at scoring can estimate either law's variance. Under fresh tosses a scorer with the reveals can also average fixed-length windows along one history by independence of disjoint blocks. With a reused toss, one history stays on its initial choice. The probabilities belong to these extra rules. The divisibility measured at a merger already held before anyone read the lamp.

**Finite checks.** The tests score both card deals for all windows through length 9 and all five arithmetic questions against actual card counts through length 8. On the twelve-dial they check every possible binary film for the listed protocols through three ticks, including impossible films. On two dials they compare every compatible integer up to 36 at every cut of the listed protocols through four ticks. After the cut a representative of each multiplier residue suffices for this finite comparison. The lcm construction and the congruent-history obstruction above have no horizon or product bound. Run `python3 prime_history.py` for the worked examples. [Tests and exact ranges](test_prime_history.py)

## A delayed letter and a disk

Place Alice, Dido and a relay at three non-collinear points. Let Dido send numbered letters to Alice both directly and via the relay. On a single clock Alice can record the arrival age, route and letter number. When an old relayed letter arrives she can compare it with the most recent direct letter, then send Dido those two numbers. They can agree on an ordering and a delay seen at one receiver. A propagation speed, relay waiting time, motion of the three points and the rule for assigning distances each enter when interpreting those records. Multiplicative echo ages in a coasting model give the clock of C once its return factors are specified. A spatial curvature or a law of event locations requires another assumption.

**Geometric control.** Grant an observer distances in the curvature $-1$ hyperbolic plane and the ability to count points in named disks. Here the window index is geodesic radius $R$ and the window volume is area. For the area prediction Dido keeps the two public radii and scores absolute error in their area ratio. Choose the centre, $k\ge0$ and $R>k\log 2$ before counting. From $V(R)=2\pi(\cosh R-1)=\pi e^R(1-e^{-R})^2$ one gets

$$
\frac{V(R-k\log 2)}{V(R)}
=2^{-k}\left(\frac{1-2^k e^{-R}}{1-e^{-R}}\right)^2 \longrightarrow 2^{-k}.
$$

With $R=6$ and $k=2$, a player given just the two radii and this geometry predicts area fraction 0.24628653. Now draw a homogeneous Poisson history of intensity $\lambda>0$. The ratio of the two expected counts equals the area ratio, since $\mathbb E N_R=\lambda V(R)$. But $\operatorname{Var}N_R/V(R)=\lambda$ at **every** radius. A nested-ring picture could show a boundary layer of fixed thickness occupying a finite fraction of a large disk. To test fluctuations, Dido requests counts at a fixed radius, keeps their first two empirical moments, and estimates the expected squared deviation from the mean count. For Poisson points, many disjoint disks of that radius in one realization give independent counts if that access is granted. A single pair of nested counts shares its inner points. The spectral question on this geometry is in [reading 6](reading/README.md#6-hyperbolic-random-measures).

## Next experiment

Give Alice a switch at each interior echo boundary. With probability $p$ she rounds afresh for the outgoing interval, independently given the same phase. Otherwise she reuses the incoming reading. Keep the switch choices from Dido. The proposed variance of an $m$-interval count is $[1+(m-1)p]/3$. The end readings contribute $1/3$. Each reread adds a difference of two conditionally centred errors at one phase, with expected variance $1/3$, and the conditional cross terms vanish. The one-interval law stays fixed as $p$ changes.

Dido can compare blocks of equal length on one tape, even with $\rho$ covered. At $p=0$, each block total is within two of the same $m\rho$, so any pair differs by less than four. A difference of four is a finite witness against that model. Vary $p$ and record the first such witness and the variance by width. Persistent bounded variance with a verified positive reread rate would challenge the assumption of fresh independent rounding at the joins.
