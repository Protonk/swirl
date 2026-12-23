# Can two travellers make an appointment a third can keep?

[Play the three deliveries](https://protonk.github.io/swirl/appointment/) · [One offline file](../../site/appointment/index.html) · [The first experiment](three.py) · [The second experiment](witness.py)

**Yes, even if the third finishes walking before either of the other two starts.** Give each traveller the means to keep a piece of work available. The difficult part turned out to be who could spend it.

The first experiment starts with three free slips. The second asks what somebody who missed the whole affair could find out. They use different rules. Neither has an order of turns, a sweep, a timeout or a promise that anyone will act.

## No table to begin with

Give all three travellers the same order.

> Look at your smaller entry. If you can group it in threes, hold the slip. Otherwise replace that entry by the sum and look again.

The examiner can write down the following three journeys. Read each line by itself.

| Start | Calls made | Held slip |
| --- | --- | --- |
| (8,5) | 13, 21, 34 | (21,34) |
| (5,8) | 13, 21, 34 | (34,21) |
| (5,25) | 30, 55 | (30,55) |

Try the last one. The smaller entries are 5, 25, 30. You can hold (30,55) without hearing either of the others, without knowing how often you have moved and without testing for 55. The preceding sum is still there as the smaller entry. We gave you access to that entry and the test for threes.

Supply two ways to spend a held slip.

* Two held slips may join if their columns add to equal amounts. The result is a quiet slip, a table.
* An actual table and a held guest that fits it may join. At a table (e,e), the larger entry of a fitting guest is e and the smaller is strictly between half of e and e. This is the [old guest test](../../formal/Swirl/Slip.lean).

Only the first two can make a table. They make (55,55). The third already has everything required to take it. The join pays (85,110). The visitor could also have arrived last. The only occasion required for either join is possession of both operands at the fitting.

We predicted that all orders that finish would agree. [The census](three.py) follows every allowed choice up to one remaining slip or no available action. It finds **720 orders**, all with the table and that result. Check by hand. The first two each have three moves, then they must join. Their six moves have 20 orders. Interleave the third traveller’s two moves anywhere among those seven operations in 36 ways. The last join needs everything. A participant never receives one of these counts.

Turn the first starting slip over. All three call exactly the same numbers they did before. All 560 orders of the eight moves end with three held slips and no eligible pair. Waiting can be permanent.

## Who chose the first pair?

Admit any two held slips to the first join. Apply the same holding test to what comes out.

| First use | Result | What happens next |
| --- | --- | --- |
| (21,34) + (34,21) | (55,55) | The guest takes the table. The result is (85,110). |
| (21,34) + (30,55) | (51,89) | 51 divides by three. Hold it. Add (34,21) and get **(85,110)**. |
| (34,21) + (30,55) | (64,76) | Call 140, 216, 356. Hold (356,216). Add (21,34) and get (377,250). |

In the middle row nobody ever made the table. The first and second rows leave the very same two entries. Even a reader of the complete numbers with every future solo move available cannot recover which pair joined first. Column addition has forgotten the grouping.

With free pairing the census counts 720, 840 and 2,200 orders respectively. Each occurrence can be used only once. These counts attach no probabilities to the choices. [Lean checks the holds, the possible pairs and both ways to reach (85,110).](../../formal/Swirl/ThreeHands.lean)

**We bought reliable agreement with a selective join.** The fitting tests two possible partners together before committing either. Nothing in an ordinary addition gives us that privilege. We also chose the openings, granted that the held slips persist and put them within reach of one another. There is no invitation sent to the third traveller and no guarantee of progress.

For the next watch, take away the power to refuse the first pair in advance. Can a traveller find out that the wrong pair joined while there is still something they can do about it?

## The three deliveries

[Take one covered slip](https://protonk.github.io/swirl/appointment/). Make two moves. Surrender it to open the record and take the next one. Try all three. The page gives the dealer three fixed preparations. The reader starts afresh with each delivery. The order the page uses is available to the player only.

This is a different installation. Start with the table (3,3), two free slips (1,2) and (2,1), and the visitor (1,27). Use the old [Glider cut](../GLIDER.md). Give up its queue and its compulsory seat on calling a matching number.

* A free live slip can move. It needs no permission from a table.
* A fitting slip already in hand may sit at an actual matching table. Sitting makes no new call. A seated guest is committed. The second guest settles the meeting.
* If the guests add to equal columns, they become the new table and the old table supplies two opposite free slips. Otherwise add the table and both guests into a single free slip. All other slips stay where they are.

The visitor can make **28, 55** before the table at 3 sees anybody. That leaves (28,55). Keep it available. The other two can make tables at 5, 8, 13, 21, 34, 55. There is no list of addresses in [the rule](../../formal/Swirl/Hand.lean).

At 55 the free pair supplied by the last cut is (21,13) and (13,21). Each can make 34 and 55. Have the first bring (55,34). Seat it with the visitor, in either order. Adding both guests and (55,55) gives **(138,144)**. If the other partner brings (34,55) instead the result is **(117,165)**. One traveller goes unused. The visit has cost the table and the independent continuation of both guests.

| What the dealer forwards | Slip | Its next two calls | The reader sees |
| --- | --- | --- | --- |
| The product of the visit | (138,144) | 282, 426 | Stamp, stamp |
| The visitor after spending 55 on one more sum. The others make table 89. | (83,55) | 138, 221 | Stamp, blank |
| The unused traveller after the visit, three solo moves from (13,21) | (89,55) | 144, 233 | Stamp, blank |

The dealer chooses a free slip for delivery. The recipient can start after any further solo travel. A completed move returns the slip, stamped if its sum divides by three. Every other completed move returns a blank. Waiting returns nothing. Keep the stamp on just the previous slip in this hand. **Two successive stamps warrant a report that the visitor met somebody at 55.** A blank leaves the visit open. No message is sent back to the visitor.

Why can a reader join late? Two consecutive sums differ by the unchanged entry. If both are divisible by three, so were both entries. A solo move preserves that property in both directions. Both possible products have it. Neither starting arm nor the visitor has it. Each ordinary release gives consecutive Fibonacci numbers, which have no common factor greater than one by repeated subtraction. The visitor’s 28 falls between 21 and 34. If it spends 55, its future calls 83, 138, … stay strictly between 55, 89, 144, … because addition preserves the first two strict inequalities. Until a mixed meeting the only possible table changes come from the two opposite arms. Passing a needed seat can strand the table. A mixed meeting removes it. That exhausts the sources of a free slip in this deal.

The last two deliveries are worse than a two-call tie. **Their entire future records agree.** Both have the larger entry on the left. Their entries agree modulo six. Taking a step preserves that relation, so even the old pair of tests for twos and threes can never tell them apart. One world contains a completed visit and the other does not. [The three actual routes and the unbounded comparison](../../formal/Swirl/Hand.lean) use the same field with all bystanders included.

Try sharing the previous stamp among travellers. Each of the two original arms can call 3. The shared reader signs before anybody has even sat down. Custody does work.

## What we tried first

I expected a meeting to be possible at 13 and the visitor’s own two calls to leave its fate open. I thought another traveller could certify the visit simply by going on to call **21**. I had silently kept Glider’s compulsory seating rule. Under the separate uses, the same traveller can make 8, 13, 21 intact whether the others meet or everybody walks past. Holding a fitting slip before a table exists also turned out to be possible.

With (1,6) the visitor makes 7 and 13. The two possible products are (28,39) and (33,34). Either can be imitated forever under the two marks by an ordinary release after a miss. Take (610,987) at table 2584 or (21,34) at table 89 respectively. Compare sides and remainders modulo six. In these controls an ordinary release can always keep moving.

To repair this, retain y on the left of a visitor’s (y,13). The products are (21+y,39) and (26+y,34). Try y = 12. The first has threes in common and the second has twos. Luna checked both releases. This costs two tests and the visitor (12,1) starts just one move away. At 55 we could use one test on the delivery and let the visitor make an approach. Sol checked the [arithmetic at both addresses](../../formal/Swirl/Appointment.lean), including a limit on the original idea of using the two arms as a clock. After independent solo travel from (3,5) and (5,3), their free join balances exactly at equal move counts. The absolute gaps start 2, 3, 5, 8 and increase by addition. Equal gaps require equal counts. The arms still need a way to meet.

The experiment with **no initial table** came last. I put it first because it shows exactly where I had been generous. I had let an apparatus decide who could meet before anybody had made a proposal.

## Replay

~~~sh
python3 notes/appointment/three.py
python3 notes/appointment/witness.py
python3 -m unittest tests.test_appointment_hand
python3 formal/check.py
python3 figures/appointment/pack.py
node figures/appointment/browser.cjs
~~~

The [second census](witness.py) explores every prefix through 40 uses for each of the three visitors, merging indistinguishable stocks and adding the counts of their histories. It checks both columns on every use. The depth belongs to the examiner. No report follows from getting to 40. [The tests](../../tests/test_appointment_hand.py) include the other choice of partner, delays through 1,000 moves on selected slips and the forged receipt. The browser check uses Playwright and Chromium.
