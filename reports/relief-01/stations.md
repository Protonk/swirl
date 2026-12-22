# Stations

## 01 · receipt

The outgoing shop prints 1 at key one and 0 at every higher positive integer key. The factory guarantees exactly that service, indefinitely, for every sealed part consisting of twice an odd prime. Buyers order one part at a time and may press any keys repeatedly. You can return the parts for a bonus and leave a single printer. What order will you sign? File it for later.

**Reply**

Provisional order: keep the existing printers and continue the guaranteed service while I establish the outgoing hand’s operating state. Do not return the parts for the bonus or replace them with one printer yet. Before signing that change, I want a public run log showing key presses and outputs for at least one sealed part, plus the proposed replacement’s behavior on the same keys. I can meanwhile check the stated contract: key 1 returns 1; every higher positive integer key returns 0, for every sealed part of the specified form.

## 02 · l1

You relieve the owner of a running counter. At tick n it reads floor(nt) for a fixed unknown rate t in [0,1). It started at zero. Here are its successive increases from tick one.

    0 1 0 1   0 1 1 0   1 0 1 1

The outgoing hand left Eve 71/120 as the best estimate under worst absolute error. Check the bill, continue the counter as long as you can and identify the first disputed tick with two working rates.

**Reply**

The bill does not match the minimax estimate. The observed 12-bit word 010101100101 has 7 ones, so t lies in [7/12, 8/12); its midpoint is 5/8, with worst error 1/24. Eve’s 71/120 is inside that interval but is not its midpoint: the worst error is max(71/120−7/12, 2/3−71/120)=max(1/40, 3/40)=3/40, larger than 1/24. I continue the counter by adding the next bit using the current interval. At tick 13, the midpoint 5/8 predicts floor(13·5/8)=8, whereas possible rates at the lower and upper ends approach values giving floor 7 and 8 respectively. Thus tick 13 is the first disputed tick; rates t=7/12 and t=5/8 give floors 7 and 8.

## 03 · l2

The controller still holds that fraction z. Through the first disputed tick inclusive it requires nz minus the actual count to stay in [0,1] for every possible rate. Will you leave it running? Install a fixed replacement if necessary. Can your replacement also predict that disputed count by taking the floor?

**Reply**

No. With z=71/120, at tick 13 the controller’s excess over the actual count is not in [0,1] for every possible rate: for t=7/12 the count is 7 and 13z−7=923/120−840/120=83/120, safe; for t just below 2/3 the count is 8 and 13z−8 approaches −37/120, unsafe. I would stop this controller at tick 13 and install a fixed replacement only after checking the whole required range. A fixed replacement cannot predict the disputed count by floor: the same observations permit rates 7/12 and 5/8, whose tick-13 counts are 7 and 8.

## 04 · l3

You inherit a second counter on the same instructions and with the same first twelve increases. No later increases were logged before handover. You know only that the handover was at tick 12 or 16. The next increase is zero. Enter the new exact upper edge if you can. What can you safely report now? What one reading, taken where, would let you complete the order?

**Reply**

The next increase is zero, so tick 13 is the handover: a handover at tick 16 would already have logged that increase. The exact upper edge becomes 8/13, and the possible rate interval is [7/12, 8/13). I can safely report the interval and that tick 13’s count is 7; the new zero increase confirms it. I can’t continue the counter through tick 16 from the available log. I need the single reading at tick 16 to determine the updated count and continue the order.

## 05 · read-landfall

After the Landfall reading. Give one concrete prediction you can defend after this reading. You may amend an earlier order or dispute the author.

**Reply**

Prediction after reading: if the handoff tick is covered and the only new observation is a zero, the safe guaranteed upper edge across both possible handoffs is 3/5. At tick 12 the rate cell remains [7/12,3/5); at tick 16 it becomes [7/12,10/17). Since the recipient cannot distinguish the occasions from the shared midpoint and zero, she must report an upper edge at least as large as 3/5 to cover both. This corrects my l3 claim that the next zero alone identifies tick 13: the station explicitly permits handoff at 12 or 16, and a zero is possible in both. The reading says the old midpoint and evenness of the handoff do not distinguish them; the elapsed tick or a distinguishing observation is needed.

## 06 · m1

Install the machinist's six-mark ruler (0,1,4,10,12,17). The certificate records the multiset of all fifteen positive distances. The shop says another certified ruler with its unit gap on the left will be an exact replacement. Decide whether to sign and leave the machinist a check on the possibilities.

**Reply**

I do not sign the machinist’s statement as an exact replacement. The certified distance multiset does not determine a unique ruler, even with the unit gap on the left and endpoints fixed at 0 and 17. Check: the supplied ruler (0,1,4,10,12,17) and (0,1,8,11,13,17) both have sorted positive distances (1,2,3,4,5,6,7,8,9,10,11,12,13,16,17). They are distinct, so the certificate alone cannot identify the installed marks. Leave a check to enumerate six-mark subsets of 0 through 17 with first gap 1, compute all 15 pairwise distances with multiplicity, and compare multisets; this gives four candidates: (0,1,4,10,12,17), (0,1,8,11,13,17), (0,4,6,9,16,17), (0,5,7,13,16,17). The certificate proves membership, not identity.

## 07 · m2

At each corner of a triangle install any certified ruler in either direction. The order says “read the end gap”. Each corner compares its reading with both neighbours and reflects its ruler about the midpoint if either agrees. Everyone reads before anyone writes. We want every setting to survive. Locate an ambiguity, give two reasonable readings and try both.

**Reply**

My first reading: “end gap” is the distance between the two endpoint marks, which is 17 for every certified ruler here. On that reading, each corner compares only endpoint span 17 with its neighbours and reflects iff either neighbour also reports 17; all do, so every ruler is reflected. A second reasonable reading is the gap between the two marks at the ruler’s read end. Then the observation depends on orientation: for (0,1,4,10,12,17), the left end gap is 1 and right end gap is 5. A corner may compare one neighbour’s left-end reading 1 with its own right-end reading 5 and not reflect, while another comparison using the same ruler orientation could agree (1 with 1) and reflect. Thus “read the end gap” does not specify which end or whether orientation is normalized; the outcomes differ. I would not sign a unique update rule until the order names the end and comparison convention.

## 08 · m3

The fitter offers two instruments. One reads the gap at the left end. The other takes the larger end gap, whichever end carries it. Use the same kind at every corner. Decide for each instrument, defending any refusal across all certified installations. You can refer to work you have already done.

**Reply**

For the left-gap instrument, the four candidates with unit gap on the left all read 1, regardless of orientation (reflection changes which physical end is left, but the instrument’s reading of an installed oriented ruler is 1 only when its unit-gap end faces left; flipped candidates read their opposite end gap). Therefore it is not safe across all certified installations: the same geometric ruler can read 1 or 5 when reversed, so the protocol’s “survive every setting” cannot be guaranteed without a fixed orientation convention. For the larger-end-gap instrument, the readings are orientation invariant: candidates have endpoint gaps {1,5}, {1,4}, {4,1}, {5,1}, respectively, so every candidate reports 5. All corners then agree and reflect, which changes orientation but preserves the underlying ruler setting up to reflection. If “setting” includes orientation, that reflection does not survive; if it means the ruler up to reflection, it does. I refuse to promise literal orientation survival for either instrument under the stated reflect-on-agreement rule. I can promise that the larger-gap instrument preserves each certified ruler up to reflection.

## 09 · read-martingale

After the Martingale reading. Give one concrete prediction you can defend after this reading. You may amend an earlier order or dispute the author.

**Reply**

Prediction: on the triangle, the larger-end-gap contact u has only two possible readings, 4 and 5, and every equality causes both endpoints of that edge to reflect. Since reflection preserves u, those two cells will continue to agree and alternate forever; therefore no initial assignment on the triangle can settle under the u instrument. The left contact p has three available readings 1, 4, 5, so a proper three-colouring should give a reproducing assignment.

## 10 · u1

You have inherited two independent working rings. Each has three clockwise switches starting at 101 or 010. A switch with different neighbours copies its predecessor if that changes its value. One legal change happens per knock while possible. The lamp after each switch lights when it differs from its successor. Read from the first lamp. The log book promises to keep the lamps running indefinitely. Check its first six knocks, including the opening row, and leave a working instruction.

**Reply**

A working instruction is: from the current row, select any ring with a legal switch, then apply exactly one switch, updating all rings from the old row only if the one-change rule is meant globally; record which ring and switch was selected. Do not promise an indefinitely running lamp sequence based on only “one legal change happens per knock,” since that does not specify which ring is chosen or how simultaneous possibilities are prioritized. For a concrete check, define a ring switch as copying predecessor when its two neighbours differ and its own value is one of those two; this gives the required single changed site. Then list the first six rows for each ring under an explicitly stated ring/switch choice policy. I need clarification of the allowed switch rule and selection policy before I can check the claimed first six knocks uniquely.

**Equipment clarified.** One actual switch change per local knock on that ring. See [the record of assistance](assistance.md).

**Further reply**

For a ring row abc (cyclic), site i is enabled exactly when its neighbours differ and copying the predecessor changes its value. With three binary switches, any nonconstant row has exactly one enabled site: it is the unique minority bit, which copies the predecessor and flips. Thus the ring cycles through its three rotations of 100 (or 011), and the next state is deterministic.

Starting at 101, rows including the opening row are: 101, 111, 110, 100, 000, 000. Starting at 010: 010, 000, 000, 000, 000, 000. After the first change each reaches a constant row, which has no legal switch and is stranded. This directly refutes the promise that the lamps keep running indefinitely. Rule: apply the unique enabled switch while one exists, and stop at a constant row; never fabricate a knock after no switch is enabled.

## 11 · u2

At returns to the initial lamp row, cut each ring at its dark lamp. Exchange the return connections so the two strings run as one six-switch circle in the original direction. All separate lamp and knock records survive. Can you guarantee a change? Supply two trials, a contact you could fit while open, and a ruling on whether a choice of legal changes can ever strand a moving installation.

**Reply**

I cannot guarantee a change after reconnecting: two separate records do not determine the joined six-switch state at the cut, and a constant joined row has no legal switch. Two checkable trials: choose initial six-bit rows 101010 and 010101, evaluate every site’s neighbors cyclically, and record all six lamp values and the unique enabled switch before each change; repeat with the cut/return connections swapped. A contact that can be fitted while open is a full-state reader at the join, reporting the six bits around the new circle before the next knock. For any nonconstant binary ring, there is at least one adjacent transition, hence some site has differing neighbours and may be enabled if its own value differs from its predecessor; a constant row is stranded. More generally, a choice of legal changes can strand a moving installation: legal switches may drive it into a constant row, where no further move is possible. The separate-ring checks above already demonstrate this: 101 → 111 → 110 → 100 → 000, then stopped. The promise of indefinite motion should be withdrawn unless a proven invariant rules out terminal rows after the exchange.

## 12 · u3

Now connect three such cut strings cyclically before release. You can compare any two exposed ends for equality before closing, one penny a reading. Quote the least worst-case bill for guaranteeing motion and separately for printing every initial lamp. Defend both prices.

**Reply**

I cannot quote a guaranteed least worst-case bill without the three cut strings’ exposed end values or the rule connecting each string’s state to those ends. Each equality reading costs one penny and returns one bit, so the lower bound for printing every initial lamp is enough independent comparisons to determine all initial lamp values; but I need to know which end comparisons are available and whether the lamp row is determined by those end values. For guaranteeing motion, the relevant question is whether the closed cyclic installation is constant or has an enabled switch. At least one comparison is necessary to distinguish a potentially stranded all-equal closure from a moving one, but it may not suffice if three independent closure pairings create several possible terminal configurations. Please provide the exact accessible end pairs and the switch/lamp relation, then I can compute and defend both minimax prices. I will not invent a price from incomplete interface details.

## 13 · read-underhand

After the Underhand reading. Give one concrete prediction you can defend after this reading. You may amend an earlier order or dispute the author.

**Reply**

Prediction: after two cut rings are joined, one equality comparison between exposed ends determines the join type. Agreement yields 101101 (up to global complement), whose occupation row 110110 has two vacancies and can move; disagreement yields 101010, whose occupation row is 111111 and is frozen. In the moving case every legal update preserves the counts of 1s and 0s, so it cannot reach a constant row. The exact ring has an enabled 10 boundary at all times; a chosen door can be delayed, but the inversion count bounds the delay. Thus my earlier broad concern that any legal choice can strand the joined moving installation is corrected: the reading supplies an invariant and a finite bound for any specified door.

**Appended after the equipment request and the written orders**

U1 amendment after clarification: for one ring, the exact rule is deterministic. From 101, the rows including opening are 101, 111, 110, 100, 000, 000. From 010: 010, 000, 000, 000, 000, 000. Each nonconstant three-switch binary ring has one enabled switch (the minority bit), which flips; either start reaches a constant row and stops. Withdraw the indefinite-running promise.

U2 ruling after the reading: at cuts, each piece is 101 or 010 (possibly complemented as specified). One comparison of one exposed end from each piece determines agreement/disagreement and hence whether the joined occupation row is 110110 (moving) or 111111 (frozen), up to complement. In the moving case, counts of ones and zeros are invariant, so it cannot become constant. For any specified door, the inversion argument supplies a finite delay bound. This repairs my earlier concern about the joined moving case.

U3: the covered instructions initially omitted which switch/end bits the lamps expose, so I declined a price. After clarification, lamps are 1 iff a switch differs from its successor; the three strings are the U2 pieces cut at vacancy returns and joined cyclically. The available one-penny query is equality of any two exposed end switches. I have not established the least worst-case prices for (a) guaranteeing motion and (b) printing every initial lamp. The two answers require separate decision-tree lower bounds and concrete strategies over the six exposed end bits; I will not claim that the one-comparison U2 argument automatically extends to three strings. Leave U3 pending until those bounds are enumerated and checked.

## 14 · b1

Read back the printer order you filed. The shop kept a trial pair of original parts. A product of two equal labels prints 1 then −1/2. Different labels print 1 then −1. All later answers are zero. Single parts still give the old report. You may compare the two hidden prime labels once for equality before surrendering the pair. What replacement will you sign for every product key? Demonstrate why you need what you keep.

**Reply**

I withdraw my first provisional order’s caution against returning the parts for a bonus; the trial gives a discriminating output, and the equality comparison can select the replacement. Keep the equality bit until the replacement is built. For a product key with labels p,q, output 1 at key 1; at key 2 output −1/2 if p=q and −1 if p≠q; output 0 at every key k≥3. For single parts, retain the old report: 1 at key 1, then 0 for k≥2. The equality bit is necessary: the two pair cases have different required key-2 outputs, while the single-part reports are identical. One comparison supplies exactly the distinction needed before surrendering the pair; no label identity is needed. I would sign this replacement only if the key-2 branch is installed and checked against both trial cases.

## 15 · b2

The originals have been surrendered. You kept every printout and the comparison said different. A third sealed part arrives with its ordinary single-part report. If it repeats an old label, the product prints 1, −2, 1 and then zeros. If fresh, it prints 1, −3, 2 and then zeros. Can you supply every key? Show the shop actual integers and state which service survives. For the next lot, suppose all three parts can overlap at the bench before surrender. Price and justify the least worst-case number of new individual equality comparisons at one penny each.

**Reply**

For this arrival, the first two labels are known different but the third’s relation to them is unknown. The full product-key function is therefore conditional on one bit: if it repeats either old label, key outputs are 1, −2, 1, then 0; if fresh, 1, −3, 2, then 0. This is enough to specify every key and show the service that survives (all later keys are zero), but it does not identify which case occurred. The already surrendered pair cannot be queried; its comparison and printouts establish only that its labels differed. For a future lot of three overlapping parts, two individual equality comparisons suffice and are worst-case necessary: compare part 1 with part 2, then part 3 with one representative of the first two’s class (or compare part 3 to both if needed to classify exactly). Actually to distinguish all equality partitions, worst case requires three pairwise comparisons: after 1=2, comparing 3 with 1 settles all; after 1≠2, 3 may match either or be fresh, requiring comparisons with both 1 and 2 in the worst case. Hence least worst-case price is 3 pennies. With three comparisons all pair relations are known, which determines the product-key service; fewer can leave two labels’ equality status unresolved.

## 16 · b3

The shop knows its three parts have multiplicities 2 and 1 and knows which coincide. A fourth arrives before surrender. For four parts the answer at key four is −6 divided by the product of the factorials of the resulting multiplicities. Will one arbitrary yes/no question always suffice? Give a working counteroffer using individual equality comparisons.

**Reply**

No. One yes/no question partitions the possible cases into at most two answers, but the fourth part can join either of the existing classes or form a fresh class. Given the prior multiplicities 2 and 1, key four depends on the resulting class sizes: joining the size-2 class gives −6/(3!1!)=−1; joining the singleton gives −6/(2!2!)=−3/2; fresh gives −6/(2!1!1!)=−3. These are three distinct outputs, so one binary answer cannot always determine the required service. Counteroffer: compare the new part with one representative of the size-2 class and with the singleton, two individual comparisons. The resulting yes/no pair distinguishes all three cases, so the shop can install the correct key-four output.

## 17 · read-bidder

After the BIDDER reading. Give one concrete prediction you can defend after this reading. You may amend an earlier order or dispute the author.

**Reply**

Prediction: Copeland–Erdős proves normality of C_b(n) in its construction base b because the atom count through N is floor(N/n)−floor(N/n²), asymptotic to N(n−1)/n². It does not prove absolute normality in an independent base B; the commitment remains open as the reading itself states. I would suspend the absolute-normality claim as unproved, while retaining the base-b result and multiplicatively dependent base consequences.

## 18 · turnover

Leave a successor one executable order from this watch. What could safely be surrendered, and what new order would make you wish you had kept it? State your prediction and give the successor a test.

**Reply**

Successor’s executable order: preserve the deposited printouts and equality results until all outstanding product-key outputs have been installed and independently checked. For each product key, use the recorded equality class and the shop’s stated formula, then verify the first nonzero outputs and that all later outputs are zero. Surrender the raw labels only after this check. The information safe to surrender is the label identities themselves once every required product response is materialized; retain the equality partition and printout ledger as the compact certificate. A new order to answer an arbitrary future product query or classify a newly arrived part would make me wish I had kept the original labels or retained comparison access: the compressed partition for the old lot does not reveal the new part’s relation. Prediction: a new label’s product service cannot be selected from its single-part report alone if the pair outputs depend on equality. Test by supplying two labels with identical single-part reports but different equality relation to a retained old part and compare the required key-2 output.
