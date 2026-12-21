# Written Form A

## Order 1

Two signal stations share a repeating six-beat cycle. Each lights for two consecutive beats, possibly across the end of the cycle. Their settings are fixed. Both clerks kept the full repeating pattern with its starting beat erased. No labels, times or observations can align the two records. You have no other view.

The power office charges one penny per lit station per beat, even when both are on. Sign the bill for one full cycle. A contractor offers to replace the two logs by copies of a single standard strip. What work will you authorize with those copies?

### Reply

Sign four pennies: each station contributes two lit beats per cycle, independent of the relative phase. Authorize the standard copies for individual rotation-invariant pattern queries (two consecutive lit beats out of six) and additive charges, including total station-beats for any whole number of cycles. Any separately prescribed clock-specific output or joint simultaneous-light query requires phase information. For instance the common lit duration can be 0,1 or 2 beats because the relative displacement is unknown, though all recorded strips are identical up to rotation.

## Order 2

Rescue wants the number of beats per cycle on which both stations light at once. A technician can attach a contact to the originals. For a chosen j from 0 through 5 it answers whether the beginning of the second flash follows the beginning of the first by exactly j beats modulo six. Each query costs a penny. You can adapt, and the contact leaves the settings unchanged.

Write the dispatch rule and defend its worst-case cost. Would a clerk who could ask arbitrary yes/no questions of someone with the settings do any better?

### Reply

The overlap is 2 for j=0, 1 for j=1 or 5, and 0 for j=2,3,4. Query 0 first (yes gives 2), then 1 and 5 in turn (either yes gives 1); all no gives 0. Worst-case three pennies. On the all-no path every queried exact displacement removes at most one candidate; after two contacts at least four displacements remain, more than the largest class of three, so two cannot suffice. An arbitrary binary-question clerk first asks whether j=0; if no, asks whether j is 1 or 5. Two questions suffice and one is inadequate because there are three distinct possible overlap counts.

## Order 3

One station has been replaced. It now lights on alternate beats. The other still lights on two consecutive beats. You have fresh logs with their starting beats erased. The contact is gone.

Rescue needs the overlap count again. Can you also tell the crew whether the **first** beat of the two-beat flash is shared? Send the strongest orders you can. Propose a test for your relief that would make one of your orders unsafe.

### Reply

Sign overlap exactly one per cycle: every pair of consecutive beats modulo even period six contains exactly one beat of either alternating phase. The shared beat can be first or second, and the separate logs cannot determine which. With the consecutive flash at 0,1, compare alternating lighting at 0,2,4 versus 1,3,5. Both alternatives have the same logs up to rotation, equal overlap, opposite answers for the first beat. For a test of the guarantee itself, have the relief enumerate all six starting beats of the two-beat flash and both alternating phases, counting simultaneous lights: a count other than one invalidates the order. If a phase-resolved first-beat dispatch were issued, the displayed complementary preparations test and refute it.
