# Keep the hand in the record

**Make the right to combine two observations something the players can build.** A receiver can sometimes tell what happened in two hands without being able to say who sent each reply. In the four-mark game below, requiring four distinct two-mark signals makes that job impossible. In another game, even the complete numbers leave us guessing who took which slip.

We would start each investigation by naming the decision, the record the receiver actually gets and the work that must still be possible.

## A collision and a boundary

In the free move game, joining $(5,10)$ with the quiet slip $(3,3)$ and then moving makes $(21,13)$. Moving $(8,10)$ first and then joining the same quiet spare also makes $(21,13)$. Both finished slips give the next two calls 34 and 55. The earlier call, on the move that accompanied the join, was 21 or 18 respectively. A worker can distinguish the order if she hears and keeps that earlier word with the finished slip. Pairing the 21 from the first hand with the second hand's finished slip gives a false verdict. The [earlier replay](earlier.md) derives this comparison for any positive quiet spare and specifies the two subsequent moves it costs.

## Two open hands

Return to [The Conditions of a Calculation](../../papers/the-conditions-of-a-calculation/the-conditions-of-a-calculation.md). In this game a slip stops when its smaller entry is divisible by three. Held slips can join by adding their corresponding entries. Unequal results clear of the hold can move by replacing the smaller entry with the sum.

Alice's held slip is $A=(21,34)$, Eve's is $E=(30,55)$, and their joined slip is $J=(51,89)$. The original reserves are $P=(34,21)$ and $Q=(55,30)$. An intake reader sees one covered arrival and answers whether its larger entry is odd. With a yes, the payer sends $P$ to help either E or J. With a no, the payer joins $P$ and $Q$ to help A.

Now allow two hands, each with its own reserve supply and an assigned extra held slip. We call these extra slips tags. Sol's first proposal was to add a quiet slip after payment. The paid hand was already moving, so the proposed join was illegal. Instead the payer joins a held tag to the chosen payment before the payment meets the incoming slip. Both joins must be legal under the hold rule.

At each of two successful ordinary moves a local reader sends a single bit, the parity of the sum just spoken. Zero means even and one means odd. There is no label on an individual bit.

The [paid-hand replay](marks.py) uses tags $(9,3)$ and $(12,6)$. Suppose both intake answers were yes. Each hand could have received E or J, independently. We want to know which arrival each hand received. Write JE when the first received J and the second E.

| Assigned tag | E | J |
|---|---|---|
| $(9,3)$ | 01 | 10 |
| $(12,6)$ | 00 | 11 |

A receiver who gets each two-bit packet separately can identify the tag and the verdict. An unlabelled stream of individual bits can conceal the assignment. The stream `0100` can come from EE, with the first hand's `01` followed by the second hand's `00`. It can also come from JE, with the second hand's first 0, then the first hand's `10`, then the second hand's remaining 0. Both respect the order of each sender's two moves. This is a collision despite the physical tags and despite delivery of all four fresh marks.

Change what the reader hears. The exact first calls are 152 and 207 for E and J with the first tag, and 158 and 213 for E and J with the second. A receiver of an exact first word can identify the tag and verdict in this preparation. The second call is unnecessary.

## A different code, the same question

Changing just the first tag to $(60,6)$ lets the receiver identify both hands' verdicts without pairing the bits. All four preparations use legal held joins and permit the two ordinary moves.

| Tag | Arrival | Paid slip | After first move | After second move | Marks |
|---|---|---|---|---|---|
| $(60,6)$ | E | $(124,82)$ | $(124,206)$ | $(330,206)$ | 00 |
| $(60,6)$ | J | $(145,116)$ | $(145,261)$ | $(406,261)$ | 10 |
| $(12,6)$ | E | $(76,82)$ | $(158,82)$ | $(158,240)$ | 00 |
| $(12,6)$ | J | $(97,116)$ | $(213,116)$ | $(213,329)$ | 11 |

For instance, the first hand joins $(34,21)$ to $(60,6)$, making $(94,27)$. The smaller entry 27 permits the next join. Add J to get $(145,116)$. The hand calls 261, then 406. One is odd. On J the other hand produces two odd calls. On E both hands produce only even calls. The total number of ones gives the verdicts in the order of the assigned tags.

| Ones | Outcome |
|---:|---|
| 0 | EE |
| 1 | JE |
| 2 | EJ |
| 3 | JJ |

The [four-mark test](four.py) checks all 256 assignments of length-two binary words to two hands, each of which can receive E or J. It checks every order-preserving shuffle. Thirty-two assignments distinguish all four outcomes. They are exactly those for which one hand's two possible codes differ in their number of ones by 1, and the other's differ by 2. None uses four distinct codes. In our working example an individual zero does not identify a sender, while the completed record identifies both verdicts. This withdraws the broad claim that the receiver has to identify each report to recover the two verdicts.

Who tells the receiver when to count? Give each hand permission to send only its first two marks, one per move. Give the receiver a place to tally arrivals and ones. If each mark can arrive at most once and only these two hands can send, the fourth arrival itself certifies two from each. The receiver may wait forever. Two fresh zeros at the start still fit EE, JE and EJ.

Some answers arrive sooner. A single 1 establishes that some hand received J. Two fresh ones establish that the second hand received J. Three establish that both did, even with the last zero still on its way.

**Three zeros can settle it too.** Suppose each hand's second mark can reach us only after its first. Three zeros at the start require a zero from each hand. On J, either hand would have sent a one first. We can sign for EE. Allow a second mark to overtake a first and JE can also deliver three zeros before its one. The verdict after four fresh arrivals survives this change.

Redelivery can defeat even a completed-looking record. A genuine JE stream `1000` can be turned into the five-mark stream `11000` by replaying its first 1. The prefix `1100` looks like a valid EJ record while a genuine zero remains due. Counting four messages is insufficient when arrivals can be replayed. A completion signal alone also cannot certify freshness unless it establishes that the counted marks belong to four distinct actual events.

## Shared material

The two per-hand preparations above use separate reserves. Return to the first two tags $(9,3),(12,6)$ and allow A again. The [shared-pool replay](marks.py) checks what happens with only one copy each of $P,Q$. Under the original payment rule, both hands can make the promised first ordinary move in zero of 18 cases covering all nine ordered origin pairs and both orders of expenditure. Every choice needs $P$, and the first hand spends it.

One case shows the physical failure. A arrives first with tag $(9,3)$, spends both $P$ and $Q$, and produces $(119,88)$, which calls 207. If E arrives next, its remaining tag $(12,6)$ can join it to make $(42,61)$. That result is held and there is no free operand left to help it. A correct verdict from the first hand cannot make the second move possible.

With the same shared supplies, reserving $P$ for the first tag and $Q$ for the second enables one ordinary move on each hand in all 18 cases. Nobody needs to read the arrival to choose a payment. The slips we added to identify the hands have changed what we must learn to keep them moving. The original question of identifying a join from the replies needs a separate check.

## A shared tray with the original stock

Restore both copies of $P,Q$ and put the two tags in a shared tray. The first arriving hand takes $(9,3)$. The other takes $(12,6)$. The payer knows the intended allocation and the intake answers. The tray gives no report of which hand visited first.

Both hands can finish their two moves. Yet an intended EJ assignment with the second hand taking the first tag gives the same complete deliveries *by actual tag* as an intended JE assignment in which the first hand takes the first tag. In both cases the odd tag acts on J and the even tag on E. The respective final slips after two moves are $(207,320)$ and $(158,240)$. The two intake answers are yes, the intended payment for each is $P$, and the prepared, spent and unused reserve-and-tag totals are 310, 140 and 170. The exact words and the actual tagged slips agree as well.

The script compares the 18 origin/order histories, obtaining 13 different records, two of which conceal different assignments of the original arrivals. This is a failure of attribution without a failure of work, on the same material stock. An observer with a record of who took the tag could distinguish the histories. Knowing what the tags do cannot supply that missing event.

## What to carry forward

We would test the public record and the work together. Some questions need association of a particular report with a particular operation. Others can be answered from an aggregate, even if the authorship of individual reports remains unknown. The required evidence depends on the decision. We should account for the actual handoffs, reserve consumption, fresh observations and any permission to wait for completion. We should also check whether a larger observation, such as the exact number already spoken, supplies the answer without further calls.

Run both replays from the repository root.

~~~sh
python3 notes/two-hands/marks.py
python3 notes/two-hands/four.py
~~~

**What could the first hand do with its first reply that makes it impossible for the second to arrive ahead of it?** In [the receipt that holds the hand](live.md), the next addition requires the actual slip lodged with the unread mark. Try to give the receiver the right to act on the third zero. Let the sender repeat a report. Which object can be copied, which is spent, and what can the receiver still do?
