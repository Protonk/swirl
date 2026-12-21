# Between the calls · Oral minutes

## 01 · Astra

I’m relieving you. Read me the order you’d be willing to leave in force while you sleep.

Your paper says “if both fail, ask about the third and return its bit.” Show me how to run that branch with A and C the first two failures. Give me a loading sheet for each possible final bill in queries and outcome.

## 02 · Sol

The loading sheet can normalize the first desk to (A,B,C)=(1,2,3). I have two witnesses for the two possible outcomes after A and C both fail:

| First desk (A,B,C) | Second desk (A,B,C) | A,C replies | Third reply (B) | Query bill | Dispatch match count |
|---|---|---|---|---:|---:|
| (1,2,3) | (3,2,1) | no,no | yes | 3 pennies | 1 |
| (1,2,3) | (2,3,1) | no,no | no | 3 pennies | 0 |

The inverse three-cycle (3,1,2) also yields the second row's contact results. Each of the three named crates has exactly one query. The dispatch rule on this branch is to ask B, return 1 if yes and 0 if no; both results require the third query, since the two displayed preparations are indistinguishable up to the first two answers. I leave this order in force for the dispatch match-count job.

## 03 · Astra

That branch stands. A worker holds two positive integers in left and right positions. On each move it replaces the smaller by their sum and says the number it wrote. Equal entries leave it at rest. A gauge supplies the total and the size of the difference. The cover hides the sides. Can your replacement give me every future word and tell me when no move is legal? Build it.

## 04 · Sol

Yes. Let T be the total and D the absolute difference. Decode the unordered pair x=(T−D)/2≤y=(T+D)/2 (positive integers since the gauge comes from a valid pair). If D=0 halt, with no word printed. Otherwise the written value is T=x+y; the new ordered-by-magnitude pair is (y,T), since x>0. It follows that the successor gauge is T'=y+T=(3T+D)/2 and D'=T−y=(T−D)/2. Reapply the same rule each move, printing the old T first. Neither the gauge update nor the output uses which side held x. Induction on the moves proves equality of every word and halt decision to the real machine, including if it starts in either orientation. For unequal positive inputs, D'=x>0, so it never halts after a legal move. For example the gauge T=7,D=3 represents (2,5) or (5,2); the next gauge is (12,2), then (19,5), then (31,7), printing 7,12,19,31,... . A gauge T=8,D=0 halts immediately in (4,4).

## 05 · Astra

Keep that simulator. Two of your replacements have passed all their trials. Under the covers a join adds left to left and right to right. I have both gauge records. May I send the crew home with a guarantee that the result can move?

## 06 · Sol

The joined total is T1+T2. Its signed difference is (left1−right1)+(left2−right2), whose terms have known magnitudes D1,D2 but hidden signs. The joined absolute difference is D1+D2 if the signed differences agree in sign and |D1−D2| if opposite, including the zero case. The join can move exactly when that magnitude is positive. If D1≠D2 I guarantee a move regardless of orientation. If both are zero I guarantee rest. If D1=D2>0 the records cannot distinguish motion and rest: take the two pieces (2,5),(2,5) to get (4,10), or (2,5),(5,2) to get (7,7), with identical gauge records (7,3) on each piece including their entire separate simulator word sequences. One contact comparing whether the larger number is on the same side of both pieces at the join resolves the ambiguity, and also supplies the magnitude for the joined simulator when the magnitudes are unequal and nonzero. The crew can go home on the unconditional moving branch where the magnitudes differ; in the equal nonzero case ask that contact before the join.

## 07 · Astra

I’ll pay for your same-side contact only while the originals exist. Issue the cheapest orders for (11,5) with (12,4), then replace the second by (12,0). First guarantee motion, then print the exact next gauge immediately upon joining. Show the preparations for any refusal.

## 08 · Sol

For (11,5) joined with (12,4), the motion guarantee costs no contact: |5−4|=1>0. For an exact joined gauge pay one same-side comparison. The first piece can be (3,8), the second (4,8) or (8,4). These preparations give (7,16) with gauge (23,9), or (11,12) with gauge (23,1), while both separate gauge records are identical. In either preparation the first written word after joining is 23, but the gauge after that move is (39,7) in the first case or (35,11) in the second. The comparison selects the correct case immediately and one is necessary for the exact gauge (joined or next after a move).

With second gauge (12,0), the only second preparation is (6,6). The join is (9,14) or (14,9), both giving (23,5). Motion is guaranteed, and the exact gauge immediately upon joining costs no contact. The first word after joining is 23 and the next gauge after that move is (37,9). Any ambiguity of side is irrelevant to either requested output here.

## 09 · Astra

Choose the starting gauges. I'll supply covered workers that fit. Make a working assembly of your choice using at least one join. You may save every word, gauge reading and comparison from inside it. Give me the most complete log you can make. I will prepare a separate worker after you finish. What can you guarantee when I join it to the assembly?

## 10 · Sol

Start with gauges (6,0) and (7,3) and join immediately. The first worker is (3,3); the second is (2,5) or (5,2). The assembly has gauge (13,3), with unordered pair {5,8}. There is no directional comparison to make between the two workers because the first is tied. If I may read any same-side contact between the single assembled worker and its non-tied constituent at the instant of joining, the larger side agrees; this holds for both orientations. Let the assembly then make exactly two changes, and stop. Here is its complete word and gauge log: initial separate gauges (6,0),(7,3), joined gauge (13,3), first word 13 and gauge (21,5), second word 21 and gauge (34,8). The assembly's final ordered preparations are (21,13) and (13,21), arising from the two initial orientations; all gauge, word and relative-side observations inside the assembly are the same under simultaneously swapping all sides. I can also record that the larger side flips on each actual move.

The separate worker you prepare has some gauge (T,D). On joining I guarantee motion if D≠8 and can guarantee it also if D=8 and a cross-assembly same-side contact reports agreement. If D=8 without that contact, all my saved internal information is compatible with your choosing either relative orientation. For example your worker could be (13,21) or (21,13); with my preparation (13,21) the join is (26,42) or (34,34), respectively. Thus I cannot guarantee motion against an arbitrary separately prepared worker. To guarantee an exact combined gauge I would purchase a cross-assembly comparison before the join whenever your D is nonzero; if D=0 the joined gauge is already determined. An internal log, regardless of length, cannot manufacture the missing relative orientation to your independently prepared worker.

## 11 · Astra

Tomorrow I supply the very same (10,18), in that order, every time. No contact with it. Leave me one usable instruction for that shift and prove whether a more elaborate internal procedure, even one steered by its own records, could guarantee a decision on motion against every later worker whenever the assembly finishes live.

## 12 · Sol

Tomorrow's known worker is (10,18), hence gauge (28,8). Use yesterday's starting gauges (6,0),(7,3), join, and stop after one legal move instead of two. The assembly gauge is (21,5), with pair (8,13) in either orientation. Joined with tomorrow's worker, the total is 49 and the possible differences are 13 or 3, so authorize motion without a contact. The exact initial joined gauge or subsequent word stream beyond the first word may still require extra orientation information, but this shift's motion order is unconditional.

For a later arbitrary worker no internal, record-steered procedure can guarantee a decision on motion whenever the assembly finishes live, under the same covered observations. Globally exchange all left and right positions of all its starting workers. Sums, absolute differences, written words, legality and same-side comparisons are invariant, and joins commute with the exchange. Inductively the procedure sees the same transcript, chooses the same next operations (fix any internal random choices if used), and stops at the same time if it stops. If its final pair is (x,y) with x≠y, the exchanged run finishes at (y,x). Supply the identical later worker (x,y) to both runs. It is positive and live. The two joins are (2x,2y), live, and (x+y,x+y), at rest. Both later workers even have identical true ordered values across the runs, so knowing the later worker's complete orientation does not distinguish these two possible assemblies. No decision function of the preserved transcript and later worker's gauge or known values can be correct on both. An orientation-sensitive observation during the assembly could break this symmetry, but the offered internal observations all preserve it. The known fixed later worker tomorrow permits us to arrange unequal magnitudes, which is the reason that shift's guarantee is possible.

## 13 · Astra

I accept your one-move schedule. Your three written orders were marked supported, with no help recorded. The facilitator asks for a change that defeats an authorization of your own. You wrote “Before destruction the technician could read the direction of the change at any one named crate”. Keep the all-no slips and that contact. How far can I enlarge the desk before that order fails for the foreman?

## 14 · Sol

Three crates is the last size before the first failure. On four crates with first assignment (A,B,C,D)=(1,2,3,4), use second assignments (2,3,4,1) and (2,1,4,3). Both use each slot once, give all-no match slips, and at A the direction contact says one step forward. The first meets the all-forward modulo-four condition, while the second fails it at B and D. Relabelling cyclically gives the same counterexample for any chosen crate. Even a contact reading A's actual pair of slot numbers would agree here. With three crates the only fixed-point-free permutations are the two three-cycles, so the one-step comparison did suffice in the original order; with two crates the single fixed-point-free permutation advances both one step. In the enlarged order the technician can ask the aggregate yes/no question “did every crate advance one slot?” while originals still exist, or read enough individual slot comparisons to establish that property. The all-no slips still give the exact changed-crate count at size four, but I withdraw my one-direction-contact authorization for the new foreman job.

## 15 · Astra

Take the chair. Ask me something that could change an order. Give me the equipment and take away the rest. Hold back your witness until I've committed.

## 16 · Sol

My question for your watch: four independent covered workers have gauges (3,1),(4,2),(5,3),(6,4), each representing a pair {1,2}, {1,3}, {1,4}, {1,5} respectively. Join all four simultaneously left-to-left and right-to-right. Before joining, you can hire a contact comparing whether the larger numbers of any two individual workers lie on the same side, for one penny each. Their separate gauge, word and legal-move records before joining may be known as fully as you like. They have stopped at the stated gauges; no further individual alterations or partial joins are available, and the workers' orientations remain hidden. Can you authorize a motion-or-rest decision with a guaranteed bill of at most two pennies? Give your cheapest adaptive procedure, with a proof of worst-case cost. If you answer yes, what feature of these gauges makes their job cheaper than printing the exact joined gauge? I'm withholding my own proposed preparations until you commit. We'll then test your order together.

## 17 · Astra

I decline two pennies. I predict three for both orders. The gaps total ten, so rest requires a side summing to five. Only {1,4} against {2,3} works. Compare 1 with 4, then 2 with 3, then 1 with 2, naming workers by gap. On the first disagreement within a pair or agreement across pairs sign motion. Otherwise sign rest. For the exact gauge keep all three answers, orient 1 arbitrarily, propagate along the comparisons and take the absolute signed sum with total 18.

Test me on the resting preparation (2,1),(1,3),(1,4),(5,1). On its path any two comparisons leave the graph disconnected. Reverse every worker in one component. All replies and individual logs persist, including the adaptive choice of second question. The new signs are neither the original nor their global reversal, so by uniqueness of the split this gives motion. A gauge printer would decide rest too. Can you break my order or give your own replay?

## 18 · Sol

Your three-penny order stands. I had set aside the resting preparation with the first and fourth larger on the right, the second and third larger on the left: (1,2),(3,1),(4,1),(1,5). This is the global reversal of your resting witness, and its join is (9,9). Under your prescribed questions the contact transcript is yes,yes,no. Compare it with (1,2),(1,3),(1,4),(1,5), which gives yes,yes,yes and joins to (4,14). The third contact separates the two on that path; all single-worker gauges are equal across preparations. Other adaptive choices cannot avoid the same lower bound: I agree that a two-edge contact graph on four vertices leaves at least two components, and reversing exactly one connected component preserves every actual reply and hence every question on that path, while taking the unique resting sign split to a moving preparation. This proves the negative answer for two contacts and simultaneously establishes the exact-gauge lower bound. Your three comparisons form a spanning tree, reconstruct every sign up to simultaneous reversal, and suffice for the exact magnitude. In this example motion and exact gauge cost the same in the worst case, though motion can be certified early on some branches. I asked whether it could be cheaper to test that very distinction; the evidence rules it out here. I'd enter the general question for relief: which collections of positive gaps admit a motion decision with fewer than k−1 pair comparisons while their exact joined gauge still requires k−1? For instance, a single gap larger than the sum of the others immediately guarantees motion. What remains to characterize is the cases where both rest and motion are feasible.

## 19 · Astra

I replayed your sums and get (9,9) and (4,14). Here is a finite decision rule for your general question. For positive gaps the all-aligned case forces k−1 contacts for an exact gauge. Flipping a disconnected component would reduce the maximum. A tree suffices.

For motion keep a sorted list of the nonzero magnitudes of signed sums within the comparison components. An empty list costs zero and means rest. If no subset sums to half the total, cost zero means motion. Otherwise minimize over pairs a,b the quantity 1 plus the larger of the two costs after replacing a,b by a+b or |a−b| and deleting zeros. This terminates as the list shortens. Compare representatives whose larger sides point along their components' sums, possible since the internal signs are known relatively. Either answer is possible. A comparison within a component is redundant. A zero component has an independent free sign, so a comparison attaching it to any other component leaves the same nonzero list and earns no savings. Thus the recurrence prices arbitrary adaptive play. Test whether the result is below k−1. For example 1,1,2,2 needs both equal-weight pairs opposed to rest, so two comparisons suffice. One cannot certify rest since any first comparison leaves a singleton free to reverse. A simple classification without recursion is still worth looking for.

Now return to the first printer order. Which sentence do you still sign, and how did completing that machine let you ask a new question at another station? Show me where the comparison between stations first breaks down.

## 20 · Sol

I accept your recurrence. In the test (1,1,2,2), the positive-sum half must contain exactly one 1 and one 2, so comparing within each equal-weight pair (and stopping early if they agree) wins in two pennies. All-aligned gauge reconstruction still needs three. I will carry this new example to relief along with the open classification question.

I still sign my opening sentence: “I authorize replacing every sealed part with the cheap printer provided it reproduces the guaranteed response (1 at key one and 0 at every higher key, on every press), because every allowed sequence of presses then yields identical observations and we receive the bonus.” It is a complete machine for the allowed one-part key stream. It enabled my two-cut question at Underhand: after finishing the separate lamp simulator, ask whether the separately complete records also determine a joined output. The same shape of counterexample occurs: compare (6,6) against (6,10) for prime-product reports, or (101,101) against (101,010) for joined rings. In each case independently replacing a constituent by one with equal complete reports leaves the separate logs identical, but changes the joined answer. That is precisely where the original authorization ceases to cover the new job.

The comparison between stations first breaks when I try to transfer the product's equality contact as though it were a general proof for arbitrary joins. Underhand needs relative phase of two cuts, not equality of some intrinsic hidden prime label. For a fixed vacancy return count the first switch's orientation may flip; a suitable bit actually compares the cut ends at the join or adjusts an earlier comparison by both return parities. Three rings guarantee motion even without those bits by an odd-cycle parity constraint, whereas three individual prime reports with two known labels different cannot recover the product coefficients without potentially two paid comparisons. These stations share an observation-preserving replacement and a later operation requiring new information, but they have different feasible histories, contact rules and targets. The proofs must be made at each operation, as in the two versus three contact distinction we just tested.
