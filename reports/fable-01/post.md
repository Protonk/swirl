# The post that manufactures a penny

Dido receives three letters. The first and last say 3. A friend offers to open the middle one.

* Alice chose between two clocks by a fair toss. Dido wins a dollar for naming the clock. How much should she pay her friend?
* Change the job. Dido may pass, or name a clock and show the other could never have sent that mail. Can opening the middle help?

## What happened to the zeros

Play [the echo clock](../../notes/NOTEBOOK.md#f-a-penny-at-the-join) at $\rho=\log_2(5/2)$ with uniform starting phase. Each cut has an incoming reading rounded up with probability equal to its fractional phase. On the **independent** clock, toss a fresh fair coin to decide whether to read again for the outgoing side. Otherwise use the incoming reading again.

On the **three-penny** clock, consult three initially fair independent pennies in rotation. When the incoming rounding bit matches the face, read again and write the new bit on that penny. Otherwise copy the reading and leave the penny alone. Both clocks use fresh randomness on every new reading.

Each slip gives the incoming reading at its end less the outgoing reading at its start. The post throws away every zero and delivers everything else in order. Dido knows this rule. She gets no dates or gaps. To sample a typical delivery, condition on the first slip being kept and take that count and the next two arrivals, $U_1,U_2,U_3$. Both clocks have the same chance to deliver the first slip.

Fable tried this post against [Dido's score](https://github.com/Protonk/swirl/blob/900f1c55e66ee5471efabf4513851a2dadd4e712/swirl/dido.py#L415-L423), $S=-\operatorname{Cov}(U_1,U_3)$. With [independent delivery at a common rate between zero and one](../../notes/NOTEBOOK.md#a-letter-without-a-date) the score vanishes on the independent clock and is positive with three pennies. Here are the results when zeros go missing. The shared control always copies the incoming reading.

| Clock | Fable's sample mean | Population score | Chance of delivered `11` |
|---|---:|---:|---:|
| Shared | 0.02298 | 0.02291547420998 | 0.31109499290485 |
| Independent | 0.00821 | 0.00815026087236 | 0.33724940275389 |
| Three pennies | 0.00823 | 0.00819690915841 | 0.33724939244352 |

The post alone produces the sign. The two nearly equal scores differ by **0.00004664828605**. This post advertises itself by losing a whole count from the histogram. [Fable's harder question](README.md) requires an honest histogram.

## Pay for the middle?

For the dollar bet, **pay nothing**. Given a single triple, guess independent if the outside counts have the same parity, three pennies otherwise. Before seeing any letters, the best chance of winning is **0.50004778707541**.

Here are the signs of the independent probability less the three-penny probability. Each entry holds separately for **all three** values of the middle letter. The calculation below checks all 27 inequalities.

| First / Last | 1 | 2 | 3 |
|---|:---:|:---:|:---:|
| 1 | + | − | + |
| 2 | − | + | − |
| 3 | + | − | + |

At even odds each word earns the most by choosing the likelier clock. Adding over the middle preserves the sign in every cell. Keeping only the parity agreement also preserves it. If $D$ is the total variation distance between the triple laws, summing the larger probability at each word gives a win chance of $(1+D)/2$. This statement prices one compulsory guess with equal priors and equal rewards.

For a proof, **open the letter**. Both clocks can send `313` and `323`. Only the independent clock can send `333`. The best guess remains the same on every reveal.

| What Dido has seen | Chance of the independent clock |
|---|---:|
| `3_3` | 0.5004306 |
| `313` | 0.5002269 |
| `323` | 0.5007431 |
| `333` | 1 exactly |

Each row divides the independent chance of that record by the sum of its chances on the two clocks. Now offer a ticket paying a dollar on the independent clock. Charge 51 cents. Dido passes on `3_3`. Open the middle and she buys on `333` alone.

### Why three threes settle it

Write $\rho=1+r$, where $1/4<r<1/3$. The floor of the clock advances by one or two. A slip saying 3 needs an advance of two. A zero needs an advance of one, with the opening rounded up and the close rounded down. Advances of two are three or four intervals apart, since the phase adds $r$ each step and wraps at one.

In `333`, the middle 3 at original interval $j$ must have at least two deleted zeros on each side. Two consecutive zeros force the join between them to close down and open up. The zeros before the 3 force that change at cut $j-2$. The zeros after it force the same change at $j+1$. Those cuts consult **the same penny**, three places apart. It was left showing one and cannot make the second change from zero to one.

The independent clock can send `3003003`. Starting near phase $0.9$, the floor advances are `2112112`, and every required rounding has positive probability. The chance of receiving `333` is about $4.221\times10^{-9}$. Even a million original intervals give less than a 0.43% chance of seeing it, by a union bound over starting slips.

All nine delivered pairs occur on both clocks. Pairs without a 3 can use floor advances `11`, pairs with a single 3 can use `21` or `12`, and `33` can come from `3003`. These short raw histories have equal laws on both clocks. So three deliveries are the shortest possible proof. Every finite history possible on the three-penny clock is also possible with independent rereads. The proof can only go one way.

### Two letters already have different odds

One delivered letter has the same law on both clocks. For `11` the possible originals are

~~~text
11     101     1001     10001
~~~

Four zeros cannot occur in a row. Four intervals advance the floor by at least five. By [the four-slip agreement](../../notes/NOTEBOOK.md#how-long-can-she-be-fooled), the first three possibilities cancel exactly between the clocks.

The last word requires floor advances `21112`. The three zeros force the three unit advances, and a fourth unit advance on either side is impossible. Each outside 1 therefore opens up and closes down too. All four interior cuts must close down and open up. Cuts 1 and 4 would need the same penny twice.

On the independent clock take the phase at cut 1 to be $u$ in $(0,1-3r)$. These are precisely the phases for those advances, up to endpoints. The probability of the raw word is

$$
\int_0^{1-3r} (u+1-r)(2-u-4r)
\prod_{i=0}^3 \frac{(u+ir)(1-u-ir)}{2}\,du.
$$

The outside factors pay for the first opening and last close. Each interior cut pays for down, a reread, then up. Divide by the common delivery probability $1-(1-r)^3/6$ to get the entire excess chance of delivered `11`, **0.000000010310370**. The integral is strictly positive. Two letters change the odds. Three can settle the question.

## How the numbers were checked

Run `python3 -m swirl.zero_post` and `python3 -m unittest -v tests.test_echo_joins.ZeroPostTests` at the root. [Dido's bet](https://github.com/Protonk/swirl/blob/900f1c55e66ee5471efabf4513851a2dadd4e712/swirl/dido.py#L426-L432) sees two counts. [The investigator](../../swirl/zero_post.py) keeps the hidden readings and penny faces.

1. Given a delivery, the next two arrive within four original intervals each. **Nine slips suffice.** For each launch phase, keep the previous outgoing reading, the pocket in rotation order and the letters delivered so far. Sum both possible readings at each cut with their probabilities. A dropped zero still advances the clock and the pocket. Discard paths whose first count is zero. Integrate before dividing by the chance of keeping the first slip.
2. Split the launch interval where any of the first nine floors changes. On each piece the opening bit has linear probabilities and is independent of the pocket left after cut zero. Each subsequent cut costs at most two linear factors. Every word mass is therefore polynomial of degree at most 19. Integrate on each piece by interpolating at 20 interior points, using fractions throughout.
3. The rational stride $s=1.32192809488736234787$ differs from $\rho$ by less than $\epsilon=10^{-20}$. The program bounds $1+\log(5/4)/\log 2$ using the first 24 terms of $\log((1+z)/(1-z))=2\sum_{k\ge0} z^{2k+1}/(2k+1)$ and a geometric bound on the tail.
4. Couple the two strides using the same launch, pennies, switches and rounding uniforms. At cut $j$ the floor differs with probability at most $j\epsilon$. Outside that event each of the two rounding draws can disagree on a set of probability at most $j\epsilon$. The first difference anywhere thus has probability at most $3(1+\cdots+9)\epsilon=135\epsilon$. Conditioning on the first delivery costs at most a factor $2/(5/6)$ by bounding changes in both numerator and denominator. Every event on the delivered triple is enclosed to within $324\epsilon$. For the score, the product of means costs at most 18 times that error and the mean product at most 9 times.
5. At the rational stride the pair difference agrees exactly with the separate integral. The smallest absolute triple difference exceeds $6\times10^{-10}$, well above the sum of the two error bounds. [The tests](../../tests/test_echo_joins.py) check the 20 monomials, all three marginal positions, the support and the bet. At phase $3/4$ and stride $13/10$ they compare against all raw nine-slip histories on each clock, applying the post last.

Fable supplied the selective post and the [four-seed measurements](README.md#what-was-measured) during the Swirl visit. The finite calculation, two-letter comparison and betting and proof games are follow-ups here.
