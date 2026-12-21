# Hold the tape still

Write `0 1 1 0` on four slips. Let each arrive independently with probability $q=1/2$, in order. Slide a window of three along the arrivals. Mark the middle whenever the outside two are zeros.

~~~sh
printf '0\n1\n1\n0\n' | python3 sampling.py --input - --keep 1 1/2 0 --exact
~~~

Of the sixteen equally likely deliveries, four have three letters and one has four. They supply six triples altogether. Just two get marks. Each keeps both zeros and one of the ones.

| $q$ | Expected letters | Expected marks | Expected triples | Pooled rate |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 4 | 0 | 2 | 0 |
| 1/2 | 2 | 1/8 | 3/8 | 1/3 |
| 0 | 0 | 0 | 0 | |

`pooled_rate` gives each **triple** equal weight across repeated deliveries of the same tape. Give each delivery containing at least one triple equal weight and you get $2/5$ instead. A blank means there were no opportunities to make a mark.

## Bring your own numbers

Run from the Swirl directory with Python 3.8 or later. Give `--input` a file with one number per line, a named column of a CSV, or `-` to read standard input. Preserve the order. A missing value would move two neighbours together, so the command stops on an empty or invalid reading. It writes CSV to standard output.

~~~sh
python3 sampling.py --input readings.csv --column count --keep 1 .6 1/3 1/10 > rates.csv
~~~

The input can also be any Python iterable. Here the event of interest is a negative reading.

~~~python
from sampling import sweep

tape = iter([-3, 4, 2, -1])
for row in sweep(tape, [1, "1/2"], event=lambda x: x < 0, exact=True):
    print(row.keep, row.expected_marks, row.expected_triples, row.pooled_rate)
~~~

The event is evaluated once per reading. All rates share that pass. For $N$ readings and $s$ rates the work takes $O(Ns)$ arithmetic operations and $O(s)$ running numbers. The default uses floating point with compensated sums. Use `--exact` or `exact=True` on short tapes. The fractions can grow with every step. Give a rate like `"1/3"` as a string or a `Fraction` to preserve it exactly.

**Already missing letters?** Dido can measure what arrived with just the last two event flags and two tallies. She can also try extra losses on that record. The sweep takes its input as given. It cannot restore the dates or deduce what the original post did.

~~~python
from random import Random
from swirl.dido import marked_triples
from swirl.echo_joins import deliver, half_clock

tape = half_clock(100000, pennies=3, seed=25)
marks, triples = marked_triples(deliver(tape, .5, Random(26)))
~~~

Here `deliver` makes one draw per letter. Only the surviving counts reach `marked_triples`. In the sweep the investigator supplies the complete input and the proposed retention rates. Neither calculation needs to see a penny.

## Why one pass works

Just before the next reading let $a$ be the probability that the latest delivery exists and is a hit. Let $b$ say the same about the second latest. Start both at zero. If the new event flag is $h$, a mark requires a delivery, a hit now and a hit two deliveries back. Add $qhb$ to the expected tally. Then update both probabilities using the old values on the right.

$$
(a,b)\gets\big((1-q)a+qh,\ (1-q)b+qa\big).
$$

A lost letter leaves both places alone. A delivered letter moves the latest into second place. Run the same calculation with every flag set to one to count all eligible triples. This also works when fewer than three letters can arrive.

There is a second way to see what was measured. For $k\ge1$, let $A_k$ count pairs of hits with exactly $k$ intervening readings. The two ends must arrive, and exactly one of the $k$ inside. Hence the expected marks $M$ and triples $T$ are

$$
 M=q^3\sum_{k=1}^{N-2} k(1-q)^{k-1} A_k,\qquad
 T=q^3\sum_{k=1}^{N-2} k(1-q)^{k-1}(N-k-1).
$$

So on **any** fixed tape $M/q^3$ reads the derivative of $\sum_{k\ge1} A_k z^k$ at $z=1-q$ for $q>0$. Reverse the tape. Every reading of this instrument stays the same.

## The paper's clock

~~~sh
python3 sampling.py --clock free --length 1000000 --seed 25 --keep 1 1/2 1/10
python3 sampling.py --clock 20   --length 1000000 --seed 25 --keep 1 1/2 1/10 peak
python3 sampling.py --clock 3    --length 10 --keep 1/2 --exact
~~~

Each command makes one clock history. `--clock` takes a positive penny count or `free`. The defaults are seed 25 and 100,000 readings, reduced to 32 readings in exact mode. The prediction columns belong to this particular source and zero test.

| Column | What varies |
| --- | --- |
| `pooled_rate` | Delivery alone, holding this tape fixed |
| `stationary_return` | The chance of sharing a scrap across a triple on the continuing clock |
| `model_pooled_rate` | Both the clock and delivery, with the original length fixed |
| `stationary_rate` | The next two deliveries after a given delivery, with no end to the tape |

For the half-mark clock on [pages 3–5 of *Penny For Your Thoughts?*](../papers/penny-for-your-thoughts/penny-for-your-thoughts.pdf#page=3), let $r_k$ be the probability that a closing scrap goes out as the opening scrap $k$ meetings later. For a pair with $k$ intervening slips the probability of two zeros is $(1-r_k)/16$. Thus the finite clock calculation replaces $A_k$ above by $(N-k-1)(1-r_k)/16$. Even the best choice of $q$ cannot reveal a return at delay $d$ on $d+1$ slips.

With no right endpoint, given the first delivery the gap has weights $w_k=kq^2(1-q)^{k-1}$. Only the middle and last deliveries remain to be paid for. Write $R(z)=\sum_{k\ge1}r_k z^k$. The stationary mark probability $P$ satisfies

$$
 S(q)=1-16P(q)=\sum_{k\ge1}w_k r_k=q^2 R'(1-q).
$$

Knowing this curve exactly for $0<q<1$ determines all the positive delays. The coefficient of $z^{k-1}$ in $S(1-z)/(1-z)^2$ is $k r_k$. This says nothing about delay zero. A finite list of noisy rates does not supply those coefficients.

The free clock has $S=0$. With $d$ pennies, $r_{nd}=2^{-(n+1)}$ for $n\ge1$ and all other positive delays have zero mass. Summing the geometric series gives

$$
 R(z)=\frac{z^d}{4(1-z^d/2)},\qquad
 S(q)=\frac{d q^2(1-q)^{d-1}}{(2-(1-q)^d)^2}.
$$

The command reports $S$ directly as `stationary_return`. Try `--clock 57 --keep 1/2`. In ordinary floating point $P$ rounds to exactly $1/16$ while $S$ is about $4.94\times10^{-17}$. In Python use `clock_return_probability` and `clock_mark_rate` from [`swirl/echo_joins.py`](../swirl/echo_joins.py), with `length=N` for the finite model or without it for the stationary law.

These predictions use independent delivery at a common rate, independent of the clock. A post that prefers zeros changes the weighting of pairs.

## How much mail should we lose?

With twenty pennies, keeping half the letters gives $P=0.0624998510$ against the free clock's $0.0625$. Keeping about $7.92\%$ gives $P=0.0619998440$. The difference **per triple** has grown by a factor of about 3,356. Out of a million letters the expected number of triples has fallen from 499,998 to about 79,220. The triples overlap. Maximizing this difference alone gives no guarantee about the reliability of a guess.

`peak` chooses the maximum of $S$ for the specified penny clock. One penny calls for keeping everything. For $d>1$, put $z=1-q$. Differentiating shows that $S'$ has the sign of

$$
 f(q)=2(2-(d+1)q)-z^d(2+(d-1)q).
$$

This starts positive and is negative at $2/(d+1)$. Also $f'(q)=(d+1)(z^{d-1}(1+(d-1)q)-2)<0$, since the product inside decreases from one. [`max_contrast_keep`](../swirl/echo_joins.py) bisects that interval. Use `peak` in floating-point mode. The choice uses the investigator's knowledge of $d$.

**Why do the last two columns agree so closely at the peak?** Put $S_N=1-16M/T$ using the model's expected counts. At a finite right edge a pair spanning $k+1$ places has only $N-k-1$ possible starts when it fits. Differentiate $w_k$ to get

$$
 z w'_k=(2/q-k-1)w_k.
$$

At an interior peak, $S'=0$. Thus the mean span $k+1$ among pairs that return a scrap is exactly the mean span $2/q$ among all pairs. The edge charges both populations the same average number of starts until we correct for the pairs too long to fit.

Indeed sum $(N-k-1)w_k(r_k-S)$ first over all $k\ge1$. The constant part vanishes because $\sum w_k(r_k-S)=0$, leaving $zS'$. Restore the cutoff to obtain

$$
 T(S_N-S)=qzS'+q\sum_{k\ge N}(k+1-N)w_k(r_k-S).
$$

At the peak only the tail survives. Replacing $|r_k-S|$ by one bounds it by $T-(Nq-2)$. If $L$ letters arrive, there are $\max(0,L-2)$ triples, so this bound is exactly $2\Pr(L=0)+\Pr(L=1)=2z^N+Nqz^{N-1}$. The usual correction of order $1/N$ to the rate has disappeared. The tape itself can still fluctuate, and for a short tape the cutoff matters. Try twenty pennies and `--length 40 --keep peak 1/20`.

[The checks](../tests/test_sampling.py) compare every binary tape through length seven with every delivery mask at $q=0,1/3,1/2,1$. They also enumerate the original tosses and faces at lengths 3–5 for the free clock and one to three pennies, and recover the paper's three half-delivery fractions.
