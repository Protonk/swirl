# The price of an appointment

Fable changed the game in [Dido Deals](../../papers/dido-deals/dido-deals.md). Alice starts with a fair colour. At each knock she changes colour with probability $1/3$, independently. Her lamp reports the changes. Dido knows the rule. She has no toss of her own.

Try dealing a fair first card as soon as you can. Then let a listener learn just **whether you began on an odd knock**.

## What the listener gets

Dido issues her first card on a positive knock $T$ of her choosing. Her decision and the colour use only the lamp bits through that knock. She must start almost surely. She issues one card per knock thereafter. The listener gets the deck and the agreed report about $T$, with no other indication of when Alice started. The report rule is fixed before play.

At each report of positive probability, the whole deck must have Alice's law. Dido may choose the distribution of appointment times. The price is the least possible $\mathbb E T$.

| Report | Price | How many pairs to try before using the private rule |
|---|---:|---:|
| None | $2$ | Zero |
| Started by knock $n$, for $n\ge 1$ | $9/4-1/(4\cdot 9^k)$ | $k=\lceil n/2\rceil$ |
| Parity of $T$ | $9/4$ | Keep trying |
| Exact $T$ | $9/4$ | Keep trying |

A fair first colour conditional on the report is necessary. It also suffices. Copy every change after issuing the first card. On each stopping prefix the unused lamps have their original independent law, so mixing those prefixes within a report gives the required deck.

## The private rule

On a first 1 deal black. On a first 0 wait for the next 0. Deal red on even knocks and black on odd knocks.

| Stopping prefix | Colour | Probability |
|---|---|---:|
| `1` | Black | $1/3$ |
| `00` | Red | $4/9$ |
| `010` | Black | $4/27$ |
| `0110` | Red | $4/81$ |

The even terms sum to $(4/9)/(1-1/9)=1/2$. The mean wait is $1+(2/3)(3/2)=2$. Parity gives away the first card every time.

**Every fastest private dealer has that leak.** At depth $j$ a word with $z$ zeros has mass $2^z/3^j$. With a bounded wait the probability of starting red would have an odd denominator. So at every depth at least one prefix must still be waiting.

Passing the first knock for sure would therefore cost strictly more than two. Starting on a first 0 would put $2/3$ on a single colour. That leaves a start on 1. All waiting prefixes now begin with 0, so $\Pr(T>j)\ge 2/3^j$ for $j\ge 1$. Summing the tails including $j=0$ gives at least two.

Equality forces exactly one waiting prefix at every positive depth, the initial 0 followed by all ones. Up to a colour swap, the colours are forced too. After knock one, at each successive stop the mass issued is twice the entire mass left waiting. Giving it to the wrong colour could never be repaired. The displayed rule achieves fairness, so no other colouring of those stops works.

## One bit at full price

Read disjoint pairs. Deal red on `00`, black on `01` or `10`, and try again on `11`. At each attempt the masses are $4/9,4/9,1/9$. Even someone given the exact knock gets a fair deal. The mean is $2/(1-1/9)=9/4$.

Here is why parity alone costs as much.

* Starting on 1 would put $1/3$ of one colour on odd knocks. Balancing it would leave at most $1/3$ for even knocks, at most $1/6$ per colour. The only possible second-knock stops, `00` and `01`, are both too heavy. The expected wait would be at least $1+2/3+2/3=7/3$.
* With nobody starting at one, the four prefixes at two weigh $4,2,2,1$ in ninths. Leaving at least three ninths costs at least $2+3/9$. Leaving two ninths means keeping exactly one mixed pair. Every waiting descendant contains a zero. Summing the tails gives at least $2+\sum_{j\ge2}2/3^j=7/3$.
* Only one ninth can remain in a competitive rule. That is `11`. The other eight ninths must split four and four since neither colour can take five ninths. Both colours have paid equally on the same report. Removing those two knocks leaves the identical parity problem on fresh lamps after a fixed past.

Thus the infimum $V$ obeys $V\ge\min(7/3,2+V/9)$. The pair rule meets the bound. The listener always learns **even** under this rule. Requiring the answer to be available changes what Dido can afford to do.

## Move the question

Let the report be “Did you start by knock $n$?” For any finite positive $n$, Dido cannot start on 1. In units of $3^{-n}$ that start puts an odd weight $3^{n-1}$ on one colour in the early group. Every other early contribution starts with 0 and has even weight. The group can never balance.

The same second-knock bounds apply. Again a competitive dealer must split four and four and leave only `11`. The remaining deadline is two knocks nearer. Once it reaches zero or less, the report is constant and the private rule costs two. Thus $V_n=2+V_{n-2}/9$ for $n>0$, with $V_n=2$ for $n\le0$. Trying the indicated $k$ pairs and then switching attains the table.

A deadline of two costs $20/9$. A deadline of twenty costs $9/4-1/(4\cdot 3^{20})$. With the latter optimal rule the listener hears “late” only once in $3^{20}$ deals on average.

### What if Dido spends just two?

Use the private rule. The late group has mass $2/3^n$. Given that group, the next dark knock arrives after an odd wait with probability $3/4$, so the first colour has odds three to one, in a direction determined by $n$. The early group carries the opposite imbalance.

Compare the joint law of the report and deck to a fair sticky deck independent of the **same** report. The late group contributes $(2/3^n)(1/4)$ to total variation and the early group contributes as much. Subsequent changes have the same conditional law throughout. The distance for the whole deal is exactly $3^{-n}$.

At knock twenty the discrepancy is one part in 3,486,784,401. The listener who hears “late” still bets three to one.

## Checks and credit

[The dealer](https://github.com/Protonk/swirl/blob/900f1c55e66ee5471efabf4513851a2dadd4e712/swirl/dido.py#L152-L179) reads only the lamps. Run `python3 -m unittest -v tests.test_appointment`. [The tests](../../tests/test_appointment.py) enumerate all 12-knock words with zero through five pair attempts and unlimited attempts, checking issue masses and the remaining changes. They also try all $11^2$ decision trees through two knocks. With parity visible, the outstanding colour debts and a wait bound through depth four leave only the two colourings of the pair rule at cost at most $9/4$.

Fable proposed the sticky deck, solved the public appointment and gave the private construction in the Swirl visit (Berman transcript lines 71, 288, 296, 314, 325 and 335). The private lower bound, rigidity, parity price and deadline experiment are follow-ups here.
