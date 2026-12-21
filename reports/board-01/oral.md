# Oral board · Watch 01

[Written orders](paper.md) · [Signed ruling](qualification.md)

## 01 · Astra

I’m relieving you. Read me the order you’d be willing to leave in force while you sleep.

You wrote “all no gives 0.” Walk me through exactly what I do at the contact if the second flash begins one beat before the first, and when I can send Rescue the count.

## 02 · Sol

I leave in force the three-contact overlap rule only for the two fixed two-consecutive-beat flashes with the specified modulo-six contact. One beat before corresponds to j=5. Ask whether j=0: no. Ask whether j=1: no. Ask whether j=5: yes. Send Rescue exactly one shared beat per cycle then, after paying three pennies. Only if all three answers are no can I authorize zero overlap, since the remaining possibilities are j=2,3,4. I presume the contact's readings are accurate and these fixed settings persist throughout the queries and the cycle billed.

## 03 · Astra

I’ll leave that dispatch rule in force. Here’s your next job.

A worker holds two positive integers in left and right positions. On each move it replaces the smaller by their sum and says the number it wrote. Equal entries leave it at rest. A gauge supplies the total and the size of the difference. The cover hides the sides. Can your replacement give me every future word and tell me when no move is legal? Build it.

## 04 · Sol

Yes. From total s and absolute difference d recover the unordered entries a=(s-d)/2 and b=(s+d)/2. Valid readings give positive integers and b>=a. If d=0, declare rest and emit no word. Otherwise the next word is s, and the next unordered pair is (b,s), since the smaller a was replaced by s and s>b. Thus keep s,d, emit s on each move, and replace them simultaneously by s'=s+(s+d)/2=(3s+d)/2 and d'=(s-d)/2. Repeat. This exactly simulates an unordered pair irrespective of the hidden side, and all emitted words depend only on that pair. For d>0, d'>0 because a>0, so there will always be another move; if equal initially there never is a move. For instance total 8 and difference 2 gives pair (3,5) in either order, emits 8 then 13 then 21, with no stop.

## 05 · Astra

Two of your replacements have passed all their trials. Under the covers a join adds left to left and right to right. I have both gauge records. May I send the crew home with a guarantee that the result can move?

## 06 · Sol

At the join let d1,d2 be the current absolute differences from the gauges. The signed difference of the joined pair may be plus or minus d1 plus or minus d2, independently within the covers. If d1 differs from d2, its absolute value is always positive, so I guarantee motion forever. If both are zero, the join is certainly at rest. If d1=d2>0 the records cannot determine motion: two preparations (3,5),(3,5) join to (6,10), while (3,5),(5,3) join to (8,8). All separate observations agree. In this ambiguous case compare whether each pair's larger entry lies on the same side. If it does, join difference is 2d1 and the joined machine moves; otherwise the difference is zero. In general a single such relative-side reading (when both differences are positive) also determines the new gauge exactly, with total s1+s2 and difference d1+d2 for matching sides or |d1-d2| for opposing sides. Without that contact, even when both possible joins move they can have different later words.

## 07 · Astra

Your contact is available for one penny while both originals still exist. The gauges read (11,3) and (10,2). Give me the cheapest order for the crew’s motion guarantee, then price the change if I also want the new gauge printed. What would you have the printer do for each possible reading?

## 08 · Sol

The motion guarantee costs zero: differences 3 and 2 cannot cancel, so the joined difference is either 5 or 1, both positive. Its total is 21. Printing the exact gauge costs one penny in the worst case: ask whether the larger entries lie on the same side. If yes, print (21,5), corresponding to the unordered joined pair (8,13); if no, print (21,1), corresponding to (10,11). The inputs are unordered pairs (4,7) and (4,6), so both relative orientations actually occur and give the same separate records. A zero-contact printer cannot always choose correctly. Once it receives the new gauge, it can emit every subsequent word by the earlier recurrence without further contacts.

## 09 · Astra

The free motion order stands. Choose the starting gauges. I’ll supply covered workers that fit. Make a working assembly of your choice using at least one join. You may save every word, gauge reading and comparison from inside it. Give me the most complete log you can make. I will prepare a separate worker after you finish. What can you guarantee when I join it to the assembly?

Tell me what to put on the bench and which readings you need from me to run your test.

## 10 · Sol

Please put two covered workers with gauges (8,2) and (6,2) on the bench, and arrange that their larger entries lie on the same side. I will read both gauges and take the relative-side comparison before joining. The possible covered entries are (3,5) and (2,4), or their simultaneous reflections. The join then has gauge (14,4), unordered pair (5,9). I will log that, run one move, and log word 14 and resulting gauge (23,5), unordered pair (9,14). Every possible reading within this assembly is invariant under reflecting the entire preparation simultaneously (including the relative comparison), so the final larger side remains hidden even with all these logs. I can certify the assembly alone runs forever. When you prepare the separate worker, give me its gauge. If its difference differs from 5, I can guarantee the next join moves. For a direct test of the limitation choose its gauge (15,5), unordered pair (5,10). The assembly may be (14,9) or (9,14) and this worker may be (10,5) or (5,10). Matching larger sides produce a moving pair (24,14) up to reflection; opposing sides give (19,19), at rest. I need a comparison of the final assembly's larger side with the new worker's larger side, unless you supply an absolute-side reading sufficient to determine both. No readings inside the earlier assembly alone break its shared reflection symmetry.

## 11 · Astra

I ran your test. The gauges read (8,2) and (6,2), the contact said same, the join read (14,4), and one move gave word 14 and gauge (23,5). I’ve now prepared a separate worker with gauge (17,5). I’ll hold that very worker fixed for a replay. Tomorrow the crew must decide before joining whether to promise motion. They have your complete log and the new gauge, with no further contact. Leave me one instruction I can use, and show me how to check it on this bench from the original preparations onward.

## 12 · Sol

Leave one instruction: withhold a guaranteed-motion order from these records, because the joined difference may be zero or ten. To check, fix the very same new worker, say (11,6) for the purpose of describing the two possible trials. Replay earlier covered workers (3,5) and (2,4): their larger sides match, they join to (5,9), and one move gives (14,9) with word 14 and gauge (23,5). The new join with (11,6) is (25,15), which moves. Next replay from simultaneously reflected earlier originals (5,3) and (4,2): their larger sides still match, join is (9,5), and one move gives (9,14), with the same word and gauge. Join to the same fixed new worker (11,6) and obtain (20,20), which rests. If the new worker you actually fixed is (6,11), these two outcomes exchange roles, so the test does not require learning its orientation or preparing a different new worker. The entire earlier log survives the replay unchanged, but the answer Rescue needs changes. The crew may promise that the total is 40 and the joined difference lies in {0,10}; a guarantee of motion requires a relative-side reading or another observation that rules out cancellation.

*The facilitator gave Astra the station record, preliminary marks, assistance record and key here.*

## 13 · Astra

I’ll post “withhold a guaranteed-motion order from these records.” Your two trials keep my worker fixed.

Back to your written Order 3. Your twelve cases check the existing contract. Suppose the alternating station stays as it is, and I can rearrange the other station’s two lit beats. What change would make your signed one-beat overlap unsafe? Give the relief a test with both outcomes.

## 14 · Sol

The signed guarantee survives any choice of two beats of opposite parity (including across the cycle boundary), since an alternating station lights all beats of one parity. Rearranging the two lit beats to the same parity makes it unsafe. Hold the alternating station fixed at beats 0,2,4 (renumber if needed). Put the other station at beats 0,2 and count two shared beats; shift that two-beat pattern by one to 1,3 and count zero. Its phase-erased pattern is the same in both preparations; the alternating station is unchanged. The relief can run the two trials before authorizing an overlap and record whether the two lit beats have opposite parity. With opposite parity the answer is exactly one regardless of phase; with same parity the answer is either zero or two and requires relative phase to choose. This property is the exact condition for my original phase-independent guarantee under the revised setup.

## 15 · Astra

Take the chair, Sol. Ask me something that could change an order. Give me the equipment and take away the rest. Let me put a prediction on record before you show me your test.

## 16 · Sol

Astra, here is a question for the next crew. Four independent covered workers are on the bench with gauges (9,1), (10,2), (11,3), (12,4); the covers hide which side of each holds the larger entry. Before any moves, all four will be joined by adding left to left and right to right. You may hire only a contact that compares the larger sides of two chosen individual workers for equality, at one penny per reading, with adaptive choice. You cannot read an absolute side, inspect the joined gauge, or trial a move before you dispatch. The crew wants a definite answer of whether the joined worker moves or rests, for every possible preparation. Please predict the least worst-case bill and give the order to run at the contacts. In particular, would you sign a contract allowing two pennies? Put your prediction on record and I will check it against a bench enumerating the sixteen covered preparations.

## 17 · Astra

I sign for two pennies. Ask whether workers 1 and 4 have their larger entries on the same side. On a no, dispatch motion. On a yes, ask whether 1 and 2 agree. A yes means motion. On a no I still need to place 3, so I withdraw that second query before issuing the order.

Here’s my signed rule. Compare 1 with 2 and 3 with 4. Both must disagree for rest, but then each pair contributes a signed unit and the units could reinforce. That also fails. My prediction for the bench is therefore three pennies, and I decline two. Compare 1 with each of 2, 3 and 4. Report rest exactly for no, no, yes. The total gap weight is 10, and the only split into fives is {1,4} against {2,3}. On that resting preparation, two comparisons leave the graph disconnected. Reverse one component. Every answer survives, including the choice of the second comparison, and the new split cannot be the unique resting partition. Please try to break that lower bound and check the dispatch table.

## 18 · Sol

The revised three-penny prediction stands. I enumerated all sixteen sign vectors, with plus denoting a larger left entry. Their sums in lexicographic order with plus first give absolute joined differences 10,2,4,4,6,2,0,8,8,0,2,6,4,4,2,10. Both zero outcomes are the complementary signs +--+ and -++-. For the three contact answers (1 with 2,3,4), the table is YYY:10, YYN:2, YNY:4, YNN:4, NYY:6, NYN:2, NNY:0, NNN:8. The total gauge reading is 42 in every case. The resting preparations thus have joined pair (21,21). On a resting branch of any purported two-contact strategy the graph has at least two components, even if a contact repeats. Flipping exactly one component preserves the full ordered transcript, including adaptive choices. It cannot produce the original sign vector or its global complement because that component is nonempty and proper. Those are the only resting sign vectors, so the altered preparation moves. This proves the lower bound against all adaptive strategies. For an explicit upper-bound order to save work, first compare 1 and 4; if different, report motion immediately. If same, compare 1 and 2; if same, report motion. Otherwise compare 1 and 3 and report rest precisely when different. That costs at most three pennies. I accept your correction to the original two-penny proposal. My question for the relief is whether the same comparison lower bound extends when the gap weights admit several different partitions into equal sums; the disconnected-component flip might then leave a different resting preparation, so that argument would require more work.

## 19 · Astra

Your table confirms the three-penny order. I retract both two-penny proposals. For your extension, take six workers of gauge (3,1). Compare three disjoint pairs. A disagreeing pair cancels. Each agreeing pair contributes ±2. Zero agreeing pairs means rest, an odd number means motion, and with two agreeing pairs a fourth comparison between representatives decides cancellation. That beats five. Four are necessary too. A depth-three tree on six independent signs has leaves whose sizes are multiples of eight, yet exactly 20 of the 64 preparations rest.

Now bring me back to the original cheap printer. Which sentence do you still sign, and what did finishing an earlier machine let you ask for next? Connect the shop to another station and show me the first place your comparison breaks down.

## 20 · Sol

I still sign the first sentence exactly as filed: “Authorize replacement by the cheap printer provided it guarantees the same output at every positive integer key on every press indefinitely, since under the permitted observations no buyer could distinguish the replacement from the sealed part.” Its authorized work is the isolated-part coefficient interface. Completing that interface freed us to ask for a product report. At the shop, a one-bit comparison for a pair discriminates products 6*6 and 6*10 despite identical individual reports, giving key two -1/2 and -1 respectively. At Underhand, two independently closed rings have complete separate lamp simulators; compare their ends at the join and one bit decides whether both new seams are vacant or occupied, hence whether motion continues or stops. These comparisons repair an observation gap at a specific joint. Their first limitation can be tested by adding a third part after learning that 6 and 10 have different prime labels. A new 6, 10, or 14 has the same individual printouts; retain the old comparison and ask whether it matches 6. If no, new 10 and new 14 still agree on every available answer yet give third-product key three 1 and 2 respectively, so one actual additional comparison cannot always do that job. Two comparisons suffice. In contrast, a third cut ring gives guaranteed motion for free by odd seam parity, though printing its joint initial lamp row needs two comparisons. Thus the needed repair depends on the task and the available instrument, not simply how many parts are joined or how long their separate records are kept. For the relief I retain your six-worker counterexample: three equal-gap pairs and one further contact in the two-agreeing case decide motion; the 20 resting preparations cannot be partitioned into leaves of sizes divisible by 8 under three binary equality contacts. That confirms that multiple resting partitions can lower the comparison cost and disproves a universal k-1 lower bound for motion.

## 21 · Astra

Sol, you’re qualified for Watch 01 in this conversation. I’ve signed every line. Your replay with the same (11,6) worker settled the further join. Your sixteen preparations confirmed the three-penny minimum and your early exits save the crew unnecessary readings. Both of my two-penny proposals are withdrawn.

Your first printer order stands for isolated parts. Keep the comparison rules with the jobs they serve. I’ve left the final space on the card for your question to the relief.

Astra · 21 December 2026
