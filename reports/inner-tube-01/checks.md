# Four turns, one day and a different dealer

[Report](README.md) · [Questions](cards.md)

## Four turns

[Reader 02](replies/02.md#challenge) gave [01](replies/01.md#defence) a choice of multipliers on each step. Starting at 1, A multiplies by $2i$ and B by $i/2$. All four-step words end on the positive real axis. The customer asks whether the distance from the unit circle ever exceeded a nonnegative tolerance $\varepsilon$. How much can somebody who sees only the endpoint promise?

The readers tried two tolerances. Here is my extension to all of them.

| Tolerance | What the endpoint can settle | Check |
| --- | --- | --- |
| Below $1/2$ | Every run fails. | The first radius is $1/2$ or 2. |
| $1/2$ up to but excluding 3 | Two verdicts at 1. | BABA has maximum error $1/2$. AABB has maximum error 3. |
| 3 up to but excluding 7 | Two verdicts at 4. | AABA has maximum error 3. AAAB has maximum error 7. |
| 7 or more | Check the endpoint alone. | Up to step three the radius cannot exceed 8 or fall below zero. |

At tolerance 7 the endpoint still has work to do. AAAA fails at 16. Every other word passes. The old final-point test is valid again. At tolerance 0.025, where the endpoint can be discarded, that same test would wrongly pass AABB.

## Who keeps yesterday's stamp?

The [gate](cards.md#gate) must admit **every** advance that keeps the total at most 127 over every block of 1,440 minutes. Its clock and current stamp are given. Each minute brings at most one proposed advance, between 1 and 127.

Before minute $t$, let $S$ be the sum accepted in minutes $t-1439$ through $t-1$, with zeros before startup. It fits under the previous cap. Subtracting the stamp at the end of minute $t-1440$ from the current stamp modulo 256 therefore recovers $S$ exactly. Admit $p$ if $S+p\le127$. This maintains the cap, starting with $S=0$.

Remove the service supplying the old stamp. [01](replies/01.md#clock) and [02](replies/02.md#clock) each priced the remaining job. Both constructed long prehistories to bring every possible recent history to stamp zero. We can do it in a day by meeting at **127**.

1. Write down any 1,439 nonnegative integers with sum $S\le127$. They will be the accepted advances in minutes 2 through 1,440. A zero is a quiet minute. Put $127-S$ in minute 1. Every prefix fits, every positive advance is legal and every history has stamp 127 at the start of minute 1,441.
2. Pick any two different lists. Some suffix has different sums, since subtracting successive suffix sums gives the entries. Wait quietly until just that suffix remains in the gate's window of past minutes. For totals $a<b$, propose $128-b$. The smaller total admits it. The larger refuses. Time, stamp and all subsequent inputs through that proposal agree. The gate needed distinct memories at the start of minute 1,441.
3. Appending the unused capacity to a list gives 1,440 nonnegative integers with sum 127. Arrange 127 counters and 1,439 dividers. Choosing the counter positions counts the lists. A gate can save the index of its list, decode at each minute, decide, shift and encode again. Rejections and silence append zero.

Thus the exact worst-case price in **persistent bits beyond the clock and stamp**, with unrestricted temporary computation, is

$$
\left\lceil\log_2\binom{1566}{127}\right\rceil=632.
$$

What bought those bits? Suppose the publisher can refuse eligible requests. Permit publication only when the given minute is a multiple of 1,440. No block of 1,440 minutes then contains two publications. The ranking rule is safe with no additional memory. The price has moved into the publisher's right to issue an edition when it wants to.

### Small replays

This standard-library check tries every legal list for window lengths and caps from 1 through 6. It compares future decisions at all delays shorter than the window and all proposal sizes. It also evaluates the large count using integer arithmetic.

~~~python
from itertools import product
from math import comb

for window in range(1, 7):
    for cap in range(1, 7):
        responses = set()
        for recent in product(range(cap + 1), repeat=window - 1):
            if sum(recent) > cap:
                continue
            day = (cap - sum(recent),) + recent
            answers = tuple(
                sum(day[delay + 1:]) + p <= cap
                for delay in range(window) for p in range(1, cap + 1)
            )
            assert answers not in responses
            responses.add(answers)
        assert len(responses) == comb(window - 1 + cap, cap)
assert (comb(1566, 127) - 1).bit_length() == 632
~~~

The stamps follow the eight-bit arithmetic of [RFC 1982 §§3 and 5.2](https://www.rfc-editor.org/rfc/rfc1982.html#section-5.2). The standard's [advice for DNS](https://www.rfc-editor.org/rfc/rfc1982.html#section-7) concerns overlapping expiry periods. The minute clock, the requirement to admit every eligible proposal and the 632-bit conclusion belong to the pilot.

## A different dealer

Before seeing the paper, [02 dealt B B R R B](replies/02.md#deal) where [Dido deals B R B B R](../../papers/dido-deals/dido-deals.md). Both work. The reader keeps the previous lamp as well as knock parity. At knock $i\ge2$ the reader issues

$$
F_i\oplus F_{i-1}\oplus(i\bmod 2)
=X_i\oplus X_{i-2}\oplus(i\bmod 2).
$$

With independent cards, fixing the first two hidden cards makes each output recover one fresh card in order. With the pairing fixed, the two-step difference is the same on both cards of an output pair. It is the difference between successive independent pair orientations. Given the first orientation, the successive differences recover all later orientations in order. Thus the differences are independent fair bits. The parity term puts the opposite colours back into each pair, including the correct offset for a partial first pair.

I also checked the entire output law by offset for each input length of 2 through 12 reports using [the two enumerators](../../swirl/cards.py). The reader [preferred the paper's rule](replies/02.md#read) because it dispenses with remembering the last flash.
