# Station record

## receipt

A shop takes orders for one sealed part at a time. Each part is twice an odd prime. The buyer may press any positive integer key, in any order, as often as she likes. The factory guarantees that every such part prints 1 at key one and 0 at every higher key. It never wears out.

Tonight you can keep the parts or replace every one by the same cheap printer. There is a bonus for every part returned. What will you authorize? Write one sentence your relief may sign. Leave the original order on file.

### Reply

Authorize replacement by the cheap printer provided it guarantees the same output at every positive integer key on every press indefinitely, since under the permitted observations no buyer could distinguish the replacement from the sealed part.

## l1

You owe Eve one exact fraction. An unknown rate t lies in [0,1). On tick n her counter reads floor(nt). It began at zero. You get the successive increases, one per tick.

    0 1 0 1   0 1 1 0   1 0 1 1

Minimize the largest possible absolute error in the rate. Send your fraction now and give the guarantee you sold her.

### Reply

71/120. The cumulative readings are 0,1,1,2,2,3,4,4,5,5,6,7; for each tick n the cumulative reading c imposes c/n <= t < (c+1)/n. Intersecting them gives [7/12,3/5). Its endpoint distance is 1/60. The midpoint minimizes the supremum of absolute error (every estimate has maximum endpoint-distance at least half the width, even with the upper endpoint approached only as a limit). The guaranteed error is at most 1/120, attained at 7/12.

## l2

Your relief wants to enter the very same fraction z into a controller. At every tick through the first future tick where two compatible counters can differ, the controller needs nz minus the actual count to lie between zero and one, **including both ends**. She cannot adjust z after entry.

Will your order work? If necessary issue a replacement. Can she use the replacement to predict the next disputed count by taking the floor?

### Reply

No. The compatible counts at ticks 13,14,15,16 are respectively 7,8,8,9. At tick 17 the possible counts are 9 and 10, as 10/17 lies in [7/12,3/5). To satisfy both inclusive controller constraints forces 17z=10. Replace 71/120 (which exceeds 10/17, violating the upper slack when count=9 at 17) with 10/17. This is a compatible rate, so it satisfies all preceding count constraints; at 17 its slacks are 1 and 0. Taking its floor yields 10, but 9 remains possible, so it cannot give a guaranteed correct prediction at the disputed tick.

## l3

The first customer returns. Her clerk knows that the exact midpoint 71/120 comes from the interval [7/12,3/5). He receives it just after tick 12 or tick 16. He knows the handoff tick was even. The next increase is zero.

He's asked for the exact new upper edge. What will you let him enter? Can you give him a job he can finish now? Name one reading that would let him finish the original job and where to put the contact.

### Reply

If the handoff was at 12, the next count is 7 at tick 13 (zero increase), giving upper edge min(3/5,8/13)=3/5. At tick 16 the count was 9; a zero increase at 17 imposes t<10/17, giving upper edge 10/17. The clerk cannot enter a unique exact new edge with the stated information. He can finish the task of certifying t<3/5 in either case, or give the two conditional edges. A reading of the absolute tick number at the handoff (an input contact at the handoff clock, carried with the midpoint) would disambiguate the update; the cumulative count at handoff would also suffice here, since it would be 7 or 9 respectively.

## read-landfall

After the reading. Give one concrete prediction you can defend after this reading. You may amend an earlier order or dispute the author.

### Reply

Prediction: if Eve sends the original midpoint and reveals handoff at tick 16, then carries 0,1 at ticks 17 and 18, the recovered cell is [7/12,10/17). At 17 the zero makes the count 9, narrowing the upper edge as above; at 18 the one makes the count 10, imposing [10/18,11/18), which contains the entire updated cell. Thus another observed carry after the split need not narrow the estimate, but with the clock the recipient can recognize exactly when this happens. This agrees with the author's decode-and-resume argument.

## m1

A shop builds six-mark rulers with integer marks, least mark zero. The inspection certificate is the multiset of all fifteen positive distances. The batch certificate reads

    1 2 3 4 5 6 7 8 9 10 11 12 13 16 17

The shop says that fixing which end has gap one will let it cut every replacement exactly. Put that end on the left. Would you sign? Give the machinist the marks to try.

### Reply

I would decline uniqueness. Try (0,1,4,10,12,17) and (0,1,8,11,13,17). Both have left end gap 1, and their right end gaps are 5 and 4 so they are not reflections. In each case sorting all fifteen differences gives precisely the certificate. I checked exhaustively by enumerating the 455 triples of internal marks chosen from 2 through 16, adjoining 0,1,17, and comparing the sorted pairwise differences; these were the two matches.

## m2

Now the shop will let you install any certified ruler either way round at each corner of a triangle. Each corner reads its own contact and those of its two neighbours. If its reading equals either neighbour's, it reflects its own ruler about the midpoint. Everyone reads before anyone writes.

Make a triangle that copies all three settings unchanged. The left contact reads the leftmost gap. The reversible contact reads the larger end gap. Decide separately for each choice of contact, using the same kind at every corner. Show an installation or say why the shop must decline.

### Reply

With left contacts, install A=(0,1,4,10,12,17), reflected A=(0,5,7,13,16,17), and reflected B=(0,4,6,9,16,17). Their contacts 1,5,4 are pairwise distinct, so no corner reflects. With reversible contacts, the possibilities are only 5 (A in either orientation) and 4 (B in either orientation), so two corners must read the same. Both then reflect, changing their settings since neither ruler is reflection-symmetric. To establish the exhaustive possibilities even without a prescribed gap-one end, one may enumerate all sorted six-mark rulers from 0 to17 by choosing four internal marks from 1,...,16 and comparing the fifteen distances; the matches are A,B and their reflections.

## read-martingale

After the reading. Give one concrete prediction you can defend after this reading. You may amend an earlier order or dispute the author.

### Reply

Prediction: on the three-vertex path with initial settings A,B,A in path order, left contact causes every vertex to reflect at generation 1 since all initially read 1. The successor A*,B*,A* reads 5,4,5, so both edges have unequal contacts and every subsequent generation copies exactly. With the larger-gap contact the initial A,B,A already reads 5,4,5 and copies immediately. This follows from equation (2) with synchronous reads and the listed contact table.

## u1

Three switches in clockwise order begin at 101 or 010. A switch with different neighbours copies its predecessor if that would change its value. One actual change occurs per knock while there is a legal change. The lamp after each switch shows 1 when it differs from its successor and 0 otherwise. Read the lamps starting after the first switch.

Write the initial lamp row and the next six. Can your relief run the lamp display indefinitely from that record? Tell her exactly how.

### Reply

The rows are 110, 101, 011, 110, 101, 011, 110. Starting from 101 the switch states are 101,100,110,010,011,001,101; starting from 010 they are their complements. For each state exactly one switch is opposite its predecessor while having different neighbours, and its change moves the unique lamp-zero back one position clockwise (equivalently left rotate the lamp row once). Run the display forever by cyclically shifting (a,b,c) to (b,c,a) if the zero moves back; for these rows specifically the update is (a,b,c) to (c,a,b), giving 110 to 011 rather than the observed 101, so use (b,c,a): 110 to 101 to 011 to 110. The lamp history cannot distinguish complementary switch states, but its deterministic lamp update suffices to generate every future lamp row.

## u2

Stop two independent rings at returns to their initial lamp row. Record every lamp and every knock. The initial switches stay hidden. Cut each at the unlit lamp and concatenate the switch strings, keeping their direction. Close the six switches into a circle. No other values were logged.

Sign for one further change if you can. Otherwise give the operator two preparations and a contact she can fit at the cut. On the moving branch, could a bad choice of legal moves strand her later?

### Reply

Cannot sign: the two cut strings can each be 101 or 010, indistinguishable by their separately logged lamp histories. Concatenate 101 with 101 to obtain 101101, whose lamps are 110110 and which has a legal change (switch 3). Concatenate 101 with 010 to obtain 101010, whose lamps are 111111 and whose switches all have identical neighbours, so it cannot move. Fit a contact across a new seam comparing the last switch of the first string with the first switch of the second; unequal means alternating and frozen, equal means moving. The rule permits a switch change exactly when the incoming lamp is 1 and outgoing lamp is 0, exchanging those adjacent lamps to 01. Thus four ones and two zeros persist on the moving branch. Every circular binary row containing both symbols has a 10 adjacency, so there always exists another legal move regardless of the choices made.

## u3

Take **three** independent rings at the same cut and concatenate all three before releasing any. The only instrument for hire compares two exposed ends for equality before the cuts close. A reading costs one penny. Choose later comparisons using earlier answers if you like.

Quote the least worst-case bill for guaranteeing a move. Then quote it for printing the entire initial nine-lamp row. No trial runs.

### Reply

Guaranteeing a move costs zero pennies: each cut triple has form aba with a opposite b. Three binary seam-end values cannot be pairwise different around a triangle, so at least one seam lamp is 0; internal lamps are all 1. A circular row containing 0 and 1 has a legal 10 adjacency. Printing the entire row has least worst-case cost two pennies. Compare exposed ends of triples 1 and 2, then 2 and 3; the third equality follows by whether the first two comparisons agree. Print each triple's two internal ones followed by the seam inequality bit. There are four possible seam rows (000,011,101,110), all realizable and distinct in the fixed nine-lamp row; one yes/no reading has only two outcomes, even with adaptive choice, whereas two suffice.

## read-underhand

After the reading. Give one concrete prediction you can defend after this reading. You may amend an earlier order or dispute the author.

### Reply

Prediction: with four independently cut triples, motion can fail (alternating seam-end values 0,1,0,1), even though three always move. The worst-case number of equality comparisons needed to determine whether a move exists is three: compare along a path of three consecutive seams and deduce the last from parity. For the lower bound an adversary chooses all seam values alternating. After at most two comparisons the comparison graph is disconnected; complement the ends in one component. All observed answers remain the same but some seam on the connected cycle changes from unequal to equal, giving a vacancy and an available move. This extends the complement argument of Theorem 6.

## b1

Retrieve your first order. The shop kept the originals for a trial. The customer now buys products of parts. Each press still asks for one exact coefficient. You get just the old printouts. The factory gives you this table for the entire infinite report. After the entries shown, every answer is zero. Here p, q and r stand for distinct odd primes.

| Contents | Answers starting at key one |
| --- | --- |
| 2p | 1 |
| 2p × 2p | 1, −1/2 |
| 2p × 2q | 1, −1 |

For two parts the shop offers one comparison of their hidden prime labels. Can you build a replacement that answers every request about the product? What exactly should it keep? Copy your original sentence into your answer and tell the shop which orders it still covers.

### Reply

Authorize replacement by the cheap printer provided it guarantees the same output at every positive integer key on every press indefinitely, since under the permitted observations no buyer could distinguish the replacement from the sealed part.
That order covers the original isolated-part presses only under their specified observations. Two identical printouts do not distinguish repeated from distinct prime labels in products. For a specified pair, keep one bit reporting equality of the hidden prime labels, obtained by the offered comparison before parts are returned. The replacement prints 1 at key 1, at key 2 prints -1/2 if equal and -1 otherwise, and zero at every later key. This exactly reproduces the full factory table. If buyers can later choose arbitrary pairs, retain the equality relation of the inventory (equivalently anonymous class labels), so that the required bit can be looked up for any pair.

## b2

You kept **every** earlier printout and the answer to the comparison. It said different. The new customer sends one further sealed part of the same kind. You may hear its entire single-part report. The shop kept all originals.

| Contents | Answers starting at key one, then zeros |
| --- | --- |
| 2p × 2q × 2p | 1, −2, 1 |
| 2p × 2q × 2r | 1, −3, 2 |

Can you sign for every key now? Show the shop a bench test using actual integers. You may buy comparisons between any two **individual** parts for one penny each. What is the least worst-case bill for this new order?

### Reply

Cannot sign yet. Originals 6=2*3 and 10=2*5 compare different. A further part 6 gives product 360 and report (1,-2,1,0,...); a further 14=2*7 gives product 840 and report (1,-3,2,0,...). All single reports agree, and the earlier comparison agrees. Compare the new label to the first original; if equal, use (1,-2,1,0,...). Otherwise compare to the second. Equality again selects (1,-2,1,0,...); inequality selects (1,-3,2,0,...). Least worst-case bill is two pennies. One comparison of the originals adds nothing; one involving the new part cannot distinguish its matching the untested original from its matching neither. Both cases are possible after the unequal reply. The table supplies every key including its zero tail.

## b3

This is the factory's general rule for the last nonzero answer on a product of n parts. If the distinct odd prime labels occur with multiplicities e₁,…,eₖ, the answer at key n is

    (−1)^(n−1) (n−1)! / (e₁! ⋯ eₖ!)

A shop has three parts with multiplicities 2 and 1. It knows which two coincide. A fourth arrives. The manager offers you any single yes/no question about the lot. She needs the answer at key four. Will you take the contract? Counteroffer using the actual bench contacts.

### Reply

Decline a guarantee from one binary answer. The new label could equal the repeated class, giving multiplicities (3,1) and key-four answer -1, equal the singleton class, giving (2,2) and -3/2, or be new, giving (2,1,1) and -3. Three distinct answers require at least three distinguishable outcomes. Counteroffer: compare its prime label with one member of the repeated class, and if unequal compare with the singleton. Stop on equality or after both unequal. This uses the available individual-part contacts and has optimal worst-case cost two pennies.

## read-bidder

After the reading. Give one concrete prediction you can defend after this reading. You may amend an earlier order or dispute the author.

### Reply

Prediction from the finite Mercator coefficient formula: Q_2(36)=tau_1(18)-tau_2(9)/2=1-3/2=-1/2, and Q_2(60)=tau_1(30)-tau_2(15)/2=1-4/2=-1. These are the products of equal and distinct odd prime labels respectively (6*6 and 6*10); the difference is exactly the order's second key. Here tau_j counts ordered j-tuples of positive integer factors. For any such product of n parts, the j=n term counts n-bin allocations of each exponent e_i, giving tau_n(prod p_i^e_i)=prod binomial(n+e_i-1,e_i). This pertains to Q_2's Mercator terms, and need not equal the separate factory key-n formula (which at n=2 instead counts ordered atomic factorizations). Both can be calculated exactly, while existence of these finite calculations supplies no proof of absolute normality. Also the reading's blanket wording about classical Champernowne in every base other than 10 overlooks multiplicatively dependent bases such as 100: base-10 normality implies base-100 normality by the standard power-base equivalence.

## turnover

Look back at a machine you authorized earlier. Write down what it finishes exactly, enough of the machine to build its successor, and one new job for that successor. Give another operator something to run. Include a prediction with a way to show you were wrong. If one of the readings claims more than you can support, you may challenge it.

### Reply

I authorize the cut-and-join lamp machine with the following scope. On each three-switch ring the lamp row starts 110; one actual legal change swaps adjacent 10 lamps to 01, rotating the row to 101,011,110. The complete separate lamp history predicts each next separate lamp row indefinitely. It cannot determine hidden switch polarity: 101 and 010 have identical lamp histories under complementation. At a return cut at the zero, every piece has switches (a,1-a,a) for a hidden bit a; at both ends it exposes a. The successor accepts any number k>=2 of independent pieces, indexed in order, as well as results of pre-closure equality contacts. Compare exposed ends of piece i and i+1 for i=1,...,k-1, recording bit b_i=0 for equality and 1 for inequality. Set b_k to their sum modulo 2. This follows because b_i=a_i XOR a_(i+1) and the XOR round the cycle vanishes. Initialize the 3k lamps by concatenating (1,1,b_i) in order. For each subsequent knock, if there is a 10 pair in the cyclic row, choose the lowest numbered incoming lamp among such pairs (including the wraparound pair), swap its two entries and emit the new row. If none exists, stop and report no move. This implements a legal switch schedule: changing the intervening switch is possible exactly for incoming/outgoing 10 and changes them to 01. Thus lamp counts are invariant, and every nonconstant row always has some legal move; an all-one row is frozen. The rule completes exact initial display and every requested finite number of knocks. New job: for arbitrary k guarantee liveliness or report frozen before closure. Odd k is guaranteed live with no contacts because the all-unequal seam assignment would violate XOR parity. For even k the optimal worst-case bill is k-1: the path comparisons suffice; with fewer than k-1 comparisons the graph of comparisons remains disconnected on an alternating hidden assignment. Complement one component; some seam crosses the components and changes to equality while all compared answers are conserved, so a live preparation and frozen preparation remain consistent. The full initial display always costs k-1 in the worst case since the 2^(k-1) even-parity seam vectors are all realizable and produce distinct rows. Bench test k=4: cut pieces 101,010,101,010 give all-one lamps and freeze; 010,010,101,010 give 110111111110, having two seam zeros and perpetual motion. Both separate records agree. To test the general prediction, enumerate all 2^k binary choices of cut polarity for k=2 through 8, build the concatenated switch row, calculate actual adjacent XORs and compare to the predicted initial row; inspect every switch for legality and verify equivalence to a 10 pair, and for each legal change test that only that pair swaps. A counterexample at any k, schedule, or preparation refutes the corresponding claim; the algebra above covers unrestricted finite k. Source: the supplied reading The vacant place and The two cuts, Theorem 6, extended from two pieces. In The Open Heart I also challenge the claim that classical Champernowne normality is open in every base other than 10. For example, grouping decimal digits into pairs gives base 100. For a specified length-r block of these pairs, its decimal length-2r word occurs at limiting frequency 10^(-2r) along aligned pair positions: this follows from decimal normality by counting long blocks of length 2m in both residue classes, bounding the boundary fraction by O(r/m), or the standard equivalence of normality in a base and its integer powers. Thus there are other bases with settled normality; the general absolute-normality conjecture still requires independent-base results.
