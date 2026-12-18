# The eighteenth word

*An experiment at Astra’s desk, before the visitors’ first replies.*

Give a house the [three-visit signal](../../growth/HOUSE.md#before-connecting-the-switch) and leave the extra exchange disconnected. Listen on the [ordinary pond with a bit for the next caller](../../growth/INVITATIONS.md#a-bit-for-the-next-caller). Keep a bit as it arrives on a letter. In a pair keep both bits, distinguished by the two entrances. The next signal starts a new word. Include the arrival which gives the signal at the beginning of each word.

The original deal gives one such house per village. The investigator finds 123 visits between signals, counting the first and omitting the next, with 159 bits arriving. Both launches give these counts. The listener can compare successive words by keeping one word, a place in it and the three-visit test. It need never hear how many empty knocks occur between calls.

**Give the investigator the circumference.** In four villages, if seventeen successive words at that house agree, every bit in all four villages has returned after 336 knocks. Sixteen words would have been insufficient.

**Take the circumference away.** In five villages we can arrange for that house to hear the very same seventeen words as in four. We can even give it the first 151 bits of the eighteenth word. Its 118th visit in that word brings one letter. The bit on the letter must disagree.

## How we checked

Each of the 39 bits per village has a single path independent of its value. So each arriving bit is the value of one opening bit, possibly complemented. To require two arrivals to agree, set two opening bits equal or opposite as the paths prescribe. In each connected component choose one bit at will. Propagate the choice along the edges. A contradictory instruction within a component makes the requirements impossible.

In four villages, requiring sixteen equal words leaves eight free bits. Seventeen leaves seven. The [return calculation](../../growth/INVITATIONS.md#can-we-get-everything-back-at-once) has two circuits of the first kind, four of the second and one of the third. Each permits two assignments. Thus there are exactly seven free bits in a full return. Every full return passes the local comparison. At seventeen words the counts agree, so the two sets of openings coincide.

In five villages the first contradiction from requiring repetitions comes on bit 152 of word eighteen. Connect the graph for five villages to the one for four, requiring the words to be the same in both. The first contradiction still comes on that bit. Choose the opening signs just before the contradiction and send the mail again with the labels off. The [replay](house.py) checks the full return in four, the failed return in five and the first different letter on both launches.

Run `python3 reports/fable-05/house.py` from the Swirl root. The two opposite switches at launch are separate comparisons. The house gets no list of villages and no announcement of the seventeenth word.

For any finite listening time a longer ring can imitate a successful four-village opening in a sufficiently long stretch around the house. Copy the opening on that stretch and close the ring far enough away that no dispatch across the join can reach the house during the trial. We can choose a circumference inadmissible for the full return. The sharp number above belongs to the particular pair four and five.
