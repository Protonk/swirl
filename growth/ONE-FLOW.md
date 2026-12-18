# The same mean date

Two machines print the following values as their three jobs come in.

| First job | Second job | Third job | After one | After two | After three |
|---|---|---|---:|---:|---:|
| (2) | (2) | (2) | 1/2 | 3/8 | 13/32 |
| (2) | (1,1) | (2) | 1/2 | 3/8 | 11/32 |

Give the second machine two shutters. Open both at precisely the same three dates. Give them the same mean date. We can have it print the first row, down to the last bit.

[Two doors, one clock](RETURNS.md#what-returns) gives the arithmetic. There we made a fresh flow at every join. Here we prepare **one unforced flow** for a finite list of jobs agreed on beforehand. Every prefix has its own pair of readings. We can leave the shutters open over a common interval without being told the instant at which to read the answer.

## One preparation

A job stands for the action $v_i+d_i z$ on the next value $z$. A step of size $a$ acts by $(2-z)/2^a$. Compose steps in the order written, so that the first acts last. The cost is the sum of the sizes. Thus (2) and (1,1) both cost two and give $1/2$ at zero. Their spans $d_i$ are $-1/4$ and $1/4$ respectively.

Number $n$ jobs from zero. Write

$$
a_i=(2n+3)^{2i},\quad b_i=(2n+3)^{2i+1},\qquad
D_j=\sum_{i\lt j}a_i,\quad P_j=\sum_{i\lt j}b_i.
$$

Use [Toromi’s convention][toromi] at viscosity one on the periodic box. Prepare $u=(0,U(x),V(x,y))$ with these Fourier coefficients and their conjugates at the opposite keys. Set everything else to zero.

| Component | Frequency | Coefficient |
|---|---|---|
| $U$ | $a_i$ | $d_i$ |
| $U$ | $b_i$ | 1 |
| $V$ | $(P_i-D_i,1)$ | $v_i$ |
| $V$ | $(0,2)$ | 1 |

This uses only the separate jobs. In the example the two preparations differ at just one conjugate pair, at $x$ frequencies $81$ and $-81$.

There is no dependence on the third coordinate. The divergence vanishes. The only nonlinear term is vertical and its divergence vanishes too. Thus $U$ evolves by heat alone. For positive $y$ frequency $l$ write $V_{k,l}$ for the vertical coefficient. Its equation is

$$
\dot V_{k,l}=-(k^2+l^2)V_{k,l}
 - i l\sum_s U_s(0)e^{-s^2t} V_{k-s,l}.
$$

## What first reaches a receiver

An interaction shifts the first frequency by one signed key of $U$. Diffusion never shifts it. Divide the coefficient of $t^r$ in the following readings by $(-i l)^r$. All orders below $r$ vanish there.

| Reading | $(k,l)$ | $r$ | Result after division |
|---|---|---:|---|
| Value after $j$ jobs | $(P_{j-1},1)$ | $j-1$ | $\sum_{i\lt j}v_i\prod_{h\lt i}d_h$ |
| Span after $j$ jobs | $(D_j,2)$ | $j$ | $\prod_{i\lt j}d_i$ |
| Reference for order $r$ | $(P_r,2)$ | $r$ | 1 |

For the value put $r=j-1$. From source $i\le r$ the required shift is $D_i+P_r-P_i$. It uses $i$ span keys and $r-i$ unit keys. From $i>r$ it costs $2i-r$ shifts. There is no shorter spelling. Subtract two proposed spellings, one the displayed sum and the other using at most $n$ shifts. The difference in every digit is strictly smaller than the base. Reduction modulo the base and division, repeated, force every difference to vanish.

The shortest paths use distinct keys, all $r!$ orders occur, and their equal contributions cancel the Taylor factorial. The other two rows follow by taking just the span keys or just the unit keys. No diffusion term can enter this order. A positive-order term in the expansion of a middle coefficient also spends an order without adding a shift.

## Let the shutters take their time

Use the real part of $i^r V_{k,l}$ for each reading. Integrate it against a positive exposure. Divide by the similarly integrated reference *of the same order*, multiplying by $(2/l)^r$. If both exposures are the same, the unknown common integral of $t^r$ cancels in the leading terms. A single finite positive measure supported on the window below, giving positive weight to positive times, suffices. The two channels must have the same gain.

Let $S$ be the total cost. The printed grid after $j$ jobs has spacing $2^{-S_j}$ where $S_j$ is the cost so far. Values and spans lie on their respective grids and have absolute value at most one, by substitution.

Here is a conservative window. Let $B$ be the sum of the absolute middle coefficients including both signs, $M$ the corresponding sum for the vertical coefficients with $l>0$. Let $H$ and $K$ be the largest absolute initial first frequencies of the middle and vertical components respectively. Put

$$
L=(K+nH)^2+4+nH^2,\quad C=M B^n(L+4B),\quad
\delta=\frac{1}{8\,2^S C}.
$$

For $0<t\le\delta$, divide the real reading by $(lt)^r$. Its error from the table is at most $Ct$.

To check this, integrate the equation with its heat factor and substitute again. A path of $q$ shifts has ordered integration volume $t^q/q!$. The sum of absolute contributions at that length is at most $M(lBt)^q/q!$, so the expansion converges. On every shortest path the vertical heat factors cover a total time $t$ with frequencies at most $K+nH$ in absolute first coordinate. There are at most $n$ middle factors. Their combined attenuation with the vertical factors lies between $e^{-Lt}$ and 1. Replacing it by 1 costs at most $M B^r Lt$ after division. The longer paths cost at most $4M B^{r+1}t$ by a geometric sum since $lBt\le1/2$. Here $B,M\ge1$. This gives the bound.

Write $\eta=1/(8\,2^S)$. After averaging with the common positive weights times $t^r$, the quotient is $(v+e)/(1+f)$ with $|e|,|f|\le\eta$ and $v$ the desired entry. The difference from $v$ is at most $2\eta/(1-\eta)$, strictly less than half a grid spacing. Rounding recovers the entry. The reference can be extremely small. This estimate grants exact access to both integrals.

## Two shutters

For the two rows that opened this note, $\delta=1/22720100424840000$ in the chosen units. Choose any positive $t$ with $3t/2\le\delta$.

| Exposure | $t/2$ | $t$ | $3t/2$ | Mean | Second moment |
|---|---:|---:|---:|---:|---:|
| Narrow | 1/13 | 11/13 | 1/13 | $t$ | $27t^2/26$ |
| Wide | 5/11 | 1/11 | 5/11 | $t$ | $27t^2/22$ |

On the second flow expose the values wide and the references narrow. Each normalized average still has error at most $\eta$. The quotient now carries the ratio of the two moments of order $r$. It is one for the first two readings. For the third it is $13/11$. Even multiplied by $13/11$ the error bound stays below half a grid spacing.

We print $13/32$. Exchange the shutters on the first flow and we print $11/32$. The spans use the reference shutter throughout. The second span still gives the game away. It is $-1/16$ on the second flow and $+1/16$ on the first.

Bring all three dates as close to the opening as you please. The substitution persists.

## Replay

~~~sh
python3 -m growth.one_flow
python3 -m unittest -v tests.test_one_flow
python3 -B -m growth.one_flow --toromi ../toromi
~~~

The [first calculation](one_flow.py) adds the shortest paths and encloses the readings on the entire window. The [tests](../tests/test_one_flow.py) compare all 84 lists of one through three jobs drawn from (1), (2), (1,1), (2,1) with direct substitution. The optional last command uses [Toromi’s full projected Fourier operations][fourier] through the required orders on the two preparations. The interval estimate above supplies the passage to positive times.

We supplied the jobs, their order, the receivers, the grid and an opening to which the shutters could be referred. No result was copied out and put back in. The problem of getting the next job from a meeting remains with [the two keepers](RETURNS.md#who-gets-the-next-turn).

[toromi]: https://github.com/Protonk/toromi/blob/d057c9b6ae80e2086d0f9bee5a69ebe109687915/spec/conventions.md
[fourier]: https://github.com/Protonk/toromi/blob/d057c9b6ae80e2086d0f9bee5a69ebe109687915/experiments/fourier.py
