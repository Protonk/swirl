# One Bit Is All You Need, And You Ain't Got It

*Working draft · 17 December 2026*

**Abstract.** Colour half of each of two circles black, beginning where you please on either. In a certain motion of the circles three measurements of the extent to which the colours disagree determine the signs of a Fourier series to within a simultaneous change of sign. With two measurements even the sign of the second coefficient relative to the first may be in doubt. We find the cost, in figures, of dispensing with a common zero.

> How long can the motion which we observe have been going on?

## 1. The age of a motion

In the particular case which we shall discuss we can answer this question exactly if we know the velocity everywhere at one instant. We may be quite unable to give any upper bound if we know it at a million places at every subsequent instant. A good deal depends upon the selection of the million.

Take periods $2\pi$ in $x,y,z$, viscosity unity, and velocity $(0,u,0)$, where

$$
u(x,t)=\sum_{n=1,2,4,\ldots}\sigma_n 2^{-n} e^{-n^2(t+T)}\sin nx,
\qquad \sigma_n=\pm1,\quad T>0.                         \tag{1}
$$

Here and below $n$ runs through the powers of 2, beginning with 1. The pressure is constant and there is no impressed force. The divergence and the term $u\thinspace \partial u/\partial y$ vanish, and the Navier–Stokes equations reduce to $u_t=u_{xx}$.[^ns] We confine ourselves throughout to shears of this kind.

At $t=-T$ the series and all its derivatives converge absolutely, since any fixed power of $n$ may be inserted in $\sum 2^{-n}$. At $t=-T-h$, where $h>0$, the moduli of the Fourier coefficients would have to be $2^{-n}e^{hn^2}$, by the differential equation for each coefficient. They do not even tend to zero. Thus the greatest possible age of the motion at $t=0$ is $T$. There is nothing singular about the velocity at its earliest date.

Stop the series at any term. The resulting motion can have been going on for ever. Yet the polynomials so obtained converge to (1), with every assigned number of derivatives, uniformly for $t\geq -T$.

If the coefficient of $\sin x$ at the present instant is $A$, then $T=-\log(2|A|)$. The first coefficient tells us exactly where the limit is, if there is one. We may require the whole series to discover whether there is one.

Take the velocities at the abscissae $2\pi j/2^d$, $0\leq j<2^d$, where $d\geq1$.[^landfall] For $n=2^{d-1}$ we have $nx=\pi j$. Each succeeding frequency doubles this multiple of $\pi$. All these terms vanish. Moreover $\dot x=0$. No amount of following the motion will improve our selection.

With $d=20$ we have rather more than our million. The first nineteen terms give the entire subsequent record at all of them, without an error in a single figure.

[^ns]: C. L. Fefferman, [*Existence and Smoothness of the Navier–Stokes Equation*](https://www.claymath.org/library/monographs/MPPc.pdf#page=64), p. 57, equations (1) and (2).

[^landfall]: Adam, [*Landfall*](https://adampunk.com/documents/landfall.pdf#page=4), §§1, 3, in particular the choice of the left end of an interval as its mantissa, p. 5. We owe (1) and the observation about the dyadic points to a communication from Adam Hyland and a collaborating agent.

<!-- page break -->

## 2. Two circles

There is a certain extravagance in doubling the number of places at which we take the velocity, as we see on passing from $d$ to $d+1$. The midpoints of the old intervals give, for the first term which had escaped observation,

$$
\sin\left(2^{d-1}\frac{(2j+1)\pi}{2^d}\right)=(-1)^j.
$$

All the later terms still vanish. Subtract the terms already known from the velocities at the new points, taken at one instant. We obtain the new coefficient at every point, alternately with its proper sign and the sign reversed. The mean of the answers is zero. It suffices to know whether $j$ is odd or even to make them all agree.

It is much simpler to divide the circle into three parts, and to do it once.

In a plane $z=\mathrm{constant}$ take the two circles $x=\eta\thinspace 2\pi/3$, where $\eta=\pm1$ and $y$ runs from $0$ to $2\pi$. Since $2^k\equiv(-1)^k\pmod 3$, we have, on writing $c=\sqrt3/2$ and $q=e^{-(t+T)}$,

$$
u=\eta\sigma_1 F(q),\qquad
F(q)=c\sum_{n=1,2,4,\ldots}\epsilon_n 2^{-n}q^{n^2},
\qquad \epsilon_{2^k}=(-1)^k\sigma_1\sigma_{2^k}.       \tag{2}
$$

In particular $\epsilon_1=1$. We admit also every finite initial sum containing the first term. There are no omissions before the last term. We use only $0<q\leq1$, even for a polynomial.

The sum of the weights $2^{-n}$ after the first is less than $1/3$, as we see by including 2 and all the multiples of 4. Hence $F(q)>cq/6>q/8$. The two circles turn equally and in opposite senses. Neither reverses. When their common speed is at most $1/32$ we must have $q<1/4$. For $0<q\leq1/4$ both $F'(q)$ and $F(q)/q$ lie between

$$
\frac{15c}{32}\quad\text{and}\quad\frac{17c}{32}.       \tag{3}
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
\frac14 M < \epsilon_N\lbrace D(P)-D(F)\rbrace<2M.                         \tag{4}
$$

Add to the first term a second which increases the speed at every date. The journey is shortened. If we correct the integrand alone we get the wrong sign. We have prescribed the speeds at the ends of the journey and must correct the limits also.

Write $H=F-P$ and let $F(S)=a$, $F(R)=a/2$. Then

$$
D(P)-D(F)=
\int_S^s F(q)\thinspace \frac{dq}{q}
-\int_R^r F(q)\thinspace \frac{dq}{q}
-\int_r^s H(q)\thinspace \frac{dq}{q}.                                \tag{5}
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
b_N=N^2\log_2(1/s)+N+O(1),                                  \tag{6}
$$

where the constant is absolute. All the quantities required to price the next sign are known *before the sign is known*.

[^figures]: One may bisect the interval [0, ¼] 320 times for each root, comparing squares to remove the square root of 3. Bound each power in the formula of §3 by its two end values, retaining the common factor *c* until after subtraction. The entries are rounded to seven significant figures.

<!-- page break -->

## 5. What date have we found?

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

Colour half of each circle black and the remainder white. Begin each black semicircle where you please. Let the colours be carried round without spreading. This is an addition to the problem. They have no effect upon (1).

At the three prescribed speeds $a,a/2,a/4$ take the total lengths $L_0,L_1,L_2$ on which the colours disagree. Compare equal ordinates. We may displace the origin on either circle by any amount, provided we keep the displacement and the common sense of reckoning throughout. We keep no account of where the black begins or which circle is which.

**Theorem 2.** *These three lengths determine everything determined by* $D_a$. *The first two do not.*

Write $d=D_a$, $e=D_{a/2}$. For the calculation let $\theta$ be the difference at speed $a$ of the ordinates at which the black begins, taking the advancing circle first. The length of disagreement is

$$
B(\theta)=2\min_{j\in\mathbb Z}|\theta-2\pi j|.
$$

For a displacement of less than half a turn we get two strips of disagreement, one at either end. The advancing circle gains $2d$ on the other, then $2e$. Our readings are

$$
B(\theta),\qquad B(\theta+2d),\qquad B(\theta+2d+2e).           \tag{7}
$$

Take two different values $d,d'$ and start both experiments at $\theta=-(d+d')$. The second arguments are $d-d'$ and $d'-d$. The first two readings agree. We may take the second terms of (2) of opposite signs.

Put

$$
l=\tfrac14|L_1-L_0|,\qquad m=\tfrac14|L_2-L_1|.
$$

Between consecutive multiples of $\pi$ the graph of $B$ is straight, with slope $2$ or $-2$. Since $2(d+e)<\pi$, we have

$$
l\le d,\qquad m\le e,\qquad
\text{at least one equality}.                                  \tag{8}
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

## 9. The remaining sign

We have allowed ourselves exact halves, three exact speeds, the comparison of colours at equal ordinates and the addition of lengths. In particular the comparison must be the same comparison each time. If we could move one origin afresh on each occasion we could make all three readings zero, whatever the series.

Let the positive sense of $y$ be given. Ask for an account of the motion of the first circle. We are told that by the first is meant the one which advances. This is an excellent definition. For the arc between any two of our speeds we can verify every figure in the account.

We had called one of the circles the first before the motion was given. We wanted to know whether we meant the same one.

Indeed, if the advancing circle is $x=\eta\thinspace 2\pi/3$, then

$$
\eta\sigma_1=1,\qquad
\sigma_1\sigma_{2^k}=(-1)^k\epsilon_{2^k}.
$$

Give us the sign of any one coefficient and we can write down all the others and name the circle. For the signs and the assignment of the circles there are just two answers without it. Make the change

$$
x\longmapsto-x,\qquad \sigma_n\longmapsto-\sigma_n
\quad\hbox{for every }n.
$$

Carry each colour with its circle. On each circle so followed the velocity, the ordinates of the two ends of the black and all comparisons of colours are unaltered, even if given at every date. The circle $x=0$ may be included. It has never stirred.

There is a slight obscurity about the word *we*. Where did we keep our designation of the first circle?

Put a mark on the first circle and allow a comparison of the mark with the motion. If the marked abscissa is $\mu\thinspace 2\pi/3$, the answer to the question whether we agree is the sign of $\mu\sigma_1$. Reflect the mark also. Both factors change sign. We have lost no means of agreeing.

Suppose the marked circle advances. I may have marked a particular circle beforehand and found on trial that it advanced. Or I may have waited for the motion and marked the advancing circle. In the latter case the assertion that the marked circle advances is a tautology. The mark itself can be placed alike in the two experiments, and the whole subsequent record, down to the last figure, will be the same.[^cowles]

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

Take a polynomial of (1). I wish to be told whether the number of its negative coefficients is odd. The sign of their product, with the positive coefficients included, will do.

I shall have the answer written on the last coefficient.

There is an ambiguity of some consequence in these directions. The last coefficient is to take part in the reckoning. We are prescribing the signs of a motion, and all the coefficients, including the last, take part in the motion.

Let $p$ be the product of the signs preceding the last, and $b$ the sign to be entered. Then $b=pb$. If $p=-1$ neither inscription is correct. If $p=1$ we may answer it either way and be right.

I shall have two copies of the answer.

Reserve the last two terms, call the product of the preceding signs $p$ as before, and put the same sign $b$ on both. Now $b=pb^2=p$. Every choice of the preceding signs admits just one answer. Change any one of them. In the complete polynomial we shall have changed three signs. With three copies we are in our first difficulty again.

### Can we read what we have written?

Give us the three lengths of §7. We know all the signs relatively. We can see whether the last two signs agree. Suppose they do. What should we gain by an assurance that the answer was right?

Take four terms. The two readings of the signs still possible before we use this assurance might be

$$
(+,-,-,-),\qquad (-,+,+,+).
$$

There are three minus signs in one line and one in the other. Both products are negative. The two copies agree in either case. They say minus in the first and plus in the second. If we are assured of a correct inscription we can discard the second reading and name the advancing circle.

With five terms take

$$
(+,-,+,-,-),\qquad (-,+,-,+,+).
$$

Now we have three minus signs and two respectively. The copies say minus in the first case and plus in the second. Both inscriptions are right. We cannot name the circle.

Indeed, on changing every sign, the answer written changes sign. The product changes sign precisely when the number of terms is odd. With an even number the product can be read from the relative signs alone. With an odd number we can check the writing. If one inscription is wrong so is the other.

| Terms | Product known | Can check copies for truth | Directions if right |
| --- | --- | --- | --- |
| Even | Yes | No | One |
| Odd | No | Yes | Two |

In one case we know the answer and cannot say whether it has been given us. In the other we can say whether it has been given us and do not know what it is.
