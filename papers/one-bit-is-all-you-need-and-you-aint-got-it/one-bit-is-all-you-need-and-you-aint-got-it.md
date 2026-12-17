# One Bit Is All You Need, And You Ain't Got It

*Working draft*

**Abstract.** A particle of a viscous liquid is known to be on one of two lines. The distance which it describes while its speed falls from $1/32$ to $1/64$ determines, in the example considered here, all the signs of a Fourier series to within a simultaneous change of sign. We find how many figures of the distance are required.

> How long can the motion which we observe have been going on?

## 1. The age of a motion

In the particular case which we shall discuss we can answer this question exactly if we know the velocity of every particle at one instant. We may be quite unable to give any upper bound if we know the velocities of a million particles at every subsequent instant. A good deal depends upon the selection of the million.

Take periods $2\pi$ in $x,y,z$, viscosity unity, and velocity $(0,u,0)$, where

$$
u(x,t)=\sum_{n=1,2,4,\ldots}\sigma_n 2^{-n} e^{-n^2(t+T)}\sin nx,
\qquad \sigma_n=\pm1,\quad T>0.                         \tag{1}
$$

Here and below $n$ runs through the powers of 2, beginning with 1. The pressure is constant and there is no impressed force. The divergence and the term $u\,\partial u/\partial y$ vanish, and the Navier–Stokes equations reduce to $u_t=u_{xx}$.[^ns] We confine ourselves throughout to shears of this kind.

At $t=-T$ the series and all its derivatives converge absolutely, since any fixed power of $n$ may be inserted in $\sum 2^{-n}$. At $t=-T-h$, where $h>0$, the moduli of the Fourier coefficients would have to be $2^{-n}e^{hn^2}$, by the differential equation for each coefficient. They do not even tend to zero. Thus the greatest possible age of the motion at $t=0$ is $T$. There is nothing singular about the velocity at its earliest date.

Stop the series at any term. The resulting motion can have been going on for ever. Yet the polynomials so obtained converge to (1), with every assigned number of derivatives, uniformly for $t\geq -T$.

If the coefficient of $\sin x$ at the present instant is $A$, then $T=-\log(2|A|)$. The first coefficient tells us exactly where the limit is, if there is one. We may require the whole series to discover whether there is one.

Put a particle at each of the abscissae $2\pi j/2^d$, $0\leq j<2^d$, where $d\geq1$.[^landfall] Every term from $n=2^{d-1}$ onwards vanishes at every one of these points, since $nx$ is a multiple of $\pi$. Moreover $\dot x=0$. The particles will never correct the defect in our selection.

With $d=20$ we have rather more than our million. The first nineteen terms give the entire subsequent history of every one of them, without an error in a single figure.

[^ns]: C. L. Fefferman, [*Existence and Smoothness of the Navier–Stokes Equation*](https://www.claymath.org/library/monographs/MPPc.pdf#page=64), p. 57, equations (1) and (2).

[^landfall]: Adam, [*Landfall*](https://adampunk.com/documents/landfall.pdf#page=4), §§1, 3, in particular the choice of the left end of an interval as its mantissa, p. 5. We owe (1) and the observation about the dyadic points to a communication from Adam Hyland and a collaborating agent.

<!-- page break -->

## 2. The choice of a particle

There is a certain extravagance in doubling the number of observers on each occasion. The midpoints of the old intervals give, for the first term which had escaped observation,

$$
\sin\left(2^{d-1}\frac{(2j+1)\pi}{2^d}\right)=(-1)^j.
$$

All the later terms still vanish. Subtract the terms already known from the velocities at the new points, taken at one instant. We obtain the new coefficient at every point, alternately with its proper sign and the sign reversed. The mean of the answers is zero. It suffices to know whether $j$ is odd or even to make them all agree.

It is much simpler to divide the circle into three parts, and to do it once.

In a plane $z=\mathrm{constant}$ follow a particle on one of the two lines $x=\eta\,2\pi/3$, where $\eta=\pm1$, and suppose that we have forgotten which. Since $2^k\equiv(-1)^k\pmod 3$, we have, on writing $c=\sqrt3/2$ and $q=e^{-(t+T)}$,

$$
u=\eta\sigma_1 F(q),\qquad
F(q)=c\sum_{n=1,2,4,\ldots}\epsilon_n 2^{-n}q^{n^2},
\qquad \epsilon_{2^k}=(-1)^k\sigma_1\sigma_{2^k}.       \tag{2}
$$

In particular $\epsilon_1=1$. We admit also every finite initial sum containing the first term. There are no omissions before the last term. In either case we make the observation on the part of the motion for which $0<q\leq1$.

The sum of the weights $2^{-n}$ after the first is less than $1/3$, as we see by including 2 and all the multiples of 4. Hence $F(q)>cq/6>q/8$. The particle never reverses its motion. When its speed is at most $1/32$ we must have $q<1/4$. For $0<q\leq1/4$ both $F'(q)$ and $F(q)/q$ lie between

$$
\frac{15c}{32}\quad\text{and}\quad\frac{17c}{32}.       \tag{3}
$$

Indeed $n^2q^{n^2-1}\leq1/16$ for $n\geq2$, and the sum of the weights after the first is less than $1/2$. The same bounds apply to every partial sum.

Let $0<a\leq 1/32$. The particle passes once through each of the speeds $a$ and $a/2$. We keep the sign of its velocity and the distance $D$ travelled between these two occasions. We keep neither date. The units are the same in all the comparisons. In particular the unit of time is that in which the first term falls to $1/e$ of its initial value.

**Theorem.** *The distance alone determines all the $\epsilon_n$, including the place, if any, at which the series stops.*

There is a difficulty about the measurement of $D$ which we shall consider in §6. It will be as well to see first what can be done with it.

<!-- page break -->

## 3. The first neglected term

Suppose that the terms preceding $N=2^k$, $k\geq1$, have been found, and let their sum in (2) be $P$. Calculate the distance on the supposition that $P$ is the whole series. If $P(s)=a$ and $P(r)=a/2$, then, since $dq/dt=-q$, this distance is

$$
D(P)=\int_r^s P(q)\,\frac{dq}{q}
=c\sum_{n<N}\frac{\epsilon_n}{n^2 2^n}(s^{n^2}-r^{n^2}).
$$

The two roots $r,s$ are uniquely determined in $(0,1/4)$, and are algebraic if $a$ is rational. Write $p=N^2$ and $M=c\,2^{-N}s^p$. Thus $M$ is the modulus of the first neglected term at the calculated beginning of the journey. We shall prove that, if there is a further term,

$$
\frac14 M < \epsilon_N\{D(P)-D(F)\}<2M.                         \tag{4}
$$

The obvious procedure of correcting the integrand would give us the wrong sign. We have prescribed the speeds at the ends of the journey. We must correct the limits of integration also.

Write $H=F-P$ and let $F(S)=a$, $F(R)=a/2$. Then

$$
D(P)-D(F)=
\int_S^s F(q)\,\frac{dq}{q}
-\int_R^r F(q)\,\frac{dq}{q}
-\int_r^s H(q)\,\frac{dq}{q}.                                \tag{5}
$$

The first integral is the important one. By the mean value theorem it is

$$
\frac{F(\xi)}{\xi F'(\xi)}\{F(s)-F(S)\}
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

If $D=D(P)$, the series ends with $P$. Otherwise (4) gives the sign of the next term, and we repeat the calculation with the enlarged polynomial and the old value of $D$. This proves the theorem.

For the first approximation $P=cq/2$ and $D(P)=a/2$. As $\epsilon_2=-\sigma_1\sigma_2$, we have, on taking $a=1/32$, a particularly simple result. The first two coefficients of (1) have like signs if the particle travels *farther* than $1/64$, and unlike signs if it travels *less*. In case of equality there is no second term.

Here is a numerical example. We have taken the four signs of (1) to be $+,+,-,+$, and stopped at 8. The distance travelled is $.015629132819847416\ldots$. The errors of the successive calculations of it are as follows.[^figures]

| Last frequency retained in $P$ | $D-D(P)$ |
| ---: | ---: |
| 1 | $+4.132820\times 10^{-6}$ |
| 2 | $+2.757616\times 10^{-20}$ |
| 4 | $+2.899266\times 10^{-76}$ |
| 8 | $0$ |

It is the same journey in all four lines. A second journey, undertaken when the first calculation had been completed, might be a very poor substitute for it.

### The number of figures

There is some interest in estimating the error which we may allow in $D$. The polynomial $P$ is now given. We are to distinguish the two signs and the absence of a further term, for every continuation of $P$. Suppose that the error in the reported distance may be anything between $-2^{-b}$ and $2^{-b}$. The calculations with $P$ may be made as accurately as we please. We charge here only for the accuracy of the distance. The two speeds at which the observation begins and ends are prescribed exactly.

An error less than $M/8$ will do. If the reported distance differs from $D(P)$ by less than $M/8$ we stop. Otherwise the sign of the difference settles the question. An error of $M$ will not do. The mean of the distances for $P$ and for $P$ with one more term is an admissible report for either.

Thus the least number $b_N$ of binary places sufficient for the decision is

$$
b_N=N^2\log_2(1/s)+N+O(1),                                  \tag{6}
$$

where the constant is absolute. All the quantities required to price the next sign are known *before the sign is known*.

[^figures]: One may bisect $[0,1/4]$ 320 times for each root, comparing squares to remove $\sqrt3$. Bound each power in the formula of §3 by its two end values, retaining the common factor $c$ until after subtraction. The entries are rounded to seven significant figures.

<!-- page break -->

## 5. What date have we found?

Suppose that the series is infinite, and let $\tau$ be the age of the motion, reckoned from its earliest possible date, when the particle has speed $a$. Thus $S=e^{-\tau}$. By (3) and the estimate for $H(s)$,

$$
|s-S|\leq\frac{32}{15c}|H(s)|=O(2^{-N}4^{-N^2}).
$$

For fixed $a$ both $s$ and $S$ are bounded away from zero, so that $N^2\log(s/S)$ tends to zero. We may replace $s$ by $S$ in (6), and obtain

$$
b_N=\frac{\tau}{\log 2}N^2+N+O(1).
$$

Thus the age, measured in the time the first term takes to halve, is the coefficient of $N^2$ in an estimate of the number of figures required in a measurement of length.

Suppose, for example, that we lose the record of the journey and make the measurement afresh, beginning where we left off. The charge for the same sign is increased by $N^2\log_2(s/r)+O(1)$ binary places, by (6) applied to the two journeys. We have $s/r>5/3$.

There is a qualification of some importance. Give us the distance to any assigned positive tolerance. We can stop the infinite series so late that the alteration in the distance is less than this tolerance. The direction of motion is unaltered. The new motion has no earliest date. The two prescribed speeds are the same in both experiments.

There is no contradiction between this fact and our test for the last term. If there *is* a last term we can, by successive improvements of the reading, establish the fact. If there is none, we can establish the presence of as many terms as we please.

## 6. A question about the observer

We have supposed that the particle can tell how far it has gone. It would be a little hasty to allow it to make a mark in the liquid and suppose the mark would wait for it. Any two particles on its line preserve their distance exactly.

There is a rather tempting way of dispensing with the fixed mark. Put a second particle on the other of our two lines. Their velocities are equal and opposite at every instant. Each can recognise both occasions independently by its own speed. The change in the difference of their ordinates, taken absolutely, is $2D$. There is no ambiguity about turns. By (3), $D<17c/128$, so that the least absolute residue of the change modulo $2\pi$ will serve.

Here we should like to stop for a moment. We can make the two particles agree, without communication, upon the instants at which a comparison is to be made. What entitles either of them to make the comparison? They remain on different lines for the whole of the motion.

We shall leave this question here, and allow the comparison of ordinates.

<!-- page break -->

## 7. The remaining sign

Let the positive direction of the $y$-axis be given. Denote the sign of the observed velocity by $h$. What we have found is

$$
h=\eta\sigma_1,\qquad
\sigma_1\sigma_{2^k}=(-1)^k\epsilon_{2^k}.
$$

If we are told which line the particle occupies, we can write down the signs of the whole series. If we are told the sign of any one coefficient, we can name the line and write down all the other signs.

It might be supposed that our difficulty in the absence of either piece of information arose from our having kept so little of the observation. Let us give the observer the whole history of the velocities of both particles, distinguishing the particles by name. We may add the dates, all the ordinates, and the position of a third particle on the line $x=0$.

Make the change

$$
x\longmapsto -x,\qquad \sigma_n\longmapsto-\sigma_n
\quad\hbox{for every }n.
$$

Keep each name with its particle. The velocity of each named particle at every date is precisely what it was before, for the two changes of sign cancel in each term of (1). The ordinates may be taken to be the same throughout. The third particle has not moved.

There are just two answers to the question of the signs and the assignment of the lines. Our calculation excludes any more, and the reflection supplies both.

It is interesting to compare the first two terms. The observation that our particle has gone farther than $1/64$ while its speed fell from $1/32$ to $1/64$ disposes of two of the four possible pairs. No improvement in the measurement and no prolongation of the observation will distinguish $(+,+)$ on one assignment of the lines from $(-,-)$ on the other, with all the later signs reversed as well.

Our observer can, of course, distinguish the two lines perfectly well. Let her call the one on which the motion is positive the first. She can send us a perfectly unambiguous account of every observation made on the first line, and we can verify every figure in it.

We had called one of the lines the first before the motion was given. We wanted to know whether she meant ours.
