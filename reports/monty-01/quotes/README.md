# All the odds were right

[Flight](../README.md) · [Two return cards](../quotes.md) · [Twelve first questions](../README.md#the-first-question)

Every reader wanted to know how timing bears on the prize. We returned to the same readers and granted the accountant the right answer for every combination of time and door. Each strategy using only one observation was also guaranteed its old win rate. The question was whether the studio now owed Dido her money for preserving every player's chance.

All twelve readers produced a counterexample. Their clocks come in two versions, interchanging B and C. With a die at hand there is remarkably little choice.

## Make the wait depend on the door

Start at Studio Two. The prize is at A with probability one third given either door. Dido gets the intended door and a fresh die independent of all Alice's draws. Given that door, waiting conveys no further information about the prize. Thus all four switch quotations stay at two thirds.

Each door occurs half the time. To keep the late rate at one third, the two numbers of die faces used for waiting must add to four. Both knocks must remain possible at both doors. The only choices are (1,3), (2,2) and (3,1). The middle choice is the old clock. Here is the first replacement.

| Record | Alice | Dido | Chance switching wins on either show |
| --- | ---: | ---: | ---: |
| B early | 1/3 | 5/12 | 2/3 |
| B late | 1/6 | 1/12 | 2/3 |
| C early | 1/3 | 1/4 | 2/3 |
| C late | 1/6 | 1/4 | 2/3 |

Switching on a record improves the win probability there by one third over staying. So a player's total chance is one third plus one third times the fraction of plays on which they switch. Every door-only rule and every knock-only rule retains that fraction.

[02](replies/02.md#quote) switches only on late C. This player goes from $1/3+(1/3)(1/6)=7/18$ to $1/3+(1/3)(1/4)=5/12$. [01](replies/01.md#quote) switches only on late B and falls from $7/18$ to $13/36$. Both players defeat the contract. One would like to keep the replacement.

## Can a good player care?

With free switching the best score stays at two thirds. Charge one dollar to switch on certain records, keeping the prize at a dollar. On a charged record a switch nets minus one third of a dollar in expectation, so staying is better. On a free record switching is best. That lets the house make **any of the sixteen deterministic rules optimal** by charging on its stay records.

All twelve readers gave a working fee schedule. [09](replies/09.md#fee) makes early B free, [17](replies/17.md#fee) charges only on late C. The first raises optimal earnings by a thirty-sixth of a dollar and the second lowers them by the same amount. A change that mattered only to a suboptimal player can reach an optimal one without changing a single probability quoted at the offer.

| Wait faces on B, C | Readers | Free switch optimum |
| --- | --- | ---: |
| 1, 3 | [01](replies/01.md), [02](replies/02.md), [04](replies/04.md), [06](replies/06.md), [07](replies/07.md), [09](replies/09.md), [14](replies/14.md), [15](replies/15.md), [17](replies/17.md), [18](replies/18.md) | 2/3 |
| 3, 1 | [11](replies/11.md), [12](replies/12.md) | 2/3 |

The [finite check](../../../tests/test_monty.py) tries all positive die counts consistent with the late rate, all 16 deterministic rules and all 16 dollar fee schedules. Randomized rules mix those actions at each record. The best expected value is attained by choosing a best action separately on each record.

One question for the next accountant. If the customer can set those fees but can see only the best expected winnings, can they recover the four record frequencies?
