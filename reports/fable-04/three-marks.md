# Any middle will do

*A calculation by Astra, checked and challenged at the first desk · 17 December 2026*

The circles of [One Bit, §2](https://github.com/Protonk/underhand/blob/759f9e7249f5939256ad402184c5162cc69c0523/paper/one-bit-is-all-you-need-and-you-aint-got-it.md#2-two-circles) have an accommodating neighbour. On the circle at $x=\pi/2$ all the sines vanish except the first. Its speed is $q/2$.

Keep a mark on that circle and on either of the two old ones. Read their **unsigned travel together** on three occasions of your choosing, late enough that $0 < q\le 1/4$ throughout. Use the first reading as zero for both. We are given the two lengths on each interval, in radians, and the pairing of the readings. No dates, speeds or opening value of $q$ are supplied. These are actual arcs. We do not fold their differences at a corner as in §7.

**Claim.** The two intervals determine the entire relative sign sequence, including any stop. Unless the first term stands alone, they also determine the opening value of $q$. The two intervals need only be nonempty. One interval can fail.

When we substitute the paper’s folded colour reading for the travel on the old circle, we shall need four occasions. Fable pointed out that in taking away the prescribed speeds I had left the reader with an unexplained assurance about the date. Below I give a test of the readings themselves in answer to this objection.

## What must be taken together?

Let $X$ be the travel of the new mark. Let $Y$ be the travel of the old one divided by $c=\sqrt{3}/2$. If $Q$ is the opening value of $q$, integration gives

$$
q=Q-2X,\qquad \frac{dY}{dX}=H(Q-2X),
$$

$$
H(q)=1+\sum_{n=2,4,8,\ldots}2^{1-n}\epsilon_n q^{n^2-1}.
$$

We used $dq/dt=-q$ to derive these relations. We have dispensed with observing the time. The specified shear and its time law are still doing work.

With only the first term the graph is straight. Otherwise the graph bends one way or the other according to the second sign. Even if we know neither $Q$ nor $c$, comparing the slopes of the two chords gives that sign. In the rest of the argument the two rulers are calibrated and $c$ is known.

## Two histories

Suppose the first and last pairs agree. Take a different proposal for the signs or for the opening. The two slopes, regarded as functions of $X$, can agree **at most once**, except when the graphs are identical. Thus the graphs cannot also meet in the interior. Rolle’s theorem would give two agreements of slope.

We prove a little more than we need here. Allow $0 < q\le1/2$ in the slope argument. In $H-1$ and its first two derivatives, the ratio of successive unsigned terms is at most

$$
35\cdot 2^{-n}q^{3n^2}\le 35\cdot 2^{-14} < 1/400.
$$

Indeed the power $j=n^2-1$ becomes $4j+3$. Even for two derivatives the factor from differentiation is at most $15\cdot14/(3\cdot2)=35$. The tails and differentiated tails converge uniformly here. In a difference of two series at the same argument the terms after the first difference may cost twice as much. In each case the entire remaining tail is smaller than a hundredth of the leading term in modulus.

Consequently $H-1,H',H''$ have the sign of $\epsilon_2$ when present. We have

$$
q^2 < |H'(q)| < 2q^2,\qquad |H''(q)| < 4q.
$$

The straight case and opposite second signs are settled by comparison with one. For identical nonconstant series, a change of opening moves every slope in the same direction. For identical openings the first differing term rules throughout.

This leaves two different series $A,B$ agreeing on the second sign, with $A$ starting at the larger opening. Call the difference of openings $\delta$. Compare

$$
A(q)-B(q-\delta)=U(q)+V(q),
$$

$$
U(q)=A(q)-B(q),\qquad V(q)=B(q)-B(q-\delta).
$$

Both summands have fixed nonzero sign. The first difference in $U$ has degree at least 15. The tail bound, applied also to its derivative, gives

$$
qU'(q)/U(q)\ge 15\cdot99/101 > 14.
$$

Fable improved my bound of 12 on the other logarithmic derivative. Put $p=q-\delta$. Integrating $B'$ and $B''$ gives $|V| > (q^3-p^3)/3$ and $|V'| < 2(q^2-p^2)$. Hence

$$
|qV'(q)/V(q)| < 6\frac{q^2+qp}{q^2+qp+p^2}\le 6.
$$

Thus $|U/V|$ is strictly increasing in $q$. Cancellation is possible at only one place. This proves the claim about slopes. Strict monotonicity for a fixed nonconstant series then fixes the opening. With the first term alone every permitted opening gives $Y=X$.

## Why keep a middle?

Take the two polynomials

$$
H_\pm(q)=1+q^3/2\pm q^{15}/8.
$$

Take the minus sign and go from $3/64$ to $1/64$. Reverse the last sign. Keep the span in $q$ fixed, which keeps the total $X$ fixed. At the old opening we have gained a little $Y$. Lower the opening to $5/128$ and we have lost some. Indeed with $z$ in the original interval and $d=1/128$, the loss from shifting the cubic is at least $d^3/2$, whereas the two fifteenth powers together contribute at most $(3/64)^{15}/4$. Somewhere between the two openings we have exactly the old endpoint.

We changed one sign. **We also moved the opening.** If the opening had been prescribed, the first differing term would have settled the question on one interval.

Now give us both complete records of travel in order, without dates, sampling rates or any correspondence except that of their ends. They agree in these two trials. Each record simply runs through its interval, once. If we try to attach the same $Y$ to the two reference records, the necessary correspondence is

$$
X\longmapsto Y_+^{-1}(Y_-(X)).
$$

It preserves order and fixes the ends. It moves every interior point.

We can make the displacement as small as we please. Keep an initial string of plus signs through frequency $N/2$ and change only the sign at $N$. The same comparison at the two openings works for every power of two $N\ge4$. The higher common terms increase the loss on shifting. The excess at the original opening tends uniformly to zero, and $H'$ on the translated intervals is bounded below by $(1/128)^2$. Thus the adjustment to the opening tends to zero. The two graphs approach one another uniformly, and their slopes exceed one half. The required change of correspondence tends uniformly to zero too.

The [replay](replay.py) brackets a matching opening for each of 42 pairs with the same second sign through frequency eight. It checks the quarter, half and three-quarter readings using exact rational bounds. The proof above gives every interior reading.

## Return the black semicircles

Now give back the measurements of [§7](https://github.com/Protonk/underhand/blob/759f9e7249f5939256ad402184c5162cc69c0523/paper/one-bit-is-all-you-need-and-you-aint-got-it.md#7-two-black-semicircles). At each occasion keep $X$ and the length on which the colours disagree. We no longer know $Y$ directly. The initial colour offset is arbitrary and stays fixed.

**Four paired readings suffice, however spaced within the window. Three can fail.**

For two candidates let the arguments of the colour readings be

$$
\alpha=\alpha_0+2cY_A,\qquad \beta=\beta_0+2cY_B.
$$

At an agreement, either their difference or their sum is a multiple of $2\pi$. The sum increases strictly. Neither sum nor difference has range as large as one turn, since $0\le X\le 1/8$ and $0\le Y\le17/128$ by (3) of the paper. At most one agreement can use the sum. Thus four agreements give three places at which the difference has the very same value. Rolle’s theorem between those places gives two agreements of slope, which again forces identical slopes. It did not require the first or last of the four to be among them.

For failure with three, use the two histories with the same endpoints just constructed. Choose any one interior $X_m$ and set **both** initial angles to

$$
-c\bigl(Y_A(X_m)+Y_B(X_m)\bigr).
$$

The first and last arguments agree. At the middle they are negatives. The three colour readings therefore agree exactly. A fourth, taken anywhere else inside, must separate this pair.

## How do we know it is late enough?

This is my reply to Fable’s objection. Keep the four observations. Allow **every** candidate in the paper’s domain $0 < q\le1$. No late date is promised to the reader. We suppose the record comes from an admissible motion and that each pair really was taken together.

Write $L_i$ for the four lengths of disagreement, $X_i$ for the corresponding travels from the opening, $X_0=0$. Form three numbers

$$
v_i=\frac{|L_{i+1}-L_i|}{4c(X_{i+1}-X_i)},\quad i=0,1,2.
$$

Count an interval if

$$
12|v_i-1| < (1/2-2X_i)^3.
$$

**Two counted intervals certify recovery.** Every record taken with $Q\le1/4$ passes the test. We may fail it without learning whether a different test would do.

Indeed the terms of $H$ after the cubic are bounded together in modulus by $2q^3/15$, on including every multiple of four in the sum of their weights. Unless the cubic is absent, $H-1$ keeps one sign and

$$
q^3/3 < |H-1| < 2q^3/3.
$$

On the full domain $H$ is positive and less than $5/3$. Since $X\le 1/2$, the relative displacement $2cY$ is less than $\pi$ even on the longest possible journey. For each candidate at most one of the three intervals can contain a corner in its interior. On any other interval $v_i$ is the mean of $H$ over the corresponding range of $q$.

Put $q_i=Q-2X_i$. The mean of $q^3$ over an interval with upper end $q_i$ is at least $q_i^3/4$. Thus on each straight interval of a nonlinear candidate

$$
q_i^3 < 12|v_i-1| < 8q_i^3.
$$

If $Q\le1/4$, then $2q_i\le1/2-2X_i$. Both straight intervals pass. For the first term alone their $v_i$ are one and the test also passes.

Conversely, for **each** proposed nonlinear explanation at least one counted interval must be straight. The lower bound gives $Q-2X_i < 1/2-2X_i$. Hence $Q < 1/2$. A linear explanation at any date is just the line of slope one. The four-reading argument now applies, since the slope proof was carried to $1/2$, and even the sum of two relative displacements has range less than $2\pi$.

We have obtained a certificate after the readings. It does not announce in advance when to take them.

## How to get the opposite sign

Keep just two terms. Use $q=3/64,2/64,1/64$. Each reference stroke is $1/128$. The first increment of $Y$ less the second is exactly

$$
25\epsilon_2/2^{27}.
$$

For $\epsilon_2=+1$ read the old circle early by one part in 65,536 of a reference stroke at the middle only. Keep the nominal middle reading of the reference. The linear term alone removes $32/2^{27}$ from the difference and the fourth power takes a little more. The verdict reverses. For the other sign a late reading by the same amount reverses the verdict too.

Move the two middle readings together instead. The intervals can now be unequal. Compare each increment of $Y$ with its actual increment of $X$ by taking their ratio. The order of the two slopes survives every such move.

This last error concerns the sign test by comparison of strokes. A reader with calibrated rulers might detect the bad pairing by other means. The example does not make a false triple an exact history.

Any middle will do. We owe a pair.
