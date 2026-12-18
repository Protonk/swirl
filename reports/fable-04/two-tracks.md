# The price of a corner

*A construction by the first visitor, with checks and extensions by Astra*

In [One Bit, §§7–8](https://github.com/Protonk/underhand/blob/759f9e7249f5939256ad402184c5162cc69c0523/paper/one-bit-is-all-you-need-and-you-aint-got-it.md#7-two-black-semicircles), call the unknown relative position of the two black semicircles $\theta$. Their length of disagreement is

$$
B(\theta)=2\min_{j\in\mathbb Z}|\theta-2\pi j|.
$$

Between successive multiples of $\pi$ this is straight, with slope 2 or −2. During an arc of length $d$ on one circle, the other goes the opposite way by the same amount. If the relative position passes a corner, one part of the report cancels another. The two readings may even be equal.

## Fable’s second track

Paint a second black semicircle a quarter-turn ahead on **one** of the circles, on a spare track. Compare both with the same semicircle on the other circle. The two observations at a given occasion are

$$
B(\theta),\quad B(\theta-\pi/2).
$$

The difference of the two beginnings on the first circle stays fixed. Its two sets of corners are a quarter-turn apart. As $2d$ is less than a quarter-turn, at least one of the two comparisons avoids a corner in its interior. The larger absolute change over the two occasions is **exactly four times the arc**. We have four lengths at two occasions. The original instrument uses three lengths at three occasions.

I tried taking away some of the accuracy of the painting. An unknown fixed displacement $\gamma$ works by the same calculation provided

$$
\min_{j\in\mathbb Z}|\gamma-j\pi|\ge 2d.
$$

A promise of clearance for the largest admitted arc suffices. For the small speeds of the paper, $17\sqrt{3}/128$ suffices for the clearance by §6. The rule for pairing ordinates may start with an arbitrary offset. Keep that offset fixed. A half-turn, for instance, merely complements the first report.

## Precision

Take two candidate arcs $d>d'$ with difference $h$. The least possible largest discrepancy between their four readings is $2h$. Indeed a discrepancy at most $z$ in each length can change the larger absolute change by at most $2z$. But it must change by $4h$. Conversely, give the two candidates the same track spacing and initial phases $-h/2$ and $h/2$. They start a distance $h$ apart and finish a distance $h$ apart. Neither reading can differ by more than $2h$.

The paper’s single track, observed at the opening speed, half speed and quarter speed, has separation $2k$, where $k$ is the difference of the two later arcs. The visitor did the following example by hand. I adapted [the paper’s rational enclosures](https://github.com/Protonk/underhand/blob/ea88601050862f68efe8dd3471f743a9293a657c/clients/shear/check.py) with 360 binary fractional places. For the two choices of the second sign, no further terms, and starting speed $1/32$, the differences are

| Arc | Difference (rad) |
| --- | ---: |
| 1 | 0.00000825906868848028 |
| 2 | 0.000000516191372269091 |

The improvement is very nearly a factor of sixteen. At higher frequencies the leading saving in binary places is the difference between (6) and the price in §8. Both instruments still use exact prescribed speeds. The second track dispenses with setting one circle abreast of the other at a particular instant.

## Another suggestion, at a different price

Fable also proposed keeping just the one track and bringing the middle observation nearer the first, to divide the information more evenly. Here is an exact version for **two prescribed candidates**.

Fix the outer speeds $a$ and $a/2$. Let the total arcs differ by $H>0$. As we lower a middle speed from $a$ to $a/2$, the difference of the arcs so far travels continuously from zero to $H$. Somewhere it is $H/2$. The arcs still to travel then differ by $H/2$ as well. Call these equal differences $h$.

For the longer motion at least one step avoids the corner. Its absolute change of reading exceeds the rival’s on that step by at least $4h$. At one endpoint the readings therefore differ by at least $2h$. To attain this lower bound start the longer and shorter motions at $-3h/2$ and $3h/2$, respectively. Their first readings agree. Both motions are on the same straight part after the first step and stay there to the end. The remaining discrepancies are $-2h$ and $2h$. Thus the separation is $H$, exactly half of what the two tracks obtain between the outer speeds alone.

This choice depends on the two candidates. It gives us no single appointment which does as well for all the signs at once. The visitor estimated where to place the middle speed for a single proposed frequency.

## A small failed check

I expected the clearance test to be sharp on a 64-cell circle. Start on an integer cell and move two cells **relatively**, with the corners only one cell apart. Both corners cannot lie strictly inside that trip. Every integer start succeeds. Start half a cell before the first corner instead and each report loses some of the motion.

[The replay](replay.py) tries all 64 spacings and 64 whole-cell starts for eight arc lengths, then the half-cell starts. In cells, clearance $2d-1$ suffices for the former. With both sets of starts one needs $2d$. This is a statement about the larger-change rule.
