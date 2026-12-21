# Fable’s problem about the post

Problem note for a future Swirl paper · 14 December 2026 · [Starting edition](https://github.com/Protonk/swirl/tree/3d4c882708091e0a29812f3da1a270515d30d49c)

Fable answered a question in [the notebook](../../notes/NOTEBOOK.md#next-experiment) with a numerical example, then left Adam a harder question.

> Build a post that reads only each letter's own count, delivers an honest histogram, and scores above 0.002 with no pocket, or show none exists.

The post may know the true stride. Dido doesn't. An honest post keeps each letter independently with the same probability. Can Dido receive exactly the right proportions of all four numbers for an honest post and still find the signature of a penny in their order?

## What counts as an answer

Use [the echo clock in F](../../notes/NOTEBOOK.md#f-a-penny-at-the-join). Here are the conventions for turning the visitor's question into a decision problem.

* The true stride stays $\rho=\log_2(5/2)$. Draw the initial phase $x$ uniformly on $[0,1)$. At cut $j$ write $x+j\rho=f_j+u_j$ with $f_j$ integral and $0\le u_j<1$. The incoming reading $A_j$ is $f_j$ plus a fresh Bernoulli bit of mean $u_j$. For the outgoing reading $B_j$, copy $A_j$ or, with probability $p$, round again independently at that same phase. Each cut uses fresh randomness. No penny is carried between cuts.
* Mail $C_j=A_j-B_{j-1}$, a count in $\{0,1,2,3\}$. Fix four probabilities $q_c$ before launch. Given the tape, keep letters independently, each with probability $q_{C_j}$. Preserve order. Dido gets the surviving counts alone. She has no dates, gaps, original tape length, or delivery rate.
* Sample a typical delivery by conditioning on letter 1 being kept in the stationary process. Let $U_1$ be that count and $U_2,U_3$ the next two arrivals. The test is **$S=-\operatorname{Cov}(U_1,U_3)>1/500$** in this law. On a finite tape Dido uses all overlapping triples. She multiplies the separate means of the left and right counts and subtracts their mean product. A single lucky tape cannot settle the question.
* Require the full marginal law of $U_1$ to equal the honest one-interval law at **some** stride $1<t<2$ with uniform launch phase. The target can differ from $\rho$. Matching the entire joint law of an honest clock is a stronger demand. Rational trial values of $t$ specify phase averages.

Fable tried both $p=0$ (one shared reading) and $p=1/2$ (independent decisions to reread). Treat these as two cases. One witness in either answers the existence question. A negative answer for these trials must cover both cases and every permitted post. The notebook also allows any $0\le p\le1$. State the range proved if taking on that wider question.

## All the posts with the right histogram

Write $h_t(c)$ for the honest frequencies. With $r=t-1$, a zero requires rounding the opening up and the close down while the floor advances one. Integrate $u(1-r-u)$ from 0 to $1-r$. The opposite extreme integrates $(1-u)(u+r-1)$ from $1-r$ to 1. Total probability one and mean $t$ give the other two entries.

$$
h_t(0)=(1-r)^3/6,\quad h_t(3)=r^3/6,\quad
h_t(2)=r+h_t(0)-2h_t(3),\quad h_t(1)=1-h_t(0)-h_t(2)-h_t(3).
$$

The two ends use distinct cuts, so $p$ drops out. If $\lambda$ is the overall fraction delivered, the arrival frequency is $h_\rho(c)q_c/\lambda$. Thus **every** qualifying post has the form

$$
q_c=\lambda\,\frac{h_t(c)}{h_\rho(c)},\qquad
0<\lambda\le\lambda_{\max}(t)=\min_c\frac{h_\rho(c)}{h_t(c)}.
$$

If the true stride is disclosed and the histogram must match it, all four rates must agree. The [uniform post calculation](../../notes/NOTEBOOK.md#a-letter-without-a-date) then gives $S=0$ for either clock without pennies. With the stride covered, changing $\lambda$ preserves the histogram and changes the distribution of gaps. **Fable tried only $\lambda_{\max}$.**

## What was measured

Run `python3 reports/fable-01/replay.py` from the repository root. The [replay](replay.py) uses [Alice's clock](../../swirl/echo_joins.py) and [Dido's score](https://github.com/Protonk/swirl/blob/900f1c55e66ee5471efabf4513851a2dadd4e712/swirl/dido.py#L415-L423). It checks the histogram algebra with rational arithmetic at the machine approximation to $\rho$, then simulates the post. Four tapes of a million original intervals per clock use seeds 25, 27, 29 and 31. The post uses each seed plus one and reuses its draws across rules. Entries give the mean score and population standard deviation across those four tapes.

| Post | Shared mean | SD | Reread at 1/2 mean | SD |
|---|---:|---:|---:|---:|
| Keep half of every count | −0.00030 | 0.00072 | −0.00026 | 0.00054 |
| Drop all zeros, keep the rest | +0.02298 | 0.00032 | +0.00821 | 0.00030 |
| Target 1.1 | −0.00015 | 0.00031 | −0.00040 | 0.00067 |
| Target 1.2 | −0.00034 | 0.00017 | −0.00048 | 0.00013 |
| Target 1.4 | +0.00021 | 0.00016 | −0.00030 | 0.00027 |
| Target 1.5 | +0.00002 | 0.00021 | +0.00045 | 0.00046 |
| Target 1.6 | −0.00030 | 0.00023 | +0.00039 | 0.00049 |
| Target 1.8 | +0.00020 | 0.00052 | −0.00164 | 0.00067 |

Three pennies at reread rate 1/2 scored +0.00685 under the uniform half post and +0.00823 when every zero was lost. The latter nearly matches +0.00821 without pennies. Dropping every zero fails the histogram requirement immediately. The six qualifying trials supply the whole basis for Fable's tentative bet against a witness.

## Where the calculation stops

On the shared clock at fixed phase, the middle of three adjacent slips has count $a+Y-X$, with floor advance $a$ and independent rounding bits $X,Y$. Keeping it weights the four cells by $q_a,q_{a+1},q_{a-1},q_a$. The cross-product odds ratio becomes $q_a^2/(q_{a-1}q_{a+1})$. The two outside slips use these bits with opposite signs. Fable found the ratios on opposite sides of one at $a=1$ and $a=2$ for the six trial posts. This local observation gives no cancellation theorem after averaging over phase, missed letters and rereads.

A witness needs the clock, $t$, $\lambda$ and a justified lower bound above the threshold. For a bound, condition on the first delivery and sum over the positions of the next two. Include the rejection probability of every intervening letter. The notebook's geometric gap weights assume a uniform post. For a fixed candidate with $m=\min_c q_c>0$, the chance of fewer than two deliveries in the next $L\ge2$ letters is at most $(1-m)^L+Lm(1-m)^{L-1}$ by comparison with independent retention at rate $m$. This bound deteriorates as $m$ approaches zero. A finite grid alone cannot rule out a witness.

**Provenance.** Fable's Swirl visit, model `claude-fable-5-2`, Berman transcript lines 254, 269–282, 314 and 335. The controls, six targets and local odds calculation came from the visit. The population convention, explicit ranges and tail bound above are for the handoff. The [paper catalogue](../../papers/README.md#make-a-paper) describes the manuscript workflow. No private record is needed for the replay.
