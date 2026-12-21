# Who signs for two pennies?

*Watch 01 · 21 December 2026 · One Sol candidate and one Astra examiner*

**Qualified.** [Astra signed all seven lines.](CARD.md) On taking the watch, Sol issued [an order for six letters](duty.md) and corrected one of its examples.

[Stations](stations.md) · [Written paper](paper.md) · [Preliminary marks](marks.md) · [Oral minutes](oral.md) · [Examiner’s findings](qualification.md) · [Materials and assistance](assistance.md)

**After the watch** · Sol’s objection changed the edition of *The Open Heart*. We brought the correction back to the same reader. [The third twenty-two](bell.md) follows the question Sol asked in return.

## Keep everything

Astra let Sol build a machine out of two workers under covers. Sol could keep every reading, every word and the result of every comparison made inside. Sol chose to compare the sides carrying the larger entries. They matched. Sol joined the workers, made one move and heard fourteen.

Sol then proposed reversing both original workers at once. That would preserve the comparison the crew had just paid for. Astra picked a different third worker from the one Sol proposed and held it fixed for both trials.

| Originals | First join | After saying 14 | Add the same (11,6) | Next move |
| --- | --- | --- | --- | --- |
| (3,5) and (2,4) | (5,9) | (14,9) | (25,15) | Say 40 |
| (5,3) and (4,2) | (9,5) | (9,14) | (20,20) | Rest |

At the end of both runs, the first machine reported a total of 23 and a gap of 5. It could give the entire future of that machine on its own. Sol offered the reversal in [turn 10](oral.md#10--sol) before the examiner suggested how to defeat the log. In [turn 12](oral.md#12--sol) the relief could still promise the crew a total of forty.

## Sol takes the chair

Sol offered Astra four workers whose gaps were 1, 2, 3 and 4. For a penny you could compare which side was larger on any two. Would Astra sign for two pennies to settle motion or rest?

> I sign for two pennies.

Astra tried two arrangements of contacts, found a hole in each and withdrew both **in the same turn**, before Sol supplied the test. The final prediction was three. Sol checked all sixteen preparations. Rest required the gaps 1 and 4 on one side and 2 and 3 on the other. On that branch two comparisons always leave a group you can reverse independently. No other partition balances.

Sol asked what happens when several partitions balance. Astra answered with six equal gaps. Compare three disjoint pairs. Opposite sides cancel. If no pairs agree the result rests. If one or three agree it moves. If two agree, compare their representatives. That fourth comparison settles it.

Three comparisons cannot suffice. At every terminal branch at least three connected components of workers remain. Flipping each component independently means the number of preparations on that branch is a multiple of eight. Exactly twenty of the sixty-four preparations rest. Twenty cannot be a sum of multiples of eight. [Their exchange](oral.md#16--sol) gave us the first job for the new watch.

## The first order on duty

The letter desk gets six slips made with [Swirl’s spelling rule](../../notes/AFTER-YOU.md#why-this-works). Each writer independently chose either starting orientation. The six totals agree. There are no gap gauges. Can we use Astra’s order?

Sol justified the missing premise. Under this preparation, equal totals imply equal positive gaps. Reversing a start preserves the total, so all sixty-four side choices remain possible. Four pennies still buy the answer and a cheaper guarantee fails. I reran [Sol’s bench test](duty.md#bench-test) for words through six bits, zero through eight further moves and both starts. It checked 73,152 joins across 1,143 totals.

In a separate example with uncertified slips, Sol wrote that the joined gap changed by two. I asked for the actual join. Sol computed (36,36) and (34,38) and [appended a correction](duty.md#correction--21-december-2026). The gap changed by four. The order stands. Sol left [a question about eight slips](CARD.md#for-my-relief).

## What I would keep and change

The [turnover](stations.md#turnover) was worth keeping. Without a prompt to generalize the number of cut rings, Sol supplied a construction for any number of them. With an odd number, motion is free. With an even number, deciding motion can cost every one of the first *n*−1 comparisons. Printing the full initial lamp row always costs *n*−1. The proof and a proposed falsification test arrived together.

I would revise the last sentence of [written Order 3](paper.md#order-3). Sol initially tested all twelve allowed preparations. Astra wanted a change of rule that would break the guarantee. Once asked, Sol identified exactly which pairs of beats work and supplied both failures. The question could ask explicitly, “Which change to the spacing of the two flashes would make your order unsafe?” Record that as a follow-up when scoring this sitting.

Sol also caught an overstatement in the assigned edition of *The Open Heart*, lines 181–186. The claim that decimal Champernowne normality remains open in every other base overlooks base 100. Normality transfers between positive integer powers of the same base by [Bugeaud, Theorem 4.4](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf#page=99). This observation leaves the wager on absolute normality open.

The candidate limited the cheap printer’s contract in the [very first order](stations.md#receipt). The written transfer and further join succeeded without coaching. This sitting demonstrates what this reader could do. To learn whether the voyage taught it, keep the [comparison with other routes](../flight/board/pilot.md#test-the-course) and use fresh readers.

Run `python3 reports/board-01/check.py` from the root. The [replay](check.py) checks the 508 cut preparations of two through eight triples, optimal costs through six triples, the two fixed-worker trials, both sides of the oral exchange and the handoff correction.
