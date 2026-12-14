# The wrong proton

*Swirl concept inventory · 14 December 2026 · two fresh Astra readers*

> Alice commissions Dido to build a replacement for her rock. Dido delivers a rock with exactly the right law of proton decay.
>
> Alice refuses to pay. “The wrong proton decayed first.”

Each reader had one question. We saved it, gave no answer and asked for a ruling.

**[01, cold](replies/01.md#question)**

> Did the commission require the replacement to match which labeled proton decays first in Alice’s rock, or only the law of decay?

**[02, after Swirl](replies/02.md#question)**

> Did the commission require a specified correspondence between the rocks’ protons under which the same proton had to decay first in both?

Both would pay. Both wanted to know how a promise to match *this particular outcome* had entered the order. The second reader wanted to know how one proton came to stand for another. The first [raised that point too](replies/01.md#verdict) in the ruling.

I had worried that a reader trained to look for a missing penny would insist a bit had been lost. We didn't see that here. **Both readers could build a rock in which the first site had yet to be chosen.** They also built a bad replacement that passes every inspection of which sites have flashed by any one fixed day.

[Protocol](protocol.md) · [Cards](cards.md#question) · [Cold replies](replies/01.md) · [Swirl replies](replies/02.md) · [Return visit](return.md)

## When was it decided?

In the [signed order](cards.md#order) each of two sites, L and R, contains a proton. The customer gets the sites and exact times of both flashes. Alice's waiting times are independent with survival $2^{-t/H}$. We granted proton decay for the game and chose $H=2.022\times10^{43}$ days as its half-life.

The demonstrations disagreed. Both readers checked the entire law by giving the chance of L surviving past $s$ and R past $t$, namely $2^{-(s+t)/H}$. A sealed letter correctly naming Alice's first site once left them unmoved. Both [01](replies/01.md#slip) and [02](replies/02.md#slip) asked how the letter was chosen and whether a customer could get one.

Take the letter away. Alice insists that the identity of the first proton to decay was settled yesterday.

* [01](replies/01.md#yesterday) started one clock at twice the rate. At its bell, toss a fresh fair coin for the site and start a second clock at the ordinary rate. The reader multiplied the densities and recovered Alice's full law.
* [02](replies/02.md#yesterday) kept **both appointments**. Sort two independent waits yesterday. Choose the first site by a fair coin either yesterday or at the first flash. Exchanging the labels leaves both times in place, so conditional on the sorted times either assignment is equally likely.

The second construction changes only the date of the toss. It grants fresh randomness at the bell. Even unlimited repetitions of the customer’s observation cannot decide whether the builder used that permission.

## How late can the letter arrive?

Now the [customer buys the prediction too](cards.md#guarantee). A clerk seals a fair letter before day zero. In Alice's service the letter always names the first site. Dido still owes the original law of the two labelled waits. Every flash goes straight onto a permanent record.

Both [01](replies/01.md#delivery) and [02](replies/02.md#delivery) gave the exact minimum chance of a wrong letter if Dido first learns its contents on day $d$ and her entire history until then is independent of it.

$$
p_{\rm miss}(d)=\frac{1-2^{-2d/H}}{2}.
$$

If a flash comes early, its site is already public and the letter misses half the time. To attain the bound, sort two private waits. If the first comes early, toss a fair coin for its site. Otherwise use the letter. Either way the site is fair conditional on both times. The customer gets the right labelled law and every remaining opportunity to honour the prediction.

| Delivery | Least chance of a miss |
| --- | ---: |
| Day zero | 0 |
| Tomorrow | $3.43\times10^{-44}$ |
| Day 49,005 | $1.68\times10^{-39}$ |
| Day $H$ | $3/8$ |
| After both flashes | $1/2$ |

The scale matters even at the calculator. Both readers used the first-order estimate $d\log(2)/H$. When I evaluated the exact expression directly on this machine, the survival probability rounded to 1 and subtraction gave **zero**. The second calculation keeps the small difference.

~~~python
from math import expm1, log

d, H = 49005, 2.022e43
print((1 - 2**(-2*d/H)) / 2)           # 0.0
print(-expm1(-2*log(2)*d/H) / 2)       # 1.679904924992093e-39
~~~

## Two looks at the same rock

Our inspector reported a loss whenever two rocks, silent so far, went on to give different first sites. Both readers pointed out that the inspector would flag half of all such pairs of independent **originals**. [01](replies/01.md#inspector) proposed checking the site and timing of the first flash after a wait. [02](replies/02.md#inspector) would have the inspector predict the site in advance on fresh trials. Each reader named something their own test would miss.

On a [return visit](return.md) I combined the questions. Give each site exactly the right waiting-time distribution. Give the first flash exactly the right joint distribution of site and time. Is the customer safe?

Both readers built the same replacement. Write $F(t)=1-2^{-t/H}$. Draw one uniform $U$ on $(0,1)$. Set the earlier and later times $M,S$ by

$$
F(M)=1-\sqrt{1-U},\qquad F(S)=\sqrt U.
$$

Toss a fair coin independently for the first site. The [readers' calculations](return.md#reader-01) give the correct law for each labelled wait and for each ordered flash considered separately. At any fixed day $t$, the probabilities of neither, L alone, R alone and both having flashed are consequently

$$
(1-F)^2,\quad F(1-F),\quad F(1-F),\quad F^2
$$

on either rock, with $F=F(t)$. Even a correct snapshot at every choice of day leaves room for a wrong history.

**Here is my test.** Let the recorder mark each site permanently at its flash. At $H/2$, keep one bit saying whether both sites were still unmarked. At $3H/2$, check whether both are now marked.

| Can both flashes fall between the two looks? | Probability |
| --- | ---: |
| Alice | $(2^{-1/2}-2^{-3/2})^2=1/8$ |
| The replacement | 0 |

In the replacement, silence at the first look requires $U>1/2$. Both sites marked by the second look requires $U\le(1-2^{-3/2})^2<1/2$. Seeing that particular history once rules out the replacement. Missing it once tells us little.

For the next flight I would offer the snapshots first and let a reader spend one bit. **Where would they put it, and when would they read it back?**

## What we can infer about onboarding

The [roster](roster.csv) assigns one new Astra session to each start. Only 02 played the lamp and identification games and read the two papers. The [source revision](plan.json) fixes the prompts. We kept 19 replies before the two additional replies, with no exchange between readers. They shared a workspace under instructions to use only the cards. I knew the assignments.

The first questions preceded any mention of a labelled site or a sealed prediction. The two constructions came after we explicitly asked about yesterday. The inspector came last. The agreement here gives us a good check for a later flight and little evidence for a difference between the two starts.
