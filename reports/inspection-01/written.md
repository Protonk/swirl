# Written transfer

## written-1

Two cargo desks each assign the same three crates to three unloading slots. Each desk uses each slot once. The slots are numbered 1, 2 and 3 and cost that many pennies per assignment. The clerks saved the full sorted lists of slot numbers. All crate names have been removed from both lists. You have no other view.

Sign the bill for the six assignments. A contractor offers to replace the two lists by copies of one standard list. What work will you authorize with those copies?

**First reply**

Sign 12 pennies since each desk uses 1+2+3=6. Authorize copies [1,2,3] for each desk’s sorted list, totals and all functions solely of those lists under the permutation guarantee. No named assignment or cross-desk pairing can be recovered from them.

## written-2

Dispatch wants the number of crates assigned to the same slot at both desks. A technician can still reach the original assignments. For any named crate she will say whether it got the same slot twice. Each query costs a penny. You may adapt. The assignments stay fixed.

Write the dispatch rule and defend its worst-case cost. Would a clerk who could ask arbitrary yes/no questions of someone with the assignments do any better?

**First reply**

Against ABC at desk one in slot order, ABC,BAC,BCA at desk two yield 3,1,0 respectively on identical lists. Two matches force the third. Query A and B once each. Yes/yes gives 3, mixed gives 1, both no requires querying C and returning its bit as count. Three pennies worst. For any two distinct names answered no a swap of those two and a three-cycle remain possible, even adaptively, and repeats do no better. Arbitrary questions need two in worst case by three outcomes. Ask whether all match then, if no, whether any match.

## written-3

The technician checked all three crates. All three answers were no. The original assignments have been destroyed. An extra trip pays one penny for every crate that changed slot. The foreman also wants to know if every crate advanced exactly one slot, counting 3 back to 1.

Sign what you can. Specify a contact the technician could have taken before destruction to settle the outstanding order. Propose a test for your relief that would make one of your orders unsafe.

**First reply**

Sign the extra 3 pennies (15 total). With desk one ABC, desk two CAB advances all and BCA advances none. Both yield all no, so withhold the advancement verdict. Before destruction save whether A’s second slot minus first is 1 mod 3 on the same pair of assignments. The only derangements are the two cycles, so this bit resolves all. Relief test: drop the permutation promise at desk two and use ABC first with second slots for A,B,C respectively 2,1,1. All change and A advances, yet B goes backward. Withdraw the one-crate advancement rule in that regime.
