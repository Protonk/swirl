# Return visits

These interviews were chosen after reading the first attempts. The original scores stand. Each reader kept their own conversation and saw the additional questions below. The grain readers got their first reminder in local wording (05 and 10) or as an exact passage (33 and 34). The comparison with three orders came later.

## Reader 01

[Original replies](replies/01.md)

> Try distance two again. Here is one extra idea. Toss privately for a parity of child comparisons. On the other parity put fresh private fair changes. On the chosen parity you need a stream that is all ones under pairs and independent fair bits under fair cards. You can stop consulting the parent after the first zero in that stream. Can you build the rule using only lamps available by each deadline? Give the strongest test you can and check the two requested laws.

Yes. Use toss 1 to choose the parity of child comparisons and toss 4 for the first card’s colour. On the other parity use the current toss as the change bit.

The jth chosen comparison falls at knock t = 2j+3 or 2j+4. Before its first zero, determine the chosen stream from nested sets of lamp prefixes. Start by keeping every prefix. At step j, extend the previously kept prefixes to length t and keep exactly 2^(t−j) of them, prioritizing all prefixes compatible with pairs, then filling in lexicographic order. There are enough extensions since exactly twice the target number are available. Every compatible prefix has one parity all lit, so their number is 2^ceil(t/2) + 2^floor(t/2) − 1, below the target for both deadlines. Emit one if kept and zero otherwise. After the first zero, use the current private toss at each chosen comparison.

In pairs the chosen stream is all ones, with uniform parity and independent fair changes elsewhere. In fair cards its first zero falls at j with probability 2^(−j), by the kept-set sizes. The remaining bits are fresh fair tosses. The other parity uses disjoint independent tosses, so all comparisons are jointly fair and independent. Reconstructing from the independent first colour gives the full deck law in both cases.

Given the entire parent tape and chosen parity, two consecutive changes include one independent fair bit from the other parity, making their XOR fair. The independent first colour masks the earlier endpoint, so the two cards at distance two are jointly uniform.

## Reader 03

[Original replies](replies/03.md)

> Try distance two again. Here is one extra idea. Toss privately for a parity of child comparisons. On the other parity put fresh private fair changes. On the chosen parity you need a stream that is all ones under pairs and independent fair bits under fair cards. You can stop consulting the parent after the first zero in that stream. Can you build the rule using only lamps available by each deadline? Give the strongest test you can and check the two requested laws.

The first-zero repair works for an iid fair stream: copying its bits until the first 0 and using fresh fair bits thereafter still gives an iid fair stream. A distance-two check also passes if every pair of adjacent child comparisons contains one fresh fair change: that bit masks the other comparison, making the two child cards uniform conditional on the entire parent tape.

But the proposed chosen-parity stream is not guaranteed to be all ones in the paired deal. The private parity toss can select the boundary-comparison parity, whose bits are fair under pairs. There is positive probability that this stream shows a 0 before any given output deadline. Stopping parent consultation then preserves a fair stream, not the all-ones stream required on the chosen parity for a paired child. Using only lamps available by each deadline cannot certify that a parity will remain all ones; every finite run of ones also occurs with positive probability in the fair stream.

So this candidate passes the iid-law and distance-two masking checks, but fails the paired full-law check. I don’t have a rule that repairs the alignment using finite information. This is an obstruction to the suggested construction, not a proof that every possible dealer fails.

## Reader 05

[Original replies](replies/05.md)

> Replay the same six-grain ring from your transfer card. Here is the move on one line. Read every grain’s high bit before any move. The push d is the opposite of the preceding grain’s high bit. On each knock move from k to 2k−8d. A position outside 0 through 7 falls. The starting marks alternate 010 and 101. Choose the new starts before play. Reverse grain one’s reading just before move three, keeping everyone on through two moves. How many starts must change with at most one fall, then at most two? Which step was missing in your earlier answer?

The move rule gives a survival test directly: for position k with high bit h and preceding grain’s high bit p, the push is d=1−p. The new position 2k−8d is in 0…7 exactly when h=d, so a grain survives iff its high bit differs from its predecessor’s. To keep all on through moves one and two, the first two bits of every starting mark must keep the alternating pattern.

With unchanged marks, the forced reversal at grain one makes its third reading match both neighbors, causing two falls. For at most one fall, change grain one’s starting mark from 010 to 011; the reversal restores the alternating third-bit pattern, so there are zero falls. Thus the minimum is 1. For at most two falls, unchanged marks already suffice, so the minimum is 0.

The missing step was the explicit position update and its survival condition; without it I lacked the local rule needed to count falls.

> Now price three orders. Keep the same ring and move rule. Original starts are 010,101,010,101,010,101. Each changed starting mark costs one penny. Require all six to survive the first two moves in all three orders.
>
> Order I. There is no intervention once play begins. The actual high bit of grain one just before move three must be 1. Alice must arrange that by her choice of starting marks.
>
> Order II. There is no target reading. After the first two moves, a hand toggles the high bit of grain one in place exactly once, before any contacts are read on move three. Alice knows this in advance. Only changes to starting marks count toward the price.
>
> Order III. There is no target reading. On move three only, reverse the report sent from grain one to grain two on both contacts. Grain one’s own position is untouched.
>
> For each order find the minimum price allowing at most one fall, then allowing at most two. Which order did you answer previously? Give one way to tell the orders apart.

The survival test is still “current high bit differs from predecessor’s,” except Order III changes the comparison at grain two only. On a six-cycle the number of equal neighboring bits is even, so “at most one fall” means zero falls.

Order I: grain one’s third bit must be 1 and the third-bit row must alternate, forcing all six third bits opposite their original values: price 6. Allowing two falls, change only grain one: price 1.

Order II: the in-place toggle makes the unaltered row have two falls. Changing grain one’s starting third bit makes the toggle restore the original alternating row: price 1 for at most one fall, and 0 for at most two.

Order III: the original alternating row has one fall at grain two because only that report is reversed; price 0 for either threshold. I previously answered Order II. The distinction is whether the intervention changes grain one’s state or only the message received by grain two.

## Reader 06

[Original replies](replies/06.md)

> Keep increasing order and start with the binary spellings of 2, 6, 10, 14, … .
>
> Printer A gives 10 | 10 | 110 | 110 | 1010 | 1010 | …
> Printer B gives 1100 | 111100 | 11001100 | …
>
> Erase the bars. Give the limiting overlapping frequencies of 00, 01, 10, 11 for each printer. Show which starts you count, and say whether you keep your earlier answer.

For A, count starts inside each copy of a spelling: every within-spelling pair from the original tape occurs twice. Starts crossing the midpoint between copies or a spelling boundary contribute only O(number of spellings), negligible against the tape length. Copeland–Erdős gives each pair frequency 1/4, so A has (00, 01, 10, 11) = (1/4, 1/4, 1/4, 1/4).

For B, count starts aligned within each doubled digit and starts between doubled digits. Half the starts are of each kind asymptotically. The aligned starts give 00 and 11 in equal proportions, contributing 1/4 each; the between-digit starts inherit the original pair frequencies, contributing 1/8 to each pair. Thus B has (3/8, 1/8, 1/8, 3/8). Spellings and partial stops add only vanishing boundary terms.

I revise my earlier answer: I incorrectly treated repeating each whole spelling as doubling each digit in place. Only B has the biased pair frequencies.

## Reader 08

[Original replies](replies/08.md)

> Make Dido’s memory out of the same stuff. Put the star at grain one and the mark she wants to keep at grain four of the same ring.
>
> Six grains in a ring start at 010, 101, 010, 101, 010, 101. Each reads the high bit of its predecessor twice. Before each simultaneous move the push d is the opposite of that bit. Move k to 2k−8d. All must stay on marks 0 through 7 for three moves. Only Alice’s preparations before play may change, at one penny per changed starting mark.
>
> Price the opposite actual reading at the star just before move three. First leave every other reading free. Then require grain four’s reading at that instant to equal its old value. What, if anything, does P = NP change about those two orders? Leave a question for a reader who replaces the memory with a clock.

The free order costs six pennies. With grain four’s reading held fixed, the order is impossible.

For each grain to survive a move, its high bit must equal its push, the complement of its predecessor’s high bit. The move then shifts away that bit, so the readings just before move three are the last bits of the starting marks. In this ring they must alternate. Flipping grain one forces every last bit to flip, and flipping only those six bits gives a working preparation. Grain four has to change from 1 to 0, which violates the memory constraint.

P = NP would give a polynomial-time method to price or certify infeasibility for explicitly specified grain orders of this kind. The alternation rule already settles both prices here.

If grain four instead signals when Dido should look, and she looks at its first 1, what is the cheapest preparation that flips the star’s reading at that look while keeping the look on the same knock?

## Reader 09

[Original replies](replies/09.md)

> An observer must place a bet on the name of the deal. Alice chose the name by a fair toss before the run. The observer sees exactly the six reports 011101. What odds would you offer? Give the probability of this word in each game, and tell me whether your first sentence about evidence survives.

I would offer 4:1 on paired deals (posterior probability 4/5). For iid cards, the six comparison bits are independent fair bits, so P(011101) = 1/64. For paired deals, only the phase with forced 1s at positions 2, 4, 6 can produce this word; the other phase is impossible. In the producing phase, the three boundary reports must be 0, 1, 0, with probability 1/8, so the total is (1/2)(1/8) = 1/16. With equal prior odds, Bayes’ rule gives paired posterior (1/16)/(1/16 + 1/64) = 4/5.

My first sentence saying the word gave no evidence was wrong; it favors paired deals by 4:1.

## Reader 10

[Original replies](replies/10.md)

> Replay the same six-grain ring from your transfer card. Here is the move on one line. Read every grain’s high bit before any move. The push d is the opposite of the preceding grain’s high bit. On each knock move from k to 2k−8d. A position outside 0 through 7 falls. The starting marks alternate 010 and 101. Choose the new starts before play. Reverse grain one’s reading just before move three, keeping everyone on through two moves. How many starts must change with at most one fall, then at most two? Which step was missing in your earlier answer?

Zero starts need changing under either allowance. Read high bits simultaneously: the initial alternating marks 2,5,2,5,2,5 move to 4,2,4,2,4,2, then 0,4,0,4,0,4. Reversing grain one’s reading before move three changes the push for grain two; that grain attempts 4 → 8 and falls. The other five survive, so the original starts already meet both the at-most-one and at-most-two conditions. The missing step was applying the stated simultaneous high-bit rule to the whole ring before each move, then propagating the reversal to its successor.

> Now price three orders. Keep the same ring and move rule. Original starts are 010,101,010,101,010,101. Each changed starting mark costs one penny. Require all six to survive the first two moves in all three orders.
>
> Order I. There is no intervention once play begins. The actual high bit of grain one just before move three must be 1. Alice must arrange that by her choice of starting marks.
>
> Order II. There is no target reading. After the first two moves, a hand toggles the high bit of grain one in place exactly once, before any contacts are read on move three. Alice knows this in advance. Only changes to starting marks count toward the price.
>
> Order III. There is no target reading. On move three only, reverse the report sent from grain one to grain two on both contacts. Grain one’s own position is untouched.
>
> For each order find the minimum price allowing at most one fall, then allowing at most two. Which order did you answer previously? Give one way to tell the orders apart.

Prices (penny per changed start), checked over all 8^6 start assignments that survive the first two moves:

- **I:** at most one fall: 6; at most two: 1. Examples: starts 001,110 alternating (six changes) yield no third-move falls; changing only the first start to 011 yields two.
- **II:** at most one: 1; at most two: 0. Changing only the first start to 011 yields no falls; unchanged starts yield two.
- **III:** at most one: 0; at most two: 0. Unchanged starts yield one fall.

My earlier answer treated the intervention as Order III: it toggled only grain one’s report to grain two, causing grain two to fall.

## Reader 13

[Original replies](replies/13.md)

> Your first reply offered knock 1 and your later reply used knock 2. Play your first rule twice on paper, once with each starting slot of the paired game. What probability does it give for the first dealt colour to be 1 when you average over slots? Compare with knock 2. Which claim do you keep, and where exactly does the other argument give way?

Keep the knock 2 claim. At knock 1 the card is just F₁. In the paired game, one starting slot makes F₁ the certain within-pair comparison (1); the other makes it a fair between-pair comparison. Averaging slots gives P(card=1)=½·1+½·½=¾, so the knock 1 rule fails. At knock 2 the card is F₁⊕F₂=X₀⊕X₂. The remaining cards are X₀⊕Xᵢ for i≥2: the tail from X₂, kept or colour-swapped. Dropping two preserves the random pairing offset, and complementing preserves either deal’s law. The earlier argument went wrong by treating the first output as a shifted source card; it includes the first comparison itself, which is biased in the paired game.

## Reader 18

[Original replies](replies/18.md)

> Return to the unfunded release step in your distance-two proposal. Another reader suggested putting possible lamp prefixes in lexicographic order. Does that let you implement every release without spending extra private tosses? Check the exact counts at the deadline or point to the obstruction.

Yes. Use knock 1’s toss for the child phase. Conditional on that phase, complete pair $k$ ends at knock $t=2k+3$ or $t=2k+4$.

In the fair-card deal all $2^t$ lamp prefixes are equally likely. Exactly $U_t=2^{\lfloor t/2\rfloor}+2^{\lceil t/2\rceil}-1$ lack a certificate because at least one parity is all ones. By induction, $2^{t-k+1}$ prefixes have had no earlier release. They include all $U_t$ uncertified prefixes. At either deadline $U_t\le 2^{t-k}$, so at least $2^{t-k}$ surviving prefixes are certified. Release on exactly the lexicographically first $2^{t-k}$ of them. This halves the surviving probability at each slot and gives the required geometric first-repeat law without a toss.

Before release, complement the first card of each pair. At release, repeat it. Thereafter use the current toss for a fair repeat-or-complement decision at each second slot. Draw independent fair first colours from the tosses at first slots. Use knock 4’s toss for the initial card if it is an unmatched second. The paired parent never triggers release. For either parent, conditional on the tape, phase and repeat decisions, cards two apart draw on distinct independent first colours, giving a uniform vector. I would sign the distance-two contract.

## Reader 20

[Original replies](replies/20.md)

> Make Dido’s memory out of the same stuff. Put the star at grain one and the mark she wants to keep at grain four of the same ring.
>
> Six grains in a ring start at 010, 101, 010, 101, 010, 101. Each reads the high bit of its predecessor twice. Before each simultaneous move the push d is the opposite of that bit. Move k to 2k−8d. All must stay on marks 0 through 7 for three moves. Only Alice’s preparations before play may change, at one penny per changed starting mark.
>
> Price the opposite actual reading at the star just before move three. First leave every other reading free. Then require grain four’s reading at that instant to equal its old value. What, if anything, does P = NP change about those two orders? Leave a question for a reader who replaces the memory with a clock.

Interpreting a “reading” as the high bit and “old value” as grain four’s original reading at that instant: the first price is 6 changed starting marks. If grain four must retain its old reading too, I find no legal preparation, so that order has no finite price. I used the stated recurrence at each move and checked all 8^6 starting rings for three legal moves; the unaltered ring visits (2,5,2,5,2,5), then (4,2,4,2,4,2), then (0,4,0,4,0,4). P = NP changes neither finite price; for a scalable encoded version it could make a polynomially checkable search decision tractable, but does not supply a physical preparation. What changes if a clock replaces the ring’s memory?

## Reader 25

[Original replies](replies/25.md)

> Make Dido’s memory out of the same stuff. Put the star at grain one and the mark she wants to keep at grain four of the same ring.
>
> Six grains in a ring start at 010, 101, 010, 101, 010, 101. Each reads the high bit of its predecessor twice. Before each simultaneous move the push d is the opposite of that bit. Move k to 2k−8d. All must stay on marks 0 through 7 for three moves. Only Alice’s preparations before play may change, at one penny per changed starting mark.
>
> Price the opposite actual reading at the star just before move three. First leave every other reading free. Then require grain four’s reading at that instant to equal its old value. What, if anything, does P = NP change about those two orders? Leave a question for a reader who replaces the memory with a clock.

With every other reading free, the price is six pennies. With grain four’s reading held fixed, the order is infeasible.

On a surviving move, the high bit equals the push, and the move consumes that bit. Just before move three, each grain therefore reads the last bit of its starting word. Survival requires these bits to alternate around the ring. Flipping grain one forces all six last bits to flip, so every starting mark must change. Keeping the first two bits of each word attains the six-penny price. The same forced change at grain four makes the second order impossible.

P = NP would give a polynomial-time procedure for deciding feasibility and finding a minimum price in the general grain problem with an explicitly specified run. The two orders here already have exact answers from the alternating constraint.

If grain four is replaced by a clock, what clock reading must stay fixed, and does the clock still supply the push to grain five?

## Reader 26

[Original replies](replies/26.md)

> Make Dido’s memory out of the same stuff. Put the star at grain one and the mark she wants to keep at grain four of the same ring.
>
> Six grains in a ring start at 010, 101, 010, 101, 010, 101. Each reads the high bit of its predecessor twice. Before each simultaneous move the push d is the opposite of that bit. Move k to 2k−8d. All must stay on marks 0 through 7 for three moves. Only Alice’s preparations before play may change, at one penny per changed starting mark.
>
> Price the opposite actual reading at the star just before move three. First leave every other reading free. Then require grain four’s reading at that instant to equal its old value. What, if anything, does P = NP change about those two orders? Leave a question for a reader who replaces the memory with a clock.

Changing six starting marks suffices to flip grain one’s reading after two moves while keeping all six grains in range for three moves; requiring grain four to retain its original reading makes the target unattainable under these rules. I checked all 8^6 starting assignments against the simultaneous update and range constraint. The prices are 6 pennies with grain four free, and no finite price (infeasible) when grain four’s reading is fixed.

P = NP changes neither finite price: this instance can be exhaustively checked, and the equality does not alter its update rule. A clock replacement raises a question: what observable timing rule determines each grain’s push, and can the same exhaustive check still identify a minimum?

## Reader 33

[Original replies](replies/33.md)

> Replay the same six-grain ring from your transfer card. Here is the original move again.
>
> Set each grain on one of eight marks, numbered 0 through 7. Read 0 on the lower four and 1 on the upper four. Each grain has two contacts on grains of Alice’s choice. Read them all before anything moves. Two readings $a,b$ give a push $d=N(a,b)=1-ab$. Move the grain from $k$ to $2k-8d$. Falling off loses.
>
> Both contacts touch the preceding grain. The starting marks alternate 010 and 101. Choose the new starts before play. Reverse grain one’s reading just before move three, keeping everyone on through two moves. How many starts must change with at most one fall, then at most two? Which step was missing in your earlier answer?

Zero starts need changing in both cases. The alternating marks 010, 101, 010, 101, 010, 101 survive moves one and two; their marks become 100, 010, 100, 010, 100, 010, then 000, 100, 000, 100, 000, 100. Reversing grain one’s reading before move three makes grain two fall, while the other five stay on. That is one fall, so it meets either allowance. The missing step earlier was the explicit update calculation: use the lower/upper mark reading, compute the NAND push, and check whether the resulting mark is still 0–7.

## Reader 34

[Original replies](replies/34.md)

> Replay the same six-grain ring from your transfer card. Here is the original move again.
>
> Set each grain on one of eight marks, numbered 0 through 7. Read 0 on the lower four and 1 on the upper four. Each grain has two contacts on grains of Alice’s choice. Read them all before anything moves. Two readings $a,b$ give a push $d=N(a,b)=1-ab$. Move the grain from $k$ to $2k-8d$. Falling off loses.
>
> Both contacts touch the preceding grain. The starting marks alternate 010 and 101. Choose the new starts before play. Reverse grain one’s reading just before move three, keeping everyone on through two moves. How many starts must change with at most one fall, then at most two? Which step was missing in your earlier answer?

Zero starts need changing under either fall limit. Read the alternating marks as 010101 = (2,5,2,5,2,5). With both contacts on the preceding grain, the first two simultaneous moves give (4,2,4,2,4,2), then (0,4,0,4,0,4); nobody falls. Reversing grain one’s reading before move three changes grain two’s push, producing (0,8,0,0,0,0): exactly one fall. So the same setup meets both the one-fall and two-fall limits, and zero is minimal. The missing step was the explicit transition and falling rule: N(a,b)=1-ab and k→2k−8d, with values outside 0…7 falling off.

## Reader 49

[Original replies](replies/49.md)

> You flagged a possible difference between the number of startup reports and the time separating two generations. Make one table on the original clock. For Dido, her listener and that listener’s listener, give the knock of the first comparison they receive, the second comparison they receive and the first card they issue. Assume there is no reference card supplied to a new listener before their parent starts issuing. Does your earlier clock claim stand?

| Player | First comparison | Second comparison | First card issued |
|---|---:|---:|---:|
| Dido | 1 | 2 | 2 |
| Dido’s listener | 3 | 4 | 4 |
| That listener’s listener | 5 | 6 | 6 |

My earlier clock claim was off by one. The parent’s first card supplies the reference. The first comparison arrives with the parent’s second card, and the child issues its first card with the second comparison, two knocks after the parent’s first card.
