# The Middle Payment

**Abstract.** Dido measures the peeling rate at the ends of a unit interval and its integral over the interval. Given a description of two admissible ray maps, can she decide whether her three exact readings force exponential transport? The answer can be undecidable even for increasing analytic maps with uniformly computable derivatives. An upper bound on one more integral still pays for a uniform approximation.

> If the observation is over, what can we still be waiting for?

On a ray labelled $u$ at its arrival, write $p(u)$ for its other label. Take $0\le u\le1$, $p(0)=0$, $p'(0)=1$ and $p'>0$. Put

$$
g(u)=-\log p'(u),\qquad \kappa(u)=g'(u)=-\frac{p''(u)}{p'(u)}.
$$

The payment on a piece is the change in $g$. Give Dido a meter that returns the two endpoint rates and the total payment. Her slip says

$$
\left(\kappa(0),\kappa(1),\int_0^1\kappa(u)\,du\right)=(1,1,1).
$$

The constant rate 1 gives $p_*(u)=1-e^{-u}$. It pays half on each half. Let Alice keep the slip and move the middle payment.

## Two receipts for one interval

Take $b(u)=u^2(1-u)^2$. For $0\le a\le 1/4$ set

$$
g_a(u)=u+a b(u),\qquad p_a(u)=\int_0^u e^{-g_a(s)}\,ds.
$$

Both $b$ and $b'$ vanish at 0 and 1. The map $p_a$ is analytic and its derivative is positive. Its rate is $1+a b'(u)$. Every value of $a$ gives the issued slip. Since $b(1/2)=1/16$, the two payments are

$$
\frac12+\frac a{16},\qquad \frac12-\frac a{16}.
$$

Only $a=0$ gives a constant rate. One extra exact comparison at the middle would settle the matter. What does it cost to give the meter that comparison?

Give the maker an ordinary program number $e$. If program $e$ on input $e$ first halts at step $t$, set $a_e=2^{-(t+2)}$. If it runs forever set $a_e=0$. Asked for error at most $2^{-N}$, run the program for $N$ steps. If it has stopped, issue the prescribed value. Otherwise issue zero. A later halt could change that answer by less than the allowance.

The same maker can supply certified approximations to $p_{a_e}$ and its derivatives. For example, replacing $a_e$ by the approximation changes $p'$ by at most $2^{-N}/16$ since $b\le1/16$ and the exponential on the negative half-line has derivative at most one. Integrating over a length at most one costs no further factor. With a rational coefficient, integrate the exponential series term by term. Since $0\le g_a<2$, the remainder after degree $k$ is bounded by $2^{k+1}/(k+1)!$. Higher derivatives use polynomials and the same exponential.

<!-- page break -->

## Did the record settle it?

Hand Dido the slip and descriptions of just two permitted maps, $p_*$ and $p_{a_e}$. The question is whether **every** map still possible has constant peeling. If the program never stops, the two descriptions name the same map. If it stops, a second map with unequal payments fits the slip. Thus a uniform classification would decide nonhalting.

For completeness, a decider for nonhalting would let us write a program that on input $i$ stops if $i(i)$ runs forever and otherwise loops. Run it on its own number. Either reply contradicts the rule.

The admissible family is part of the input. If all $a$ in the original interval are always allowed, Dido can reject uniqueness immediately. And the last physical observation is always at $u=1$. It is the precision requested of a *description* that has no prescribed last place.

## What will a small reading buy?

Give Dido a bound on the additional payment

$$
V=\int_0^1(\kappa(u)-1)^2\,du.
$$

In this family $b'(u)=2u(1-u)(1-2u)$. Squaring and integrating gives $V=2a^2/105$. An exact zero test for this value has the same difficulty as the exact middle comparison. A promised gap helps. If either $V=0$ or $V\ge\epsilon$ for a known positive rational $\epsilon$, compute to error less than $\epsilon/3$ and compare with $\epsilon/2$.

There is a better use for the total on the old slip. Since $\kappa-1$ integrates to zero, subtract $u$ from the indicator of the first piece without changing the payment error. Cauchy–Schwarz gives

$$
|g(u)-u|
=\left|\int_0^1\big(\mathbf 1_{[0,u]}(s)-u\big)(\kappa(s)-1)\,ds\right|
\le\sqrt{u(1-u)V}.
$$

The squared length of the centred indicator is $u(1-u)^2+(1-u)u^2=u(1-u)$. So a certified upper bound $V\le B$ gives, on the whole interval,

$$
 e^{-\sqrt B/2}\le\frac{p'(u)}{e^{-u}}\le e^{\sqrt B/2}.
$$

Dido can give a uniform guarantee while the exact comparison waits.

## Sources

C. Barceló, S. Liberati, S. Sonego and M. Visser, [*Minimal conditions for the existence of a Hawking-like flux*](https://arxiv.org/pdf/1011.5593v1#page=2), equations (1)–(2) and the exponential approximation on p. 2. Their physical argument uses approximate peeling and an adiabaticity condition. We impose no collapse equations on our test family. The undecidability concerns the supplied descriptions.

For an exchange of payments on a multiplication walk compare [Landfall, *There and Back Again*, §10.3](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md#L424-L470).
