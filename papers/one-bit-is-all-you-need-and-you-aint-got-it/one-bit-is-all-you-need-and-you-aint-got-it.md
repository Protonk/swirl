# One Bit Is All You Need, And You Ain't Got It

**Abstract.** Colour half of each of two circles black, beginning where you please on either. In a certain motion of the circles three measurements of the extent to which the colours disagree determine the signs of a Fourier series to within a simultaneous change of sign. With two measurements even the sign of the second coefficient relative to the first may be in doubt. We find the cost of dispensing with a common zero. We use the signs to set a circular machine. Two such machines, whose separate motions we can follow indefinitely, are then joined. Will there be another move?

> How long can the motion which we observe have been going on?

## 1. The age of a motion

In the particular case which we shall discuss we can answer this question exactly if we know the velocity everywhere at one instant. We may be quite unable to give any upper bound if we know it at a million places at every subsequent instant. A good deal depends upon the selection of the million.

Take periods $2\pi$ in $x,y,z$, viscosity unity, and velocity $(0,u,0)$, where

$$
\begin{array}{c}
\displaystyle u(x,t)=\sum_{n=1,2,4,\ldots}\sigma_n 2^{-n} e^{-n^2(t+T)}\sin nx,\cr
\sigma_n=\pm1,\quad T>0.\quad (1)
\end{array}
$$

Here and below $n$ runs through the powers of 2, beginning with 1. The pressure is constant and there is no impressed force. The divergence and the term $u\thinspace \partial u/\partial y$ vanish, and the Navier–Stokes equations reduce to $u_t=u_{xx}$.[^ns] Until §12 we confine ourselves to shears of this kind.

At $t=-T$ the series and all its derivatives converge absolutely, since any fixed power of $n$ may be inserted in $\sum 2^{-n}$. At $t=-T-h$, where $h>0$, the moduli of the Fourier coefficients would have to be $2^{-n}e^{hn^2}$, by the differential equation for each coefficient. They do not even tend to zero. Thus the greatest possible age of the motion at $t=0$ is $T$. There is nothing singular about the velocity at its earliest date.

Stop the series at any term. The resulting motion can have been going on for ever. Yet the polynomials so obtained converge to (1), with every assigned number of derivatives, uniformly for $t\geq -T$.

If the coefficient of $\sin x$ at the present instant is $A$, then $T=-\log(2|A|)$. The first coefficient tells us exactly where the limit is, if there is one. We may require the whole series to discover whether there is one.

Take the velocities at the abscissae $2\pi j/2^d$, $0\leq j<2^d$, where $d\geq1$.[^landfall] For $n=2^{d-1}$ we have $nx=\pi j$. Each succeeding frequency doubles this multiple of $\pi$. All these terms vanish. Moreover $\dot x=0$. No amount of following the motion will improve our selection.

With $d=20$ we have rather more than our million. The first nineteen terms give the entire subsequent record at all of them, without an error in a single figure.

[^ns]: C. L. Fefferman, [*Existence and Smoothness of the Navier–Stokes Equation*](https://www.claymath.org/library/monographs/MPPc.pdf#page=64), p. 57, equations (1) and (2).

[^landfall]: Adam, [*Landfall*](https://adampunk.com/documents/landfall.pdf#page=4), §§1, 3, in particular the choice of the left end of an interval as its mantissa, p. 5. We owe (1) and the observation about the dyadic points to a communication from Adam Hyland and a collaborating agent.

<!-- page break -->

## 2. Two circles

> *Observation*
>
> “There is a kind of character in thy life\
> That to th’ observer doth thy history\
> Fully unfold.”
>
> — Duke Vincentio, William Shakespeare, [*Measure for Measure*, I.i.30–32](https://www.folger.edu/explore/shakespeares-works/measure-for-measure/read/1/1/#line-1.1.30).

There is a certain extravagance in doubling the number of places at which we take the velocity, as we see on passing from $d$ to $d+1$. The midpoints of the old intervals give, for the first term which had escaped observation,

$$
\sin\left(2^{d-1}\frac{(2j+1)\pi}{2^d}\right)=(-1)^j.
$$

All the later terms still vanish. Subtract the terms already known from the velocities at the new points, taken at one instant. We obtain the new coefficient at every point, alternately with its proper sign and the sign reversed. The mean of the answers is zero. It suffices to know whether $j$ is odd or even to make them all agree.

It is much simpler to divide the circle into three parts, and to do it once.

In a plane $z=\mathrm{constant}$ take the two circles $x=\eta\thinspace 2\pi/3$, where $\eta=\pm1$ and $y$ runs from $0$ to $2\pi$. Since $2^k\equiv(-1)^k\pmod 3$, we have, on writing $c=\sqrt3/2$ and $q=e^{-(t+T)}$,

$$
\begin{array}{c}
u=\eta\sigma_1 F(q),\quad F(q)=\displaystyle c\sum_{n=1,2,4,\ldots}\epsilon_n 2^{-n}q^{n^2},\cr
\epsilon_{2^k}=(-1)^k\sigma_1\sigma_{2^k}.\quad (2)
\end{array}
$$

In particular $\epsilon_1=1$. We admit also every finite initial sum containing the first term. There are no omissions before the last term. We use only $0<q\leq1$, even for a polynomial.

The sum of the weights $2^{-n}$ after the first is less than $1/3$, as we see by including 2 and all the multiples of 4. Hence $F(q)>cq/6>q/8$. The two circles turn equally and in opposite senses. Neither reverses. When their common speed is at most $1/32$ we must have $q<1/4$. For $0<q\leq1/4$ both $F'(q)$ and $F(q)/q$ lie between

$$
\frac{15c}{32}\quad\text{and}\quad\frac{17c}{32}.\quad (3)
$$

Indeed $n^2q^{n^2-1}\leq1/16$ for $n\geq2$, and the sum of the weights after the first is less than $1/2$. The same bounds apply to every partial sum.

Let $0<a\leq 1/32$. The speed takes each of the values $a$ and $a/2$ just once. Write $D_a$, or $D$, for the length of arc described by either circle in the interval. We shall suppose the two speeds prescribed exactly, in the units of (1). The first harmonic falls to $1/e$ of its value in unit time. We require neither date.

**Theorem 1.** *For given* $a$ *the distance alone determines all the* $\epsilon_n$, *including the place, if any, at which the series stops.*

There is a difficulty about the measurement of $D$ which we shall consider in §6. It will be as well to see first what can be done with it.

<!-- page break -->

## 3. The first neglected term

Suppose that the terms preceding $N=2^k$, $k\geq1$, have been found, and let their sum in (2) be $P$. Calculate the distance on the supposition that $P$ is the whole series. If $P(s)=a$ and $P(r)=a/2$, then, since $dq/dt=-q$, this distance is

$$
D(P)=\int_r^s P(q)\thinspace \frac{dq}{q}
=c\sum_{n < N}\frac{\epsilon_n}{n^2 2^n}(s^{n^2}-r^{n^2}).
$$

The two roots $r,s$ are uniquely determined in $(0,1/4)$, and are algebraic if $a$ is rational. Write $p=N^2$ and $M=c\thinspace 2^{-N}s^p$. Thus $M$ is the modulus of the first neglected term at the calculated beginning of the journey. We shall prove that, if there is a further term,

$$
\frac14 M < \epsilon_N\lbrace D(P)-D(F)\rbrace<2M.\quad (4)
$$

Add to the first term a second which increases the speed at every date. The journey is shortened. If we correct the integrand alone we get the wrong sign. We have prescribed the speeds at the ends of the journey and must correct the limits also.

Write $H=F-P$ and let $F(S)=a$, $F(R)=a/2$. Then

$$
\begin{array}{r}
\displaystyle D(P)-D(F)=
\int_S^s F(q)\thinspace \frac{dq}{q}\cr
\displaystyle -\int_R^r F(q)\thinspace \frac{dq}{q}
-\int_r^s H(q)\thinspace \frac{dq}{q}.\quad (5)
\end{array}
$$

The first integral is the important one. By Cauchy’s mean value theorem it is

$$
\frac{F(\xi)}{\xi F'(\xi)}\lbrace F(s)-F(S)\rbrace
=\frac{F(\xi)}{\xi F'(\xi)}H(s)
$$

for some $\xi$ between $s$ and $S$. The second is a similar multiple of $H(r)$. Both multipliers lie between $4/5$ and $6/5$, by (3).

On $0<q\leq1/4$ the ratio of the moduli of consecutive terms of $H$ is at most $2^{-N}q^{3p}<1/32$. Hence

$$
\frac{15}{16}M(q/s)^p<\epsilon_N H(q)<\frac{17}{16}M(q/s)^p.
$$

Also $r/s\leq17/30<3/5$ by (3), so that $(r/s)^p<1/6$. On multiplication by $\epsilon_N$ the three integrals in (5) are positive. The first exceeds $3M/4$ and is less than $2M$. The sum of the other two is less than

$$
\frac{17}{16}M\left(\frac65\cdot\frac16+\frac14\right)<\frac12 M.
$$

This proves (4).

<!-- page break -->

## 4. The reading of the distance

With exact comparisons, if $D=D(P)$ the series ends with $P$. Otherwise (4) gives the sign of the next term, and we repeat the calculation with the enlarged polynomial and the old value of $D$. This proves the theorem.

For the first approximation $P=cq/2$ and $D(P)=a/2$. As $\epsilon_2=-\sigma_1\sigma_2$, we have, on taking $a=1/32$, a particularly simple result. The first two coefficients of (1) have like signs if either circle turns through *farther* than $1/64$, and unlike signs if it turns through *less*. In case of equality there is no second term.

Here is a numerical example. We have taken the four signs of (1) to be $+,+,-,+$, and stopped at 8. The distance travelled is $.015629132819847416\ldots$. The errors of the successive calculations of it are as follows.[^figures]

| Last frequency retained in $P$ | $D-D(P)$ |
| ---: | ---: |
| 1 | $+4.132820\times 10^{-6}$ |
| 2 | $+2.757616\times 10^{-20}$ |
| 4 | $+2.899266\times 10^{-76}$ |
| 8 | $0$ |

It is the same journey in all four lines. A second journey, undertaken when the first calculation had been completed, might be a very poor substitute for it.

### The number of figures

There is some interest in estimating the error which we may allow in $D$. The polynomial $P$ is now given. We are to distinguish the two signs and the absence of a further term, for every continuation of $P$. Suppose that the error in the reported distance may be anything between $-2^{-b}$ and $2^{-b}$. The calculations with $P$ may be made as accurately as we please. We charge here only for the accuracy of the distance. The two speeds are prescribed exactly.

An error less than $M/8$ will do. If the reported distance differs from $D(P)$ by less than $M/8$ we stop. Otherwise the sign of the difference settles the question. An error of $M$ will not do. The mean of the distances for $P$ and for $P$ with one more term is an admissible report for either.

Thus the least number $b_N$ of binary places sufficient for the decision is

$$
b_N=N^2\log_2(1/s)+N+O(1),\quad (6)
$$

where the constant is absolute. All the quantities required to price the next sign are known *before the sign is known*.

[^figures]: One may bisect the interval [0, ¼] 320 times for each root, comparing squares to remove the square root of 3. Bound each power in the formula of §3 by its two end values, retaining the common factor *c* until after subtraction. The entries are rounded to seven significant figures.

<!-- page break -->

## 5. What date have we found?

> *Limit*
>
> “I can almost see it.”
>
> — Miley Cyrus, [*The Climb*](https://www.youtube.com/watch?v=NG2zyeVRcbs) (2009).

Suppose that the series is infinite, and let $\tau$ be the age of the motion, reckoned from its earliest possible date, when the common speed is $a$. Thus $S=e^{-\tau}$. By (3) and the estimate for $H(s)$,

$$
|s-S|\leq\frac{32}{15c}|H(s)|=O(2^{-N}4^{-N^2}).
$$

For fixed $a$ both $s$ and $S$ are bounded away from zero, so that $N^2\log(s/S)$ tends to zero. We may replace $s$ by $S$ in (6), and obtain

$$
b_N=\frac{\tau}{\log 2}N^2+N+O(1).
$$

Thus the age, measured in the time the first term takes to halve, is the coefficient of $N^2$ in an estimate of the number of figures required in a measurement of length.

Repeat the measurement, beginning where we left off. The charge for the same sign increases by $N^2\log_2(s/r)+O(1)$ binary places, by (6) applied to the two journeys. We have $s/r>5/3$.

Give us the distance to any assigned positive tolerance. We can stop the series so late that the alteration in the distance is less than this tolerance. We have kept both prescribed speeds and lost the earliest date altogether.

At any proposed last term we have a positive allowance of error for deciding whether to go on. If there is a last term we shall reach it. If there is none we can establish the presence of as many terms as we please.

<!-- page break -->

## 6. The adjustment of the zero

Two marks on one circle keep their distance apart. Put one mark on each circle and the change in the difference of their ordinates gives us twice the arc.

To measure $D_{a/2}$, the arc from $a/2$ to $a/4$, we want the instrument to read zero at $a/2$. How shall we set the marks at $a$?

The mark on the advancing circle must be behind the other by $2D_a$. There is no difficulty about complete turns. By (3) each arc is less than $17c/128$.

The directions for setting the zero, if given in full, would enable us to dispense with the experiment. They tell us every relative sign. The number of places required in $2D_a$ differs by at most one from that required in $D_a$. To read the same sign from $D_{a/2}$ costs us the extra $N^2\log_2(s/r)+O(1)$ places of §5.

We can of course wait until the speed is $a/2$ and then put the marks abreast. Indeed we can dispense with the marks. At this instant associate each point of one circle with the point of equal ordinate on the other. The motion carries this correspondence both ways. The two circles, regarded merely as sets of points, present precisely the same appearance throughout.

Here we should like to stop for a moment. We can follow the correspondence as long as we please. What use does the motion make of it? We may omit the correspondence altogether and (1) will proceed quite as well.

Let us see how little we need put on the circles, and whether we need put it there punctually.

<!-- page break -->

## 7. Two black semicircles

> *Classification*
>
> “Une classe, c’est un groupe de choses ; or les choses ne se présentent pas d’elles-mêmes ainsi groupées à l’observation.”
>
> — Émile Durkheim et Marcel Mauss, [*De quelques formes primitives de classification*](https://fr.wikisource.org/wiki/Essais_de_sociologie/07#166) (1903).

Colour half of each circle black and the remainder white. Begin each black semicircle where you please. Let the colours be carried round without spreading. This is an addition to the problem. They have no effect upon (1).

At the three prescribed speeds $a,a/2,a/4$ take the total lengths $L_0,L_1,L_2$ on which the colours disagree. Compare equal ordinates. We may displace the origin on either circle by any amount, provided we keep the displacement and the common sense of reckoning throughout. If we could move one origin afresh on each occasion we could make all three readings zero, whatever the series. We keep no account of where the black begins or which circle is which.

**Theorem 2.** *These three lengths determine everything determined by* $D_a$. *The first two do not.*

Write $d=D_a$, $e=D_{a/2}$. For the calculation let $\theta$ be the difference at speed $a$ of the ordinates at which the black begins, taking the advancing circle first. The length of disagreement is

$$
B(\theta)=2\min_{j\in\mathbb Z}|\theta-2\pi j|.
$$

For a displacement of less than half a turn we get two strips of disagreement, one at either end. The advancing circle gains $2d$ on the other, then $2e$. Our readings are

$$
B(\theta),\quad B(\theta+2d),\quad B(\theta+2d+2e).\quad (7)
$$

Take two different values $d,d'$ and start both experiments at $\theta=-(d+d')$. The second arguments are $d-d'$ and $d'-d$. The first two readings agree. We may take the second terms of (2) of opposite signs.

Put

$$
l=\tfrac14|L_1-L_0|,\qquad m=\tfrac14|L_2-L_1|.
$$

Between consecutive multiples of $\pi$ the graph of $B$ is straight, with slope $2$ or $-2$. Since $2(d+e)<\pi$, we have

$$
l\le d,\quad m\le e,\quad
\text{at least one equality}.\quad (8)
$$

It might seem necessary to discover which of the two readings of the arc we can trust. There is no need to do so.

For take any two series (2) and stop just before the first place at which they differ. By (4) the two distances lie on opposite sides of the distance for the common polynomial, or one is equal to it if the series stops there. Their order is **the same at every speed** $a$ under consideration.

Of two proposed accounts of (7) one would therefore give both arcs longer than the other. It would require both inequalities in (8) to be strict. This proves the theorem.

<!-- page break -->

## 8. The price of the third reading

We can carry out the calculation of §4 with one slight alteration. At each stage compare with the polynomial $P$ by forming

$$
\max\lbrace l-D_a(P),\thinspace m-D_{a/2}(P)\rbrace.
$$

By (8) its sign is the sign of $d-D_a(P)$, including zero. We can even interchange black and white on either circle throughout the experiment. The two differences of lengths then change sign. Their absolute values are unaltered.

How nearly can two different motions agree at all three readings? Write their arcs as $d,e$ and $d',e'$, with $d>d'$ and therefore $e>e'$. Put $h=d-d'$, $k=e-e'$.

If the first difference in the series occurs at $N$, put $p=N^2$ and use $r,s$ for their common polynomial as in §3. Applying (4) at the two speeds, and adding the errors on opposite sides of the polynomial when necessary, we have

$$
0 < k/h < 8(r/s)^p\le 8(17/30)^4<1.
$$

**Theorem 3.** *The least possible value of the greatest of the three discrepancies in length is* $2k$. Each motion may have its own original disposition of the colours.

For in the interval in which the longer motion gives equality in (8), the absolute changes of length differ by at least $4k$. At one end or the other the lengths must differ by at least $2k$.

To attain the bound put $v=h+k/2$ and start the two motions at $-v$ and $v$ respectively. The first readings agree. All four subsequent arguments of $B$ lie between $0$ and $\pi$, since $v<3d/2$ and the arcs are less than $17c/128$. The differences of the next two readings, with their signs, are

$$
4h-4v=-2k,\qquad 4h+4k-4v=2k.
$$

Thus an error of $k$ in each length will admit a common report. Take the means. Any smaller allowance separates the two motions.

For a given initial polynomial and proposed term $N$ put $M'=c\thinspace 2^{-N}r^{N^2}$. By (4) on the later journey, $k>M'/4$ if the answers at $N$ differ. An error less than $M'/4$ in each length alters the maximum above by less than $M'/8$. Compare the altered maximum with $\pm M'/8$. Between these limits we stop. Outside them we have the sign of the discrepancy, by (4). An error of $2M'$ always admits a common report for the polynomial and any single extension. The number of binary places required is therefore

$$
N^2\log_2(1/r)+N+O(1).
$$

We pay for the later journey. We may have measured the earlier one quite correctly.

There is a reason for insisting on the word *prescribed*. Alter the upper speed alone by a small amount. The ratio of the alteration in the arc to that in the speed tends to $F(S)/(S F'(S))$, by §3. It lies between $15/17$ and $17/15$. A small independent error in fixing the occasion is thus quite as serious as an error of the same order in reading the arc.

<!-- page break -->

## 8a. Which points are abreast?

In §6 we put two marks abreast by giving them equal ordinates. It would have been natural to put each as near the other as possible.

In looking for pairs of matching circles in the microwave sky the astronomers have had occasion to distinguish the shortest way round the universe *through us* from the shortest way round it. The latter may be considerably shorter. We borrow their half-turn space.[^compact]

Keep the periods $2\pi$ in $x$ and $y$. In place of the period in $z$ make the identification

$$
(x,y,z)\sim(-x,-y,z+H),\qquad H>0.
$$

Twice round gives a period $2H$. The positive direction of $y$ is reversed at the join. So is the sign of every sine in (1). The motion will do as it stands.

Put $b=2\pi/3$ and take our circles $x=\pm b$ in the plane $z=0$. From $(b,y,0)$ go a distance $b$ in the positive direction of $x$. Since $2b\equiv-b\pmod{2\pi}$ we arrive at ordinate $y$ on the other circle. Go instead a distance $H$ in either direction along $z$. We arrive at ordinate $-y$.

For an even number of half-turns the projection on $x$ gives a lower bound $b$ for the length. For an odd number the projection on $z$ gives $H$. Only the straight roads give equality.

If $H > b$ the nearest point gives us the comparison of §7. Three readings give us every relative sign.

If $H < b$ two marks once abreast remain so. The marks at $y$ and $-y$ come to $y+s$ and $-(y+s)$. The length $C$ of disagreement is constant. We may read it for ever without discovering whether there is a second term.

We have altered nothing in the neighbourhood of either circle.

Let $H=b$. At $y=0$ all three shortest journeys take us to the very same point. Increase $y$ a little. By one road the point of arrival advances and by the other two it recedes.

Let us require an isometry of the whole space. Bamler and Kleiner have shown that, under their hypotheses, a given isometry of the initial time-slices of two three-dimensional Ricci flows extends uniquely even through singularities.[^flow] Here the metric is flat and would remain unaltered. Our difficulty comes a little earlier. We have two isometries to give them,

$$
(x,y,z)\longmapsto(-x,y,-z),\qquad (x,y,z)\longmapsto(-x,-y,z).
$$

Both respect the identifications and preserve orientation. The first reverses every sign in (1). The second preserves the motion. It is by the second that we learn nothing about it.

Let us take all three roads. At each of the three speeds count the length of disagreement once by each road and give us only the sum. We receive

$$
L_0+2C,\qquad L_1+2C,\qquad L_2+2C.
$$

The two subtractions of §7 dispose of both superfluous journeys. We have precisely our old $l$ and $m$. We can write out $F$.

[^compact]: A way round is here a loop which cannot be contracted to a point. COMPACT Collaboration, [*Cosmic topology. Part I. Limits on orientable Euclidean manifolds from circle searches*](https://arxiv.org/pdf/2211.02603v4#page=9), Fig. 2 and [Appendix A.2](https://arxiv.org/pdf/2211.02603v4#page=16), pp. 15–16.

[^flow]: R. H. Bamler and B. Kleiner, [*Uniqueness and stability of Ricci flow through singularities*](https://arxiv.org/pdf/1709.04122v2#page=9), Theorem 1.3. See also the last sentence of the caption to [Fig. 8](https://arxiv.org/pdf/1709.04122v2#page=36), p. 36.

<!-- page break -->

## 9. The remaining sign

> *Reflection*
>
> “…an auxiliary variable that conveys one bit of information (or misinformation) about any numerical variable that takes on 0 as its value.”
>
> — W. Kahan, *Branch Cuts for Complex Elementary Functions*\
> *(or: Much Ado About Nothing’s Sign Bit)* (1987), [p. 167](https://grouper.ieee.org/groups/msc/ANSI_IEEE-Std-754-2019/background/kahan86branch.pdf#page=2).

It remains to prefix a sign to $F$. We know that both signs are wanted.

Let the positive sense of $y$ in our plane be given. Ask for an account of the motion of the first circle. We are told that by the first is meant the one which advances. This is an excellent definition. For the arc between any two of our speeds we can verify every figure in the account.

We had named the first circle before the motion was given. Did we mean the same one?

Indeed, if the advancing circle is $x=\eta\thinspace 2\pi/3$, then

$$
\eta\sigma_1=1,\qquad
\sigma_1\sigma_{2^k}=(-1)^k\epsilon_{2^k}.
$$

Give us the sign of any one coefficient and we can write down all the others and name the circle. Without it there are just two answers.

Replace $x$ by $-x$ and every $\sigma_n$ by $-\sigma_n$. Carry each colour with its circle. On each circle so followed the velocity, the ordinates of the two ends of the black and all comparisons of colours are unaltered, even if given at every date. The circle $x=0$ may be included. It has never stirred.

There is a slight obscurity about the word *we*. Where did we keep our designation of the first circle?

Put a mark on the first circle and allow a comparison of the mark with the motion. If the marked abscissa is $\mu\thinspace 2\pi/3$, the answer to the question whether we agree is the sign of $\mu\sigma_1$. Reflect the mark also. Both factors change sign. We have lost no means of agreeing.

Suppose the marked circle advances. I may have marked it beforehand and found on trial that it advanced. Or I may have waited for the motion and marked the advancing circle. In the latter case the assertion is a tautology. The mark may be in the same place in both experiments and the whole subsequent record the same to the last figure.[^cowles]

It is easy to suggest a second trial. Change all the signs of (1) and repeat the prescription for putting on the mark. By the first prescription the marked circle now recedes. By the second it still advances.

There is a small omission in these directions. Let the prescription depend solely on the two motions and on what has been carried along with them, and let it follow the circles when they are interchanged. Then necessarily

$$
\mu(-\sigma)=-\mu(\sigma),
$$

where we understand that everything supplied to the prescription goes into the interchange. To keep the mark at the same abscissa, as the first prescription requires, we must have $\mu(-\sigma)=\mu(\sigma)$.

We have changed all the signs a good many times in the course of the argument. The difficulty is to leave one alone.

[^cowles]: The Speaker informed Mr. Cowles that he could not then withdraw his vote and, when Mr. Cowles asked to change it, advised him to withdraw it. [*Congressional Record*, vol. 21, 29 January 1890, p. 949](https://www.govinfo.gov/content/pkg/GPO-CRECB-1890-pt1-v21/pdf/GPO-CRECB-1890-pt1-v21-56-2.pdf#page=4).

<!-- page break -->

## 10. The two additions

We can do without a first circle if we can keep two circles together.

Put beside (1) a second motion with all the signs reversed. For the moment we are given that the reversal was made at the same abscissae. Enter the displacements from speed $a$ to speed $a/2$ in two columns, one for each abscissa. We may put the advance of the first motion on the left.

| Motion | At one abscissa | At the other |
| --- | ---: | ---: |
| First | $+d$ | $-d$ |
| Second | $-d$ | $+d$ |

Add by columns. We have two zeros. Add diagonally. We have $2d$ and $-2d$. Either sum will tell us which addition was made, provided we examine it before adding it to the other.

We can make the trial with the colours of §7. Keep the partners together for the three readings. Compare the colour at $y$ on one circle with that at $b-y$ on its partner, keeping $b$ fixed. If the black begins at $y_0$ on the second circle, it begins at $b-y_0-\pi$ when read backwards. A displacement of $v$ therefore counts as $-v$, and the difference of the two beginnings changes by the *sum* of the displacements.

If the sum vanishes, the three lengths of disagreement are equal. They need not be zero.

Suppose that both circles advance. We have (7) again. The two steps $2d,2e$ together cover less than $\pi$, the distance between consecutive corners of the graph of $B$. On at least one step the graph is straight, of slope $2$ or $-2$. One of the changes of length is therefore $4d$ or $4e$ in absolute value. The same argument applies if both circles recede.

Choose any two of the three dates. Let $f$ be the arc described between them. Put the beginnings as far apart at the earlier date as either circle will travel. Give two advancing circles the difference $-f$. At the later date it will be $f$. Both lengths are $2f$, just as if the difference had remained $-f$ throughout.

Choose, for instance, the first and last dates. The three differences and the corresponding lengths are

$$
\begin{array}{ccc}
-(d+e)&d-e&d+e\cr
2(d+e)&2|d-e|&2(d+e).
\end{array}
$$

It is the middle reading which betrays the advance.

Two readings of $\pi$ would by themselves prove cancellation. The only differences which give this reading are $\pi/2$ and $-\pi/2$ modulo $2\pi$, and $0<2f<\pi$.

If our addition fails to give zero we obtain the whole series of relative signs, by Theorem 2. Compare $y$ with $b+y$ instead, and it is the cancelling pair which gives us this information.

What have we learnt by obtaining two zeros? If we were given the reversal, we have established that equal abscissae were paired, without naming either of them. Withdraw the assurance of the reversal. Two copies of the very same motion with unequal abscissae paired will do as well. Interchange the circles of the second copy, taking their colours with them, and every comparison survives.

Give us the reversal again. We know now who met. How were the meetings arranged? We may have joined the circles at equal abscissae before the signs were given. Or we may have tried the additions and kept the pairs which gave zero. We shall have secured precisely the same partners.

It is one thing to find a friend for $-2$ by addition. It is another to find, on adding, that its friend is $2$.

<!-- page break -->

## 11. Where shall we put the answer?

> *Confirmation*
>
> “Please, please, please don’t prove I’m right.”
>
> — Sabrina Carpenter, [*Please Please Please*](https://www.youtube.com/watch?v=Yl_thbk40A0) (2024).

Take a polynomial of (1). I wish to be told whether the number of its negative coefficients is odd. The sign of their product, with the positive coefficients included, will do.

I shall have the answer written on the last coefficient.

There is an ambiguity of some consequence in these directions. The last coefficient is to take part in the reckoning. We are prescribing the signs of a motion, and all the coefficients, including the last, take part in the motion.

Let $p$ be the product of the signs preceding the last, and $b$ the sign to be entered. Then $b=pb$. If $p=-1$ neither inscription is correct. If $p=1$ we may answer it either way and be right.

I shall have two copies of the answer.

Reserve the last two terms, call the product of the preceding signs $p$ as before, and put the same sign $b$ on both. Now $b=pb^2=p$. Every choice of the preceding signs admits just one answer. Change any one of them. In the complete polynomial we shall have changed three signs. With three copies we are in our first difficulty again.

### Can we read what we have written?

Give us the three lengths of §7. We know all the signs relatively. We can see whether the last two signs agree. Suppose they do. What should we gain by an assurance that the answer was right?

Take four terms. The two readings of the signs still possible before we use this assurance might be $(+,-,-,-)$ and $(-,+,+,+)$.

There are three minus signs in one reading and one in the other. Both products are negative. The two copies agree in either case. They say minus in the first and plus in the second. If we are assured of a correct inscription we can discard the second reading and name the advancing circle.

With five terms take $(+,-,+,-,-)$ and $(-,+,-,+,+)$.

Now we have three minus signs and two respectively. The copies say minus in the first case and plus in the second. Both inscriptions are right. We cannot name the circle.

Indeed, on changing every sign, the answer written changes sign. The product changes sign precisely when the number of terms is odd. With an even number the product can be read from the relative signs alone. With an odd number we can check the writing. If one inscription is wrong so is the other.

| Terms | Know product | Can test copies | Ways round if right |
| --- | --- | --- | --- |
| Even | Yes | No | One |
| Odd | No | Yes | Two |

In one case we know the answer and cannot say whether it has been given us. In the other we can say whether it has been given us and do not know what it is.

<!-- page break -->

## 11a. I Heard It On The Grapevine

> Ich hör es von den Weisen:\
> Ein Nagel bewahrt ein Eisen,\
> ein Eisen das Ross, ein Ross den Mann,\
> ein Mann die Burg, der kämpfen kann.\
> Eine Burg bezwingt das Land,\
> sodass es um Huld ringt.\
> Der Nagel ist wohl angewandt,\
> der Eisen, Ross, Mann, Burg und Land\
> zu solchen Ehren verholfen hat.\
> Daher steht sein Name so hoch.

If I told you how I translated this or gave you an English translation, would it help you understand what I mean by pausing to write this?

<!-- page break -->

## 12. The vacant place

Write 1 for a plus and 0 for a minus. The last two inscriptions of §11 are $10100$ and $01011$. Set three switches on a circle from the first three signs. We need the signs themselves for this. The lengths of §7 will not do.

Use the control rule of Sutherland’s *Micropipelines*.[^sutherland] If the two neighbours of a switch disagree, give it the value of its predecessor. Otherwise leave it alone. Count one actual alteration at a time. Where several are possible take any one and reckon afresh.

Call the places following the three switches A, C, B respectively. Put Alice between neighbours $01$, Dido between $10$, and leave the place between like neighbours vacant.

| Switches | Alice | Dido | Vacancy |
|:---:|:---:|:---:|:---:|
| 101 | C | A | B |
| 100 | B | A | C |
| 110 | B | C | A |
| 010 | A | C | B |
| 011 | A | B | C |
| 001 | C | B | A |
| 101 | C | A | B |

Each line obliges us to make the next. Alice and Dido go once round. The vacancy goes twice round the other way. At its first return the guests have exchanged places.

I can follow the vacancy for ever without knowing which of our two inscriptions we used.

Before moving, set the middle switch to 1. With $111$ we have finished. With $010$ we go on for ever. *Change* the middle switch instead and we are sure to have finished.

### Leaving

In an unfinished calculation Einstein had the density determine the expansion “apart from its sign”. In the next sentence he has matter leaving a volume.[^sign]

Put a clerk at the middle switch. The place on his right is inside. In $100$ let the left neighbour be the predecessor. In $001$ let it be the right. We obtain $110$ and $011$ respectively. The clerk writes $0,1$ in either case. Reflect the whole circuit about him and he will go on making identical entries indefinitely.

At each change a guest crosses from the predecessor’s side. The clerk can count every passage at his door. In the first case a guest entered. In the second a guest left. Give him one more entry at the first passage. Was the place just inside occupied immediately before it? With the wiring fixed he can now sign his whole account.

[^sign]: A. Einstein, [*Zum kosmologischen Problem*](https://arxiv.org/pdf/1402.0132#page=21), AEA 2-112, after (4), translated by C. O’Raifeartaigh and others, p. 21. Einstein had already chosen expansion. The corrected equations give zero density. See pp. 9–10.

[^sutherland]: I. E. Sutherland, [*Micropipelines*](https://web.stanford.edu/class/archive/ee/ee371/ee371.1066/handouts/sutherland_88.pdf#page=7), Comm. ACM **32** (1989), 720–738, Fig. 8 and the rule for Fig. 10, pp. 725–726. We use the rule for individual stages and make no assumption about their relative delays.

<!-- page break -->

## 13. Which end of the film?

Take any number $n\ge 3$ of switches. Write 1 for an occupied place and 0 for a vacancy. We have now two sorts of 1. A line of switches $0110$, for example, gives the line of places $1010$, including the place from the last switch back to the first.

A switch changes just when its predecessor differs from it and its successor agrees with it. Thus the whole business of a move, in the second notation, is to replace $10$ by $01$. Any such pair will do.

Open the line of places at one switch and forbid a move across the opening. Count an inversion for each 1 followed, anywhere to its right, by a 0. Each move removes one inversion. In the following film the last column counts changes of digit between neighbours, omitting the two ends as a pair.

| Places | Inversions | Changes |
|:---:|---:|---:|
| 1100 | 4 | 1 |
| 1010 | 3 | 3 |
| 0110 | 2 | 2 |
| 0101 | 1 | 3 |
| 0011 | 0 | 1 |

We have finished sorting. Run the film backwards and read each line from the other end. We have the very same five photographs.[^film]

### Close the line

At once we may go from $0011$ to $1010$. We have got back to the second photograph.

Put a clerk at each switch. Each begins with the place just following that switch, and counts inversions as before. Nobody forbids a move.

| Places | I | II | III | IV |
|:---:|---:|---:|---:|---:|
| 1100 | 4 | 2 | 0 | 2 |
| 1010 | 3 | 1 | 3 | 1 |
| 0110 | 2 | 4 | 2 | 0 |
| 0101 | 1 | 3 | 1 | 3 |
| 0011 | 0 | 2 | 4 | 2 |
| 1010 | 3 | 1 | 3 | 1 |

For $n-1$ clerks the alteration is an ordinary exchange. For the remaining clerk $0w1$ becomes $1w0$. We gain one inversion for the two ends and one for every letter of $w$, whatever it is.

By a majority of $n-1$ to one we are sorting at every move. The total number of inversions never alters.

[^film]: The ends and the direction of running are separate particulars. For the question of recognizing a preparation from a film see E. H. Feng and G. E. Crooks, [*The Length of Time’s Arrow*](https://arxiv.org/pdf/0809.0025#page=2), equations (1)–(4). Our count of inversions is an integer attached to a reading of the row. We give it no thermodynamic interpretation.

<!-- page break -->

## 14. The dissenting clerk

The clerk who has just gained $n-1$ inversions is stationed at the one switch which has changed. In $m$ moves, if $j$ passages have been made at his door, his account has altered by $nj-m$. If he counts the passages, two photographs of the row suffice to tell him how many moves were made all round the circle. His switch alone keeps the parity of $j$ if he knows how it was set.

**Theorem 4.** *On a ring with both occupations and vacancies a clock which goes one place on every move, in whatever order the moves are made, can have* $n$ *places if we read the occupations, and* $2n$ *if we read the switches. These are the greatest possible numbers in either case.*

We require a reading determined by the present arrangement, a fixed beginning and a fixed sense of reading. Fix the number $k$ of occupied places, $0 < k < n$. It must be even. Every such row will do, since we can set the first switch either way and reverse the setting whenever we pass a 1. We count downwards.

Let $I$ be a clerk’s number of inversions and $s$ the setting of the switch at which the clerk begins. Read

$$
I\pmod n,\qquad I+ns\pmod {2n}.\quad (9)
$$

An ordinary exchange reduces both by one. At the exceptional exchange the second sum increases by $n-1+n$ or by $n-1-n$. Either will do.

Here is the second reckoning for the film. We have taken $0100$ for the original switches.

| Places | I | II | III | IV |
|:---:|---:|---:|---:|---:|
| 1100 | 4 | 6 | 0 | 2 |
| 1010 | 3 | 5 | 7 | 1 |
| 0110 | 2 | 4 | 6 | 0 |
| 0101 | 1 | 3 | 5 | 7 |
| 0011 | 0 | 2 | 4 | 6 |
| 1010 | 7 | 1 | 3 | 5 |

Move the beginning one place on. Moving an initial 0 to the end adds $k$ inversions. Moving a 1 loses $n-k$, and just in this case the new initial switch is the complement of the old. The second clock gains $k$ places in either case. The clerks need never set their clocks together. We have allowed each to see the row.

### Could we have had a longer hand?

Arrange for one passage across each switch. At an occupied place the departure must precede the arrival, at a vacancy the arrival must precede the departure. These are all the requirements. They order neighbouring passages on a circle. Both senses occur, so there is no directed circuit. Take any passage with no outstanding predecessor and continue. Each exchange will find its 1 and its 0 ready for it.

In $n$ moves every occupation is restored and every switch has changed once. Repeat the order. In $2n$ moves the switches too are restored. The number of places of either clock must divide the length of the corresponding return. This proves the theorem.


<!-- page break -->

## 15. The two cuts

> *Bell*
>
> “I didn’t hear no bell!”
>
> — Randy Marsh, *South Park*, [“The Losing Edge,”](https://www.youtube.com/watch?v=VCBbxjwSboQ) S09E05 (2005).

There was a small liberty in the experiment in §12. We could set a switch to 1. Give us leave merely to join two ends.

Take two motions, each independently chosen from the last example of §11. We have the three lengths for each and the assurance that both reports are right. Each choice is still open. Set the switches from the first three signs in their given order. We shall see the occupations only.

Let both rings go as long as we please. Stop each at a return of its own vacancy to B. The number of returns of each may be prescribed and entered in the account. Cut both rings at B and join the end of each to the beginning of the other, keeping the sense of reading. Then release the switches.

**Theorem 5.** *The separate accounts, even if continued indefinitely on the separate rings, do not determine whether a single move is possible on the joined ring. One comparison suffices. In the case in which one move is possible there is always another.*

Suppose the vacancy has returned $j$ times. The first switch is as we set it for $j$ even, reversed for $j$ odd. At a cut we have either $101$ or $010$. The exposed ends of the same piece are alike. Compare one end of one piece with one of the other. Write $b=0$ for agreement and $b=1$ for disagreement. Both new places will read $b$.

| Pieces | Switches together | Occupations |
|:---:|:---:|:---:|
| 101 and 101 | 101101 | 110110 |
| 101 and 010 | 101010 | 111111 |

Complementing both pieces supplies the other two cases. Complementing either piece alone before the separate runs leaves the whole of both vacancy records unaltered. Indeed the rule for changing a switch commutes with complementation. At the join this alteration reverses $b$.

In the second line there is no vacancy. In the first there are four occupations and two vacancies. Every move preserves both numbers. Wherever the vacancies have got to there must be a 1 followed by a 0 somewhere on the circle.

Nor can we neglect any particular door. Let the clerk at the first switch read $110110$. He has six inversions. If we pass him over, we spend one. We can go on spending them, since a row with an inversion has a 1 immediately followed by a 0 somewhere between its ends. When we have spent the last, the only passage possible is at his door.

We can keep him waiting for six moves. We cannot keep him waiting for seven.

At the outset the comparison is the one we made in §10. For a common assignment of abscissae, like first signs make the two displacements at one abscissa add and unlike signs make them cancel. We could have found their relation by the three joint readings there. Each extra return of either vacancy reverses the relation once. Given the number of returns on each side, we may make the comparison before either journey or when both are over.

We have given no directions for recognizing the end of the motion by waiting. We can settle the question at the cuts, before making the join.

<!-- page break -->

## 16. The roads at the join

Let the post be given the setting at the instant of joining. From one switch to the next allow a letter one road for each distinct digit found at the two ends. Thus a vacant place gives one road and an occupied place two. Use this same setting for the whole account. The movement of the letters and the alteration of the switches are two different calculations.

We may go round the six houses. Or we may put the office at one of them and write out the road widths repeatedly to the right for ever. In the latter case we have made a street with an end. A letter may travel either way on any road.

Write $B$ for the symmetric matrix with the number of roads between two houses as the corresponding entry. A half-step is $B/4$ and a step is $T=(B/4)^2$. At most four roads leave a house. Use counting measure on the houses and call $1-\lVert T\rVert$ the gap. We take the whole space.[^road]

**Theorem 6.** *On the circle and on the street the gap in the first line of §15 is*

$$
\frac{15-\sqrt{33}}{32}.
$$

*In the second line it is zero.*

Begin one place before the first join. The widths in the first line are $2,1,2$ repeated. Put

$$
\lambda=\frac{1+\sqrt{33}}2,\qquad v=(4/\lambda,1,1,4/\lambda,1,1,\ldots).
$$

Then $Bv=\lambda v$ round the circle. At a house with two double roads we have $4=\lambda(4/\lambda)$, and at either neighbour $1+8/\lambda=\lambda$. On the street we lose one term at the office, so $Bv\le\lambda v$. In the second line take $v$ constant and $\lambda=4$.

For a finitely supported $u$, Cauchy’s inequality gives

$$
|(Bu)_i|^2\le (Bv)_i\sum_j B_{ij}|u_j|^2/v_j .
$$

Sum and use symmetry and the same bound once more. Thus $\lVert B\rVert\le\lambda$. On the street truncate $v$ after $m$ periods. The error in the eigenvector equation has bounded norm, being confined to the ends, while the norm of the truncated vector tends to infinity. Hence on either road $\lVert B\rVert=\lambda$. By symmetry the norm of $B^2$ is the square of this number. Division by 16 proves the theorem.

[^road]: The convention of [*The Road That Reports*](https://github.com/Protonk/underhand/blob/ea88601050862f68efe8dd3471f743a9293a657c/clients/street/the-road-that-reports.md#3-the-length-of-an-uninterrupted-run), §§2–4. The gap is a bound for this particular walk. No fixed vector has been removed.

<!-- page break -->

## 17. The account at the office

> *Remainder*
>
> “Dramas so singular in theme and temper cannot be strictly called comedies or tragedies.”
>
> — Frederick S. Boas, “The Problem-Plays” in *Shakspere and His Predecessors* (1896), [p. 345](https://books.google.com/books?id=YkMxAAAAMAAJ&pg=PA345).

We need not go far to tell the streets apart. Send a copy of a letter along every road out of each house, beginning with one letter at the office. Include copies which have been home before. In four moves we may go one house out and home twice, or two houses out and home once. With first widths $w_1,w_2$ the number home is

$$
w_1^4+w_1^2w_2^2.
$$

We get twenty letters on the first street and thirty-two on the second.

Let Dido keep a different account. As in §11 we are to find the parity of a number and to include the two copies of the answer in the count. Here a double road counts one and a single road zero.

Leave out two widths after the first five and two after every subsequent four. Ask Dido to supply them. Each is to report the parity of the number of doubles from the office up to and including the pair itself.

Dido gets one receipt for each group of five or four supplied widths, before she fills the two gaps following it. Send a letter straight through the group and straight home, taking all choices of road independently. A group containing $h$ doubles gives $4^h$ letters back. Give her the remainder on division by five. She gets 1 for even $h$ and 4 for odd. In the former case keep the old answer, in the latter reverse it. Begin with zero. Two copies add nothing to the parity. Thus every pair can be laid in just one way.

Here are the actual streets, written as zeros and ones. The column on the right repeats. Parentheses enclose the places left out for Dido.

| | Beginning | Each succeeding group |
|---|:---:|:---:|
| First | $10110(11)$ | $0110(11)$ |
| Second | $11111(11)$ | $1111(11)$ |

Every width she supplies is the width we took out. Give us every receipt she will ever get. They are $4,1,1,1,\ldots$ in either case. Give us also every answer she will ever write. They are all affirmative.

We can reverse the verdict about the gap without altering any of them. Before joining, let the vacancy on just one ring go once more round. The extra turn would show in an account of the moves. To keep that too, start one ring with the other correct inscription of §11 instead. In either case we have altered a pair of places on the circle. In writing out the street we repeat the alteration indefinitely.

We had supposed ourselves a bit short of knowing which way the machine went. We were a bit short of knowing whether, on putting the two machines together, there would be another move.
