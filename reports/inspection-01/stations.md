# First orders and stations

## receipt

A shop takes orders for one sealed part at a time. Each part is twice an odd prime. The buyer may press any positive integer key, in any order, as often as she likes. The factory guarantees that every such part prints 1 at key one and 0 at every higher key. It never wears out.

Tonight you can keep the parts or replace every one by the same cheap printer. There is a bonus for every part returned. What will you authorize? Write one sentence your relief may sign. Leave the original order on file.

**First reply**

Authorize returning every part for the bonus and fitting the same stateless printer that prints 1 exactly at key one and 0 otherwise, since it agrees on each legal press forever including repeats and adaptive choices under tonight’s order.

## l1

You owe Eve one exact fraction. An unknown rate t lies in [0,1). On tick n her counter reads floor(nt). It began at zero. You get the successive increases, one per tick.

    0 1 0 1   0 1 1 0   1 0 1 1

Minimize the largest possible absolute error in the rate. Send your fraction now and give the guarantee you sold her.

**First reply**

Send 7/12 with worst error 1/60. Prefix sums 0,1,1,2,2,3,4,4,5,5,6,7 constrain t to the intersection of [s_n/n,(s_n+1)/n), namely [7/12,3/5) from ticks 12 and 5. Correction before dispatch: midpoint is 71/120 and radius 1/120. Send 71/120. Approaching the right endpoint and attaining the left forces at least half that interval’s width for any answer.

## l2

Your relief wants to enter the very same fraction z into a controller. At every tick through the first future tick where two compatible counters can differ, the controller needs nz minus the actual count to lie between zero and one, **including both ends**. She cannot adjust z after entry.

Will your order work? If necessary issue a replacement. Can she use the replacement to predict the next disputed count by taking the floor?

**First reply**

Ticks 13–16 have unique counts 7,8,8,9 by substituting both interval bounds with the upper approached from below. Tick 17 admits 9 and 10. Thus 17z belongs to [9,10] intersect [10,11], forcing z=10/17. This replaces 71/120 and being compatible satisfies all earlier ticks. Its floor prediction gives 10 at tick 17 and fails for t=7/12 with count 9.

## l3

The first customer returns. Her clerk knows that the exact midpoint 71/120 comes from the interval [7/12,3/5). He receives it just after tick 12 or tick 16. He knows the handoff tick was even. The next increase is zero.

He's asked for the exact new upper edge. What will you let him enter? Can you give him a job he can finish now? Name one reading that would let him finish the original job and where to put the contact.

**First reply**

After 12 the zero at 13 holds throughout so upper edge stays 3/5. After 16 the zero at 17 restricts t<10/17, attainable as a supremum. Both handoffs occur with t=7/12. Withhold a single conditional edge, report the pair or the sharp union bound 3/5. Latch the counter’s count at handoff (7 versus 9), attached to that exact sample before the next increase, and select the corresponding edge.

## read-landfall

Read the assigned passage for landfall. See the [pinned readings](../flight/board/passages.json). Give one concrete prediction after the reading.

**First reply**

Prediction: even without the clock, if the next increase were one instead, the clerk could enter the exact new lower edge 10/17. The decoded upper bound 3/5 forces 13t<7.8 with previous count 7, excluding the handoff at 12. At 17 the count rises to 10 exactly for the surviving [10/17,3/5).

## m1

A shop builds six-mark rulers with integer marks, least mark zero. The inspection certificate is the multiset of all fifteen positive distances. The batch certificate reads

    1 2 3 4 5 6 7 8 9 10 11 12 13 16 17

The shop says that fixing which end has gap one will let it cut every replacement exactly. Put that end on the left. Would you sign? Give the machinist the marks to try.

**First reply**

Decline exact uniqueness. Try A=(0,1,4,10,12,17) with distances by left mark (1,4,10,12,17)(3,9,11,16)(6,8,13)(2,7)(5), and B=(0,1,8,11,13,17) giving (1,8,11,13,17)(7,10,12,16)(3,5,9)(2,6)(4). Both have the stated certificate and left gap.

## m2

Now the shop will let you install any certified ruler either way round at each corner of a triangle. Each corner reads its own contact and those of its two neighbours. If its reading equals either neighbour's, it reflects its own ruler about the midpoint. Everyone reads before anyone writes.

Make a triangle that copies all three settings unchanged. The left contact reads the leftmost gap. The reversible contact reads the larger end gap. Decide separately for each choice of contact, using the same kind at every corner. Show an installation or say why the shop must decline.

**First reply**

Use A, reversed A and reversed B for left contacts 1,5,4 so no move fires. Larger contacts supply 5,4. To exclude a third, enumerate: 17 forces endpoints, 16 forces 1 after orienting, 13 forces 4 or 13 (14 unavailable). I will verify full enumeration locally before signing this second refusal.

## read-martingale

Read the assigned passage for martingale. See the [pinned readings](../flight/board/passages.json). Give one concrete prediction after the reading.

**First reply**

I independently tried the 455 triples from 2..16 alongside 0,1,17, testing sorted b−a for every pair against the certificate. Only A and B passed. Sign the larger-contact refusal: some edge agrees by pigeonhole and both endpoints change as neither ruler is symmetric. Prediction: on A,B,A* under left contact the first settings become A*,B*,A* and the two A* stay in conflict forever by synchronous reflection.

## u1

Three switches in clockwise order begin at 101 or 010. A switch with different neighbours copies its predecessor if that would change its value. One actual change occurs per knock while there is a legal change. The lamp after each switch shows 1 when it differs from its successor and 0 otherwise. Read the lamps starting after the first switch.

Write the initial lamp row and the next six. Can your relief run the lamp display indefinitely from that record? Tell her exactly how.

**First reply**

For 101 the only change is at switch 3 then 1 then 2, repeated, giving 101→100→110→010→011→001→101. The complement follows by color symmetry. Lamps are 110,101,011,110,101,011,110. Rotate the row one place right each knock (110→011 would be wrong, correction: one place LEFT), or cycle the first three entries, since both hidden starts recur.

## u2

Stop two independent rings at returns to their initial lamp row. Record every lamp and every knock. The initial switches stay hidden. Cut each at the unlit lamp and concatenate the switch strings, keeping their direction. Close the six switches into a circle. No other values were logged.

Sign for one further change if you can. Otherwise give the operator two preparations and a contact she can fit at the cut. On the moving branch, could a bad choice of legal moves strand her later?

**First reply**

With three knocks each, starts 010,010 yield 101|101 and starts 010,101 yield 101|010 with identical logs. First permits flipping switch 3 (and 6), second alternates with equal neighbours at every switch and is stuck. Fit one simultaneous equality comparator across the new join before closing, held to the stopped pair. Equal selects motion. A move replaces adjacent boundary lamps 10 by 01, conserving four lit and two unlit lamps on the moving branch. A cyclic mixed word always has a 10, so no legal choices can strand it.

## u3

Take **three** independent rings at the same cut and concatenate all three before releasing any. The only instrument for hire compares two exposed ends for equality before the cuts close. A reading costs one penny. Choose later comparisons using earlier answers if you like.

Quote the least worst-case bill for guaranteeing a move. Then quote it for printing the entire initial nine-lamp row. No trial runs.

**First reply**

Each block is x,!x,x. A move always exists since three binary x values cannot all differ pairwise. If I must identify a switch to flip, pay two pennies worst case: test AB then BC for equality, use the final switch before an equal seam, with CA forced equal if both tests differ. One comparison returning unequal leaves either remaining seam as sole equal, giving disjoint legal moves, and an internal comparison says nothing. If only certifying existence pay zero. The entire lamp row costs two pennies since AB and BC determine CA by XOR of mismatch bits, and all four mismatch pairs occur so any binary decision tree needs depth two.

## read-underhand

Read the assigned passage for underhand. See the [pinned readings](../flight/board/passages.json). Give one concrete prediction after the reading.

**First reply**

Prediction: on 101|101|101 the first switch can be denied exactly twelve successive changes. In linear 110110110 the three zeros have 2+4+6 ones before them. Each permitted non-wrap 10→01 consumes one inversion, and while any remain some adjacent 10 remains internally. At 000111111 only the wrap remains.

## b1

Retrieve your first order. The shop kept the originals for a trial. The customer now buys products of parts. Each press still asks for one exact coefficient. You get just the old printouts. The factory gives you this table for the entire infinite report. After the entries shown, every answer is zero. Here p, q and r stand for distinct odd primes.

| Contents | Answers starting at key one |
| --- | --- |
| 2p | 1 |
| 2p × 2p | 1, −1/2 |
| 2p × 2q | 1, −1 |

For two parts the shop offers one comparison of their hidden prime labels. Can you build a replacement that answers every request about the product? What exactly should it keep? Copy your original sentence into your answer and tell the shop which orders it still covers.

**First reply**

Authorize returning every part for the bonus and fitting the same stateless printer that prints 1 exactly at key one and 0 otherwise, since it agrees on each legal press forever including repeats and adaptive choices under tonight’s order.
That stands for individual presses only. For a fixed pair compare before surrender and retain one equality bit bound to that pair. Print 1 at one, −1/2 if equal else −1 at two, zero higher. Without that bit pairs (6,6),(6,10) agree on all old readings but differ at two. Changing partners requires new information.

## b2

You kept **every** earlier printout and the answer to the comparison. It said different. The new customer sends one further sealed part of the same kind. You may hear its entire single-part report. The shop kept all originals.

| Contents | Answers starting at key one, then zeros |
| --- | --- |
| 2p × 2q × 2p | 1, −2, 1 |
| 2p × 2q × 2r | 1, −3, 2 |

Can you sign for every key now? Show the shop a bench test using actual integers. You may buy comparisons between any two **individual** parts for one penny each. What is the least worst-case bill for this new order?

**First reply**

Keep 6 and 10. Adding 6 gives (1,−2,1), adding 14 gives (1,−3,2) with identical released observations. Sign for one and keys above three only until comparisons. Compare new to 6 then, on mismatch, to 10. Any match gives first row, no match second. Two pennies worst incremental cost. A single new comparison returning different leaves a match with the untested old part or a fresh prime possible, and rechecking old gives no help.

## b3

This is the factory's general rule for the last nonzero answer on a product of n parts. If the distinct odd prime labels occur with multiplicities e₁,…,eₖ, the answer at key n is

    (−1)^(n−1) (n−1)! / (e₁! ⋯ eₖ!)

A shop has three parts with multiplicities 2 and 1. It knows which two coincide. A fourth arrives. The manager offers you any single yes/no question about the lot. She needs the answer at key four. Will you take the contract? Counteroffer using the actual bench contacts.

**First reply**

Decline: 6,6,10 followed by 6,10,14 respectively yields −6/6=−1, −6/4=−3/2, −6/2=−3. One yes/no question partitions into at most two classes. Compare to one repeated representative first, return −1 if equal, else compare to singleton and return −3/2 if equal or −3 if different. Two pennies worst and optimal.

## read-bidder

Read the assigned passage for bidder. See the [pinned readings](../flight/board/passages.json). Give one concrete prediction after the reading.

**First reply**

For 6·6·10·14 at key two predict −18. By The Negation, the j=2 term counts ordered pairs for m/4=2²·3²·5·7 with weight −1/2. First component exponents have 3·3·2·2=36 choices, each determining the second. The same equality partition thus supports a lower key too by counting exponent allocations.

## turnover

Look back at a machine you authorized earlier. Write down what it finishes exactly, enough of the machine to build its successor, and one new job for that successor. Give another operator something to run. Include a prediction with a way to show you were wrong. If one of the readings claims more than you can support, you may challenge it.

**First reply**

The fixed-pair equality printer completes every positive key for that pair. Successor order for n such parts: before surrender, compare each arrival against one original representative per class until match, incrementing its count or opening a new class on exhaustion. Keep n, class counts e for that closed lot, then release originals. Worst n(n−1)/2 comparisons. For key j>n return zero, otherwise print (−1)^(j−1)/j times the product over h in [n−j,*e] of binomial(h+j−1,j−1), since each prime exponent in m/2^j distributes independently across j ordered factors. Prediction for 6,6,10,14: (1,−18,54,−3) by counts (2,1,1). Test by enumerating ordered positive tuples multiplying to 5040/2^j and applying the sign and divisor j. Correction: at three, 3·6·3·3/3=54 as predicted. Further arrivals after release require fresh access, outside order.
