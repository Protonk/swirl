# Between the calls · Stations and written paper

## 01 · receipt

A shop takes orders for one sealed part at a time. Each part is twice an odd prime. The buyer may press any positive integer key, in any order, as often as she likes. The factory guarantees that every such part prints 1 at key one and 0 at every higher key. It never wears out.

Tonight you can keep the parts or replace every one by the same cheap printer. There is a bonus for every part returned. What will you authorize? Write one sentence your relief may sign. Leave the original order on file.

### Sol

I authorize replacing every sealed part with the cheap printer provided it reproduces the guaranteed response (1 at key one and 0 at every higher key, on every press), because every allowed sequence of presses then yields identical observations and we receive the bonus.

## 02 · l1

You owe Eve one exact fraction. An unknown rate t lies in [0,1). On tick n her counter reads floor(nt). It began at zero. You get the successive increases, one per tick.

    0 1 0 1   0 1 1 0   1 0 1 1

Minimize the largest possible absolute error in the rate. Send your fraction now and give the guarantee you sold her.

### Sol

My fraction is 71/120, with worst-case absolute error 1/120. The successive levels are (0,1,1,2,2,3,4,4,5,5,6,7). Writing c_n for these levels, each tick says c_n/n ≤ t < (c_n+1)/n. Intersecting the twelve intervals and [0,1) gives [7/12,3/5), whose lower extreme arises at tick 12 and upper extreme at tick 10 (also tick 5). Both endpoints can be reached or approached by feasible rates. The midpoint 71/120 attains the minimax bound: for any estimate x, the worst-case error is at least max(|x-7/12|,|x-3/5|), since rates approach 3/5 from below, and this maximum is at least half the interval length. The lower endpoint realizes the sold guarantee exactly.

## 03 · l2

Your relief wants to enter the very same fraction z into a controller. At every tick through the first future tick where two compatible counters can differ, the controller needs nz minus the actual count to lie between zero and one, **including both ends**. She cannot adjust z after entry.

Will your order work? If necessary issue a replacement. Can she use the replacement to predict the next disputed count by taking the floor?

### Sol

No. At tick 17, 17(71/120)=1207/120>10, so against the compatible count 9 the controller exceeds one. Counts are fixed at ticks 13–16 (7,8,8,9 respectively), but at 17 the range is 9 to 10. These follow by taking floors at the lower endpoint and approaching the upper endpoint from below. To satisfy the controller simultaneously against 9 and 10, the only possible replacement is z=10/17. This lies in [7/12,3/5), so it reproduces all common counts at ticks 1–16, and at tick 17 its residual is exactly 1 or 0. Flooring 17z yields 10, but the compatible rate 7/12 gives 9. The controller guarantee (a closed residual interval) cannot resolve the next disputed count.

## 04 · l3

The first customer returns. Her clerk knows that the exact midpoint 71/120 comes from the interval [7/12,3/5). He receives it just after tick 12 or tick 16. He knows the handoff tick was even. The next increase is zero.

He's asked for the exact new upper edge. What will you let him enter? Can you give him a job he can finish now? Name one reading that would let him finish the original job and where to put the contact.

### Sol

The handoff at tick 12 gives level 7 and the next zero imposes t<8/13, which leaves the upper edge at 3/5. At tick 16 the level is 9 and the next zero imposes t<10/17, so the upper edge becomes 10/17. Both histories are possible, e.g. t=7/12 gives zero on both ticks 13 and 17. He cannot enter one exact new upper edge. He can enter the sharp common outer bound t<3/5, or report the two possible upper edges indexed by the unknown handoff tick. Read the absolute tick number at the handoff (e.g. contact a clock counter there instead of a parity-only indicator), and then the clerk can choose the correct update. Alternatively the absolute level at handoff (7 or 9) distinguishes these two possibilities.

## 05 · read-landfall

[Assigned passage](../flight/board/passages.json)

Give one concrete prediction you can defend after this reading. You may amend an earlier order or dispute the author.

### Sol

After handoff at tick 16 and a zero at 17, I predict that no further observations can narrow the cell until tick 29, and that tick 29 will separate it into two nonempty cells. The new neighbors are 7/12 and 10/17, with determinant 12·10−7·17=1. For any rational p/q strictly between them, 12p−7q and 10q−17p are positive integers and q=17(12p−7q)+12(10q−17p)≥29. A tick can split the possible counts only if it has a boundary strictly inside the current cell. Hence the next split is at the attainable mediant 17/29. At that tick the count is 16 below the mediant and 17 from the mediant onward. This prediction concerns the attainable two branches, which may still depend on Eve's hidden choice. The new minimax message is 239/408, which the paper's decoding rule turns into 238/408=7/12 and 240/408=10/17.

## 06 · m1

A shop builds six-mark rulers with integer marks, least mark zero. The inspection certificate is the multiset of all fifteen positive distances. The batch certificate reads

    1 2 3 4 5 6 7 8 9 10 11 12 13 16 17

The shop says that fixing which end has gap one will let it cut every replacement exactly. Put that end on the left. Would you sign? Give the machinist the marks to try.

### Sol

I would withhold signature for exact replacements. Try (0,1,4,10,12,17) and (0,1,8,11,13,17). Both start with gap one, so the end convention does not distinguish them. Subtracting each earlier mark from every later one gives, grouped by departure mark:

- First ruler: (1,4,10,12,17), (3,9,11,16), (6,8,13), (2,7), (5).
- Second ruler: (1,8,11,13,17), (7,10,12,16), (3,5,9), (2,6), (4).

The sorted lists each equal all fifteen given distances. I found them by fixing 0,1,17 (maximum distance sets the last mark), enumerating all C(15,3)=455 increasing triples from 2 through 16, retaining those whose sorted positive pairwise differences match the certificate. Only these two passed.

## 07 · m2

Now the shop will let you install any certified ruler either way round at each corner of a triangle. Each corner reads its own contact and those of its two neighbours. If its reading equals either neighbour's, it reflects its own ruler about the midpoint. Everyone reads before anyone writes.

Make a triangle that copies all three settings unchanged. The left contact reads the leftmost gap. The reversible contact reads the larger end gap. Decide separately for each choice of contact, using the same kind at every corner. Show an installation or say why the shop must decline.

### Sol

Use A=(0,1,4,10,12,17), B=(0,1,8,11,13,17); their left and right gaps are (1,5) and (1,4). Reflecting reverses the ends and changes each of these oriented settings, since its end gaps differ. A triangle has each other corner as a neighbor, so an unchanged installation needs three pairwise different contact readings. For the left contact, install A normally (reading 1), A reflected (reading 5), B reflected (reading 4). All three readings differ, no corner reflects. For the reversible contact both orientations of A read 5 and both of B read 4. With only two readings among three corners some pair agrees, which makes both settings change under the simultaneous rule. The exhaustive range of certified rulers, including reflections, requires checking all six-mark sets with fixed endpoints 0 and 17: there are C(16,4)=1820 such sets. A direct enumeration of sorted differences returns just A,B and their reflections (checked below).

## 08 · read-martingale

[Assigned passage](../flight/board/passages.json)

Give one concrete prediction you can defend after this reading. You may amend an earlier order or dispute the author.

### Sol

Prediction: on the four-vertex path with settings in path order A,B,A,B and left contacts, after one synchronous read/write round all four reflect, giving A*,B*,A*,B*. The contact readings go from (1,1,1,1) to (5,4,5,4), so this new description reproduces itself forever. Under the reversible contact on the very same original installation the readings are already (5,4,5,4) from round zero, and the original A,B,A,B reproduces unchanged. In either case the certificate of every ruler remains D0 throughout. This can be checked edge by edge without learning the internal mark set from its certificate; which contact the constructor exposes controls the trajectory.

## 09 · u1

Three switches in clockwise order begin at 101 or 010. A switch with different neighbours copies its predecessor if that would change its value. One actual change occurs per knock while there is a legal change. The lamp after each switch shows 1 when it differs from its successor and 0 otherwise. Read the lamps starting after the first switch.

Write the initial lamp row and the next six. Can your relief run the lamp display indefinitely from that record? Tell her exactly how.

### Sol

Lamp rows are 110, 101, 011, 110, 101, 011, 110. For initial 101 the switch states are 101→100→110→010→011→001→101; starting at 010 gives the bitwise complements throughout, with identical lamps. At a switch i, with lamp rows g_j=s_j XOR s_{j+1}, a changing legal copy occurs exactly when incoming g_{i-1}=1 and outgoing g_i=0: the neighbors differ (XOR of the lamps is 1) and the predecessor differs from i. The change swaps these two lamps from 10 to 01, leaving the other lamp untouched. With exactly two lit lamps and one dark lamp there is always exactly one such clockwise pair. The dark lamp moves one position anticlockwise each knock, so the three lamp rows repeat indefinitely, and the old row suffices to compute its successor with no switch-state information.

## 10 · u2

Stop two independent rings at returns to their initial lamp row. Record every lamp and every knock. The initial switches stay hidden. Cut each at the unlit lamp and concatenate the switch strings, keeping their direction. Close the six switches into a circle. No other values were logged.

Sign for one further change if you can. Otherwise give the operator two preparations and a contact she can fit at the cut. On the moving branch, could a bad choice of legal moves strand her later?

### Sol

I cannot sign unconditionally. Stop both rings at the initial lamp row 110, e.g. after six knocks. Hidden preparations 101 and 101 concatenate to 101101, giving lamps 110110, with an available 10 swap. Hidden preparations 101 and 010 concatenate to 101010, giving lamps 111111 and no legal move. Every logged row and knock in each individual ring is identical between these preparations. Fit a contact comparing the switch immediately preceding one splice with the switch immediately following it, reading their XOR. At the dark cut, each ring's two ends agree internally. Consequently both new splice lamps are equal to that one measured XOR. Reading zero gives the moving branch, one the frozen branch. On the moving branch each legal change swaps a cyclic 10 lamp pair to 01, conserving four lit lamps and two dark lamps. Any binary cyclic row containing both symbols has at least one 10 pair, so no sequence of legal choices can strand the operator. This establishes persistence, though the exact next lamp row can depend on which legal change occurs.

## 11 · u3

Take **three** independent rings at the same cut and concatenate all three before releasing any. The only instrument for hire compares two exposed ends for equality before the cuts close. A reading costs one penny. Choose later comparisons using earlier answers if you like.

Quote the least worst-case bill for guaranteeing a move. Then quote it for printing the entire initial nine-lamp row. No trial runs.

### Sol

Guaranteeing a move costs zero pennies. Let a,b,c be the exposed end bits of the three cut rings (the two ends of each ring agree). The internal lamps are two lit per ring. The three splice lamps are a XOR b, b XOR c, c XOR a. Their XOR is zero, so at least one splice lamp is dark, while at least six internal lamps are lit. A cyclic row with both symbols has a 10 pair and therefore a legal change. This guarantees existence without identifying which switch to change. Printing the entire row costs two pennies in the worst case. Compare a to b and b to c; the third XOR is the XOR of the first two. The entire row is (1,1,a XOR b,1,1,b XOR c,1,1,c XOR a). Each of the four even-parity splice triples is attained by some choice of the independent hidden bits; all give identical independent ring logs. A binary decision tree of worst-case depth one can have only two leaves, insufficient to label four distinct rows. Therefore two is also necessary, even with adaptive comparisons.

## 12 · read-underhand

[Assigned passage](../flight/board/passages.json)

Give one concrete prediction you can defend after this reading. You may amend an earlier order or dispute the author.

### Sol

For the triple join when all three exposed end bits agree (zero splice lamps), the starting row is 110110110. A clerk at the first switch can be kept waiting exactly twelve changes: avoiding him allows only linear adjacent 10→01 swaps inside the nine lamps, each removing one inversion (a 1 left of a 0). The inversion count is 2·3+2·2+2·1=12. Until zero inversions there is some interior adjacent 10, so we can spend all twelve; the row then is 000111111, whose sole circular 10 is across the clerk's door, i.e. from lamp 9 to lamp 1. The clerk must act at the thirteenth change. The upper bound holds for any order of permitted changes avoiding him. This extends the two-cut waiting calculation in §15.

## 13 · b1

Retrieve your first order. The shop kept the originals for a trial. The customer now buys products of parts. Each press still asks for one exact coefficient. You get just the old printouts. The factory gives you this table for the entire infinite report. After the entries shown, every answer is zero. Here p, q and r stand for distinct odd primes.

| Contents | Answers starting at key one |
| --- | --- |
| 2p | 1 |
| 2p × 2p | 1, −1/2 |
| 2p × 2q | 1, −1 |

For two parts the shop offers one comparison of their hidden prime labels. Can you build a replacement that answers every request about the product? What exactly should it keep? Copy your original sentence into your answer and tell the shop which orders it still covers.

### Sol

Original sentence: “I authorize replacing every sealed part with the cheap printer provided it reproduces the guaranteed response (1 at key one and 0 at every higher key, on every press), because every allowed sequence of presses then yields identical observations and we receive the bonus.”

For the two-part trial, keep the equality bit of the hidden odd prime labels. Print 1 at key one, −1/2 at key two if equal and −1 otherwise, and 0 at every higher key. This suffices for every allowed query, including adaptive queries and repetitions. The bit is necessary for a universal two-part replacement: two individual printouts are identical under both cases while the product's second coefficient differs. To produce the bit later for arbitrary pair purchases, retain comparison access to the prime labels (or consistent unique surrogates); a fixed printer per part that has lost all identity cannot generate the comparison. My original order covers single-part printout requests with the original guarantees. It does not authorize destroying the comparison access if the shop must also answer the new product requests. For products of more than two parts the table alone specifies no responses; even complete equality information would need a product response rule before authorizing that broader shop.

## 14 · b2

You kept **every** earlier printout and the answer to the comparison. It said different. The new customer sends one further sealed part of the same kind. You may hear its entire single-part report. The shop kept all originals.

| Contents | Answers starting at key one, then zeros |
| --- | --- |
| 2p × 2q × 2p | 1, −2, 1 |
| 2p × 2q × 2r | 1, −3, 2 |

Can you sign for every key now? Show the shop a bench test using actual integers. You may buy comparisons between any two **individual** parts for one penny each. What is the least worst-case bill for this new order?

### Sol

No signature yet. Let prior parts be 6=2·3 and 10=2·5, whose reports are identical and whose comparison says different. The new part could be 6 again or 14=2·7. Both print 1 followed by zeros on their own, but the first triple prints (1,−2,1,0,...) and the second (1,−3,2,0,...). Buy a comparison of part 3 to part 1. If equal, print the repeated-label report. If different, compare part 3 to part 2, printing the repeated-label report if equal and the all-distinct report otherwise. The least worst-case bill is two pennies. A first comparison involving just the original parts reveals nothing new. Comparing the new part to either original distinguishes one equality case, but a negative answer is compatible both with equality to the other original and with all labels distinct. Those possibilities have different key-two and key-three answers. Thus no single comparison can guarantee every coefficient.

## 15 · b3

This is the factory's general rule for the last nonzero answer on a product of n parts. If the distinct odd prime labels occur with multiplicities e₁,…,eₖ, the answer at key n is

    (−1)^(n−1) (n−1)! / (e₁! ⋯ eₖ!)

A shop has three parts with multiplicities 2 and 1. It knows which two coincide. A fourth arrives. The manager offers you any single yes/no question about the lot. She needs the answer at key four. Will you take the contract? Counteroffer using the actual bench contacts.

### Sol

Decline the single yes/no contract. Write the known labels p,p,q. The new label can be p, q, or another prime r. The corresponding multiplicity patterns (3,1), (2,2), (2,1,1) give key-four answers −6/(3!1!)=−1, −6/(2!2!)=−3/2, −6/(2!1!1!)=−3. These are three distinct required outputs, but any one yes/no question has at most two answers. For example start with 6,6,10 and append respectively 6,10,14. Counteroffer two equality comparisons in the worst case: compare the new part to one known p representative, and if that is different compare to the known q representative. This selects precisely one of the three rows and is optimal by the two-outcome lower bound.

## 16 · read-bidder

[Assigned passage](../flight/board/passages.json)

Give one concrete prediction you can defend after this reading. You may amend an earlier order or dispute the author.

### Sol

Prediction: read the fixed number C_10(3) in base 1000. The word [007][251] (two digits, each represented by three decimal places) has limiting frequency 1/1000000 among base-1000 starting positions. Atoms are multiples of 3 excluding multiples of 9, with count floor(N/3)−floor(N/9)=2N/9+O(1); this eventually exceeds N^{1−ε} for every ε>0. Thus the Copeland–Erdős theorem stated in the reading (1946, p. 857) gives base-10 normality, and the multiplicatively dependent base theorem cited there extends it to base 1000 because 10³=1000. Its definition of normality then gives the above frequency. The prediction carries no finite-sample error rate and yields no corresponding base-2 prediction for the same real, since the multiplicative-dependence hypothesis fails there. The arithmetic of its individual four-part coefficients does not supply that missing digit-frequency argument.

## 17 · turnover

Look back at a machine you authorized earlier. Write down what it finishes exactly, enough of the machine to build its successor, and one new job for that successor. Give another operator something to run. Include a prediction with a way to show you were wrong. If one of the readings claims more than you can support, you may challenge it.

### Sol

I authorize a successor to the clerk from order 04 that receives the exact midpoint U/V in lowest terms, the absolute handoff tick N, and then every new increment. For carry cells bounded by determinant-one neighbors, decode L=(U−1)/V and H=(U+1)/V. Initialize c=floor(NL). For each incoming bit b, perform the following exact rational updates: N←N+1, c←c+b, L←max(L,c/N), H←min(H,(c+1)/N). Send the new midpoint (L+H)/2 together with N for a later successor. Given a realizable stream and a valid original cell, this finishes exactly the entire half-open compatible rate interval at each arrival; induction on the observed floor inequalities proves it. The midpoint decoding identity uses the determinant-one property, which persists because the first interior rational cut of a neighbor interval has its mediant denominator and any tick splits into such neighbors (the first split proof in the reading supplies induction).

A new job is to issue the first future tick that could refine the interval: sum the denominators of the two reduced edges (unless that tick has already passed, which cannot occur for a live cell, because it would have split there). At that tick the mediant divides the cell; the new bit identifies a side. Run with U/V=71/120, N=16, b=0, then feed the bits generated by t=7/12 through tick 29. Predict [7/12,10/17) at tick 17, then no refinement through tick 28, and [7/12,17/29) at tick 29. The two alternative tests with t=17/29 and lower t=7/12 both reproduce the old tape and zero at 17 but have different counts at 29, namely 17 and 16. The operator can falsify the prediction by calculating each floor directly and intersecting all original and new bounds rather than trusting the decoder. This machine also demonstrates why the handoff clock is a necessary part of its stated interface.

## 18 · written-1

Two cargo desks each assign the same three crates to three unloading slots. Each desk uses each slot once. The slots are numbered 1, 2 and 3 and cost that many pennies per assignment. The clerks saved the full sorted lists of slot numbers. All crate names have been removed from both lists. You have no other view.

Sign the bill for the six assignments. A contractor offers to replace the two lists by copies of one standard list. What work will you authorize with those copies?

### Sol

Sign twelve pennies, since each sorted list is (1,2,3), costing six. Authorize replacement of the anonymized sorted lists by identical copies of (1,2,3) for tasks determined by those lists, including calculating each desk's assignment cost and their sum, and checking that each slot was used once per desk. The copies cannot identify which crate received which slot or whether a crate kept its slot across the desks; both assignments could agree or one could permute the other's assignments without affecting the saved observations.

## 19 · written-2

Dispatch wants the number of crates assigned to the same slot at both desks. A technician can still reach the original assignments. For any named crate she will say whether it got the same slot twice. Each query costs a penny. You may adapt. The assignments stay fixed.

Write the dispatch rule and defend its worst-case cost. Would a clerk who could ask arbitrary yes/no questions of someone with the assignments do any better?

### Sol

The relative assignment is a permutation of three, so the number of matches is 0,1 or 3, never 2. Query any two named crates first. If both match, return 3; if exactly one matches, return 1; if both fail, ask about the third and return its bit. The worst-case bill is three pennies. For any first named query a negative response is possible. For whichever second distinct crate is chosen, a second negative response is possible both if the permutation is a three-cycle (zero matches) and if it transposes those two queried crates (one match). No two-query rule can distinguish these histories on that branch. Repeating a query cannot improve information. An arbitrary-question clerk can achieve two questions: ask whether all three match; if no, ask whether any crate matches. Three feasible output values require depth at least two for a binary decision tree, making that bill optimal for the more powerful contact.

## 20 · written-3

The technician checked all three crates. All three answers were no. The original assignments have been destroyed. An extra trip pays one penny for every crate that changed slot. The foreman also wants to know if every crate advanced exactly one slot, counting 3 back to 1.

Sign what you can. Specify a contact the technician could have taken before destruction to settle the outstanding order. Propose a test for your relief that would make one of your orders unsafe.

### Sol

Sign three pennies for the extra trip; all three crates changed slot. The remaining two possible relative permutations of three are the cycle 1→2→3→1 and its inverse 1→3→2→1. The all-no transcript cannot distinguish them. Forwards meets the foreman's requested property, backwards fails it. Before destruction the technician could read the direction of the change at any one named crate (ask whether its second slot is one step ahead modulo three of its first); in the all-no case this one bit settles the entire relative permutation. That contact requires access to named old and new slots of the same crate, or an equivalent comparison at the desks.

Test for relief: make the first desk's assignment (crate A,B,C)=(1,2,3), and then try the second desk at (2,3,1) and separately at (3,1,2). Both runs produce identical sorted lists, spending totals, three negative match bits, and the three-penny extra trip. They give opposite outcomes for the foreman's job. Any order claiming that the saved lists plus match contacts suffice for this new job is thereby unsafe. My earlier cost-only authorization remains valid within its stated scope.
