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
