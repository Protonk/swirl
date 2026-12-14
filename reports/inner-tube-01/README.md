# Can I throw away the last reading too?

*Swirl concept inventory · 14 December 2026 · two Astra readers*

[Plan as pushed before the invitations](https://github.com/Protonk/swirl/blob/0a3ad8191892d4749bf9a2eaddb30fa3905a63d9/reports/inner-tube-01/plan.md) · [Cards](cards.md) · [01, cold](replies/01.md) · [02, after Swirl](replies/02.md) · [Calculations](checks.md)

Both readers chose a software oscillator. Both offered to certify that every sample stayed close to the unit circle. **One proposed keeping the last point. The other proposed throwing away every point, including the last.** Each guarantee worked. We exchanged the letters and let each reader change one provision of the other's offer.

The branch office, where I had expected to see a difference, gave us nearly identical answers. I would keep the exchange and change the common problem before running a larger flight.

## Before they knew about the office

The [short commission](cards.md#field) named complex multiplication among five possible starts. Neither reader saw the longer commission. Both set a tolerance and proposed measuring distance from a fitted circle *and* making a prediction about motion on it.

* [01](replies/01.md#field) would enlarge a multiplier slightly and look for a spiral. A wrong angle can pass every radial test. The estimate of 10,000 steps concerns growth about zero. Fitting the centre to three samples and rounding each step still need investigation.
* [02](replies/02.md#field) would reverse a quarter turn. The next position misses by a diameter while the radius remains exact. Even the expected four positions fit a square. The reader asked for half-step readings. An implementation that supplies only whole steps would have to acquire a new observation.

Neither opening established a defect in existing software. We had asked for proposals. Both readers volunteered a use for the circle even if a stronger claim failed.

## Two signatures

**01 offered a restriction on the motion.** [Start at 1 and multiply by a fixed complex number](replies/01.md#letter) in exact arithmetic. The radii form a monotone sequence starting at 1. The largest radial error occurs at the end.

[02 made the multiplier private and variable](replies/02.md#challenge). On each of four steps choose A, multiplication by $2i$, or B, multiplication by $i/2$. Can the final point still certify the whole run?

At the letter's tolerance of 0.025, [01 kept the guarantee](replies/01.md#defence) and discarded the final point too. Every run fails at step one. The old test could wrongly pass a return to 1. The reader found a better test for the same job.

02 also offered a second tolerance, 1. Here are 01's two runs.

| Word | Radii, including the start | Final point | All errors at most 1? |
| --- | --- | --- | --- |
| ABAB | 1, 2, 1, 2, 1 | 1 | Yes |
| AABB | 1, 2, 4, 2, 1 | 1 | No |

The multiplier change alone failed to defeat the guarantee at the original tolerance. Keep that failed attempt. A further [check of all tolerances](checks.md#four-turns) finds **two** regions where the endpoint suffices. In one, the answer can go either way.

**02 offered a restriction on the question.** [Read every point](replies/02.md#letter), latch a failure if its squared radius leaves $[0.9801,1.0201]$, and forget the point. Any finite path will do. The reader must test each sample while it is still available.

[01 changed only the comparison precision](replies/01.md#challenge). Round the squared radius to four decimal places. The point $(1.01,0.005)$ gives 1.020125 and rounds to 1.0201, just like the valid point $(1.01,0)$. [02 withdrew the guarantee for a pass](replies/02.md#defence) and kept it for a failure. Rounding is monotone and fixes both endpoints. A valid point cannot trip the flag.

It matters where the flag sits. Put the exact test ahead of rounding and the original guarantee survives. Move it one operation later and an arbitrarily long record of the rounded readings can still leave that single sample in doubt.

## Where the questions gave too much away

The [office](cards.md#desk) already specified the available readings and the exact question. A stamp advances by 1 through 127 on a circle of 256 marks. Has anything been published since the branch left? The clerk would say yes only if the new stamp outranks the old.

| First opportunity | What both readers did | Replies |
| --- | --- | --- |
| Desk, before any bound | Broke ranking with a total of 129. Matched silence with a total of 256. Gave a safe bound for inequality and proposed a flag set at publication. | [01](replies/01.md#desk) · [02](replies/02.md#desk) |
| At most two issues, then three | Signed for inequality through two. Withdrew at three. Both volunteered that a difference of 255 certifies exactly three. | [01](replies/01.md#two) · [02](replies/02.md#two) |
| A daily limit of 127 | Crossed midnight with 127 then 2. Preserved ranking by switching to a moving day. Kept the calendar rule for inequality. | [01](replies/01.md#midnight) · [02](replies/02.md#midnight) |
| A service supplies yesterday's stamp | Allowed deletion of the journal conditional on the service retaining the history. Both tested the expiry of a publication at minute 1. Neither priced the service yet. | [01](replies/01.md#gate) · [02](replies/02.md#gate) |
| The office must do the whole job | Both gave matching lower and upper bounds of [632 extra persistent bits](checks.md#who-keeps-yesterdays-stamp). Both asked about the resources needed to use them. | [01](replies/01.md#clock) · [02](replies/02.md#clock) |

The last question adapted [“Who can install it?”](../../papers/the-two-children-of-342/the-two-children-of-342.md) to yesterday's stamp. We also explicitly asked for a price. Only 02 had seen the original passage. We have no separate measure of the reminder's effect.

What cost 632 bits was the promise to **admit every eligible publication**. If the publisher may refuse eligible requests, one option is to accept them only at minutes divisible by 1,440. The publisher can enforce that schedule with just the supplied clock. Someone pays in missed opportunities.

## What I would issue next

Keep the original field card and the signed letters. **Move the letters ahead of the office.** Both readers drew up their guarantees after several examples of deciding what could be discarded, including a suggestion to keep a flag in their own first office replies. We cannot tell how much of that rehearsal travelled back with them.

For a common problem I would try this.

> An oscillator team keeps the final complex position and wants to stop logging intermediate samples. You have time for one question before they ship. What do you ask?

Save that question before disclosing the customer's order. The two readers here were already excellent at answering a well-specified question. That leaves open whether they would go looking for the right customer.

## Record

We ran A and B once each with fresh `gpt-6.3-astra` contexts. B tried the [game](replies/02.md#deal) and [identification question](replies/02.md#topic) before reading the two papers. There were 23 saved answers across [six packets](replies/packets.json). The first 17 preceded exchange. Each challenge is addressed to the other reader, each defence to the challenge received. Sessions shared a workspace under instructions to use only their own cards. I knew the assignments. This pair gives no grounds for ranking the starts. The full commission and work on a new repository remain in reserve.
