# Two wrongs

14 December 2026 · [Starting edition](https://github.com/Protonk/swirl/tree/eb5d8aa464aafaf5000f1b27c9cfe3b864c72fdd/papers) · [First pass](https://github.com/Protonk/swirl/commit/552fad11140c124eb371d1fe0e938ef575c94f9e)

The most useful surprise was on the wire. Rename two symbols on both ends of a working clock. Every slip still gets its old answer. Yet the need for a shared penny disappears when we plug it into another clock. [Here are the slips and the count over all 120 namings](wires.md).

I read all thirteen [papers](../../papers/README.md) for their stopping points first. Eleven changed. A line in the old template asked for another move. At the end of *Gödel and Turing* we had settled the one entry a trusted bit could authorize, then asked the reader to account for the authority. Nothing in the game gave them that job. The [template note](../../papers/TEMPLATE.md) stays behind when a new manuscript is made.

A last move earned its keep in two places. At the first knock in *Who Carries the One?* a single pair of digits already demands two different fractional answers. In *What Time Is the Goat?* a fair penny cannot wait with probability one third. That costs Dido two messages on each side of the A flag. The paper now pays both bills.

For the second pass I kept the record fixed, changed one operation at a time, then put the two changes together. Where the old verdict survived, I looked for the smallest change of observation that would expose the difference.

## What needed correcting

**[Three Minutes Exactly](../../papers/three-minutes-exactly/three-minutes-exactly.md).** The original offered as many exterior readings as Dido liked. The calculation bisects twice to hit compactness 0.15. Reading back 0.15 is a check on the fit. The two printed central densities are rounded independently.

Hold those two inputs fixed. [The second integration](surfaces.py) advances $w=\sqrt q$ by midpoint steps and interpolates to the surface. [The original](../../swirl/condensate.py) advances enthalpy by fourth-order Runge–Kutta and bisects the last step. From [the scaled equations](../../reading/README.md#10-two-stars), $dw/dx=(1+4w)(dh/dx)/2$. Both methods use the same equilibrium model.

| Printed density | Original at step 0.00025 | Midpoint at step 0.0000125 | Dido's slip |
|---|---:|---:|---:|
| 0.300808 | 0.1499999472 | 0.1499999473 | 0.150000 |
| 17.0365 | 0.1499999908 | 0.1499999888 | 0.150000 |

The agreement to six places survives. These are numerical checks. Exact coincidence at unrounded inputs would need a separate argument. The assignment of stability comes from [Chavanis and Harko, discussion following (95)](https://arxiv.org/pdf/1108.3986v1), independently of both integrators.

**[Turn a Penny for Five Cents](../../papers/turn-a-penny-for-five-cents/turn-a-penny-for-five-cents.md).** The code charges by changed starting mark. Charging by changed bit gives the very same minimum in both rooms for the printed order. Only the last column need change. For each room [the test](../../tests/test_grains.py) now tries all $8^3$ triples of legal columns. Demand 111 in place of 010. The two outside columns have identical starting assignments, so one can use the same cheapest repair twice. Each alone gives a lower bound on changed marks. The two costs in bits add.

| Order | Marks in the two rooms | Bits in the two rooms |
|---|---|---|
| 010 → 011 | 5, 14 | 5, 14 |
| 010 → 111 | 5, 14 | 10, 28 |

The extension to other materials now specifies the length of the price and the search by halving. A polynomial number of bits can name exponentially many prices. The book of all repairs explicitly grants the solver again.

**[The First Free Choice](../../papers/the-first-free-choice/the-first-free-choice.md).** Defeating each inspector with its own table would leave the builder free to pick an inspector after seeing the table. Each stage now names the input $1^n$. The construction freezes old answers and uses one table against the entire list. The socket's unit query price belongs to this experiment.

## Two planted errors at a time

These are controls. Neither pair of changes was present in the dealer or the controller.

**[Whose Turn Is It?](../../papers/whose-turn-is-it/whose-turn-is-it.md).** Keep the first arrival still while rearming. Try 13, 14 and 15 first at total 28.

| Distance and endpoint | Three delivered bits |
|---|---|
| 14 inclusive | 010 |
| 13 inclusive | 111 |
| 14 strict | 000 |
| 13 strict | 010 |

The last coincidence holds on **every** integer walk, even after the total changes. More integer examples cannot help. Inspect the peg itself or offer half-notches. Payments 13½ and 14½ pass the last controller alone among the two that agreed. Changing the total to 29 in the paper separates a different pair, the two strikes and the saved first payment. Receiving zero also differs from receiving no pulse.

**[Dido Deals](../../papers/dido-deals/dido-deals.md).** Start the first dealer one knock early and the second one late. Either change alone shifts the final reports by one place. Together they put each report back where it was.

Number the original cards from zero. Starting at knock $a$ gives card $X_0\oplus X_{a+j}$ at index $j$. Starting the next dealer at $b$ therefore gives

$$
X_a\oplus X_{a+b+j}.
$$

The changes from $(2,2)$ to $(1,3)$ can complement the entire final deck. Its lamps agree on each play. Even its full marginal law agrees. For either fixed pairing offset both $X_1$ and $X_2$ are individually independent of the tail from $X_4$, and that tail is invariant under complementation. Stop at the first dealer instead. In the paired game the early card is black with probability $3/4$.

## A cancellation in the submitted clocks

**[What Time Is the Goat?](../../papers/what-time-is-the-goat/what-time-is-the-goat.md)** gives a sufficient way of sharing a penny. The [original wager](../../figures/in-plain-sight.md#a-wager-on-the-wire) correctly kept the builders’ symbol names fixed when it proved the sharing necessary for those tables. A customer who sees prize, door and all three clocks can find a separating wager in 118 namings. The original customer gets just One and Two at C,B. Only 101 work there. For every failure [the replay](replay.py) constructs a mixture using crossed machines that gives precisely the record owed.

## The other readings

| Paper | What can fool a check | What distinguishes the claims |
|---|---|---|
| [Gödel and Turing](../../papers/godel-and-turing-at-the-same-bench/godel-and-turing-at-the-same-bench.md) | A trustworthy certificate about the old watcher can look like one about its successor. | Freeze the publisher named in the computation. Feeding the certificate back changes the computation. Run the new watcher on its own index. |
| [May I Spend the Penny?](../../papers/may-i-spend-the-penny/may-i-spend-the-penny.md) | Both receipts say one check per pair forever. | After a halt, the switched tail misses $[1,4/3)$. The straight tail is dense. [The finite replay](../../tests/test_counterfactuals.py) checks choices through 64 pairs. The density argument is separate. |
| [Penny For Your Thoughts?](../../papers/penny-for-your-thoughts/penny-for-your-thoughts.md) | A delivery probability of one half hides an exchange of lost and delivered letters. | Deliver each letter independently with probability $p$. Of $k$ intervening letters exactly one must arrive, then the right endpoint. The weight is $kp^2(1-p)^{k-1}$. At $k=1,p=1/4$ this gives $1/16$ against $9/16$ with the roles exchanged. |
| [The Address of a Zero](../../papers/the-address-of-a-zero/the-address-of-a-zero.md) | Whole widths alone can hide a biased prefix. | Sum absolute errors over the width, then divide by the previous width's digit count. The ratio is at most $2\sqrt{2rm}/(m-1)$ for large $m$. |
| [The Middle Payment](../../papers/the-middle-payment/the-middle-payment.md) | Reversing the perturbation and interchanging the halves restores both payments. The square integral loses the sign too. | In the stated family $g(1/2)-1/2=a/16\ge 0$. A reversed sign for positive $a$ violates the rule. Keep the halves ordered. |
| [The Two Children of 342](../../papers/the-two-children-of-342/the-two-children-of-342.md) | Reversing the difference and dropping its alternating sign restores every output. | For $k=341$, $R(1)=1,R(2)=2$. The specified forward difference is $+1$ and the second report is $-1$. The rival convention costs nothing if only reports are promised. |
| [Who Carries the One?](../../papers/who-carries-the-one/who-carries-the-one.md) | A correction to a prefix can look like one correction to the units place. | A first-check halt and silence agree on the first pair $(2,7)$. They require 9 and 0 respectively in the first fractional place. [The prefix game](../../tests/test_carries.py) counts each changed figure. |

## Replay

Run from the root. The Python checks use the standard library.

~~~sh
python3 reports/two-wrongs/replay.py
python3 reports/two-wrongs/surfaces.py
python3 experiments.py
python3 -m unittest -v
python3 papers/paper.py check
sh reports/two-wrongs/check.sh
~~~

The last command uses Lean 4.33.1 and Rocq 9.3.0 with their standard libraries. [Lean](Swirl.lean) starts from lifted positions, a red penny and six ordered wire symbols. [Rocq](Swirl.v) starts from payments, the listener's recurrence and two symbol frequencies. Its three clock counts determine all four cells by inclusion and exclusion. Separate clients in [Lean](Oppose.lean) and [Rocq](Oppose.v) demand witnesses against the stronger claims. The script prints assumptions and replays both libraries and their clients with `leanchecker` and `rocq check`. Lean reports only standard axioms. Rocq reports closure under the global context.

Both kernels cover integer thresholds, the final lamp identity for arbitrary tapes and the two weight conditions for the submitted and 2↔3 clocks on six slips, with natural multiplicities. [The Python replay](replay.py) checks the other slips, all 120 permutations and both deck laws for 6 through 10 reports by enumeration. The probability arguments and the seven readings above are on paper. Numerical integration and the correspondence between manuscript, machines and formal definitions remain outside both kernels.
