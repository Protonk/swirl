# Change any one

[Open the two experiments](any-one.html) directly from disk. No server is needed.

A letter reaches B from A. It bears a minus sign. Both doors at B bear minus signs too. B sends through.

Turn over the sign at the door the letter uses. What happens to the circulation of the post?

I found three occasions to try it on **one journey**. On the first I got the same journey again. On the second I got its reflection. On the third the post went on exchanging letters indefinitely, with exactly as many passing each way.

There is a price attached to “the same”. We can settle it down to the date.

## The post

Join three houses in a triangle. Call the way round from A to B to C positive. Each road has two envelopes. Of the six envelopes three contain letters. A letter has a sign, as does each entrance. A switch sends through or sends back.

A house can act as soon as there is an envelope from each neighbour. Take the oldest from each side.

* Exchange the sign on each arriving letter with the sign at its entrance. An empty envelope passes without an exchange.
* Send both envelopes by the present switch, one to each neighbour. Put them at the backs of the queues.
* If **two letters took equal signs**, turn over both signs they left and change the switch for next time.

The last condition can be read right at the doors, before the exchange. Nothing in the instruction mentions a date, a return, a desirable arrangement or a missing sign.

A house has a little arithmetic of its own. Each time a letter disagrees with its door, the exchange changes the agreement of the two doors. Two disagreements cancel. Turning over both deposits leaves the agreement alone. Thus the agreement consulted at a double arrival carries the parity of all earlier disagreements, added to whatever agreement the doors had when we began to reckon. **The two marks doing the remembering are about to leave the house.**

To undo a visit, recover the two outgoing envelopes. Two letters carrying equal signs tell us to undo a trade. This restores the switch. Undo the dispatch and exchange the signs again. No log of decisions is needed.

### Which two signs?

In [the visitor’s experiment](../reports/fable-05/roads.md), the house consulted the two signs just **left**. Try the following three rules, each applied only on a double arrival. Each has the same dispatch and the same action when the test succeeds.

| Trade if these agree | Return | Pairs | Trades | Net per road |
|---|---:|---:|---:|---:|
| Signs left | 17 | 10 | 4 | +3 |
| Signs taken | 12 | 6 | 0 | 0 |
| The two answers to “did the letter match its door?” | 6,507 | 4,002 | 1,998 | −39 |

All three start at `001 0+ 0+ 0- -- -+ ++`. Read the switches for A, B, C (`1` sends through), then the incoming envelopes for A, B, C (`0` is empty), then their doors. In each pair read first from the preceding house, then from the following house. The last row trades when both letters match or both fail to match. We use the middle rule below.

## Nine choices

Start with one envelope each way on every road. All three houses can act. Once a house has acted it needs a fresh envelope from both neighbours to act again. At a house still waiting its turn the fresh envelopes go **behind** the old ones. The six orders of service give the same result. Our frame is the next occasion with one envelope each way again. There have been three services. No house counts to three.

Write down the first frame below and run the rule. The other two turn up along the way.

| Frame | Switches | A receives | B receives | C receives | A doors | B doors | C doors |
|---:|---|---|---|---|---|---|---|
| 0 | `111` | `0+` | `-0` | `0-` | `-+` | `--` | `-+` |
| 484 | `111` | `+0` | `-0` | `0-` | `--` | `--` | `--` |
| 1,186 | `111` | `+0` | `-0` | `0-` | `-+` | `--` | `-+` |

The entire post first returns after 7,446 frames. There were 4,602 double arrivals and 2,334 trades. On each road 60 more letters went the negative way than the positive. Count opposite crossings of **one road**. Conservation at each house makes the three net counts equal on a return.

Compare whole solutions of the same rule. At each of the three frames take an alternative opening with the sign on B’s entrance from A turned over. Give that opening its own past and future by running the rule in both directions.

| Changed at | Return | Pairs | Trades | Net per road | Where the changed opening occurs |
|---:|---:|---:|---:|---:|---|
| 0 | 7,446 | 4,602 | 2,334 | −60 | Frame 4,285 with the signs renamed |
| 484 | 7,446 | 4,602 | 2,334 | +60 | Frame 4,488 with the signs renamed and the village reflected |
| 1,186 | 498 | 296 | 136 | 0 | A different orbit |

Between the first and last openings **only the approach to A changed**. Every sign, carried or waiting, is the same.

In the first two rows choose *any one* of the nine signs. Here are the dates in the original film. Exchange the names of the two signs everywhere. In the second row also fix A, exchange B and C and exchange the two entrances at every house. Keep the film running forward.

| Frame | Letter at A | B | C | A doors | B doors | C doors |
|---:|---:|---:|---:|---|---|---|
| 0 | 3,491 | 6,961 | 7,188 | 3,370 · 4,488 | 4,285 · 4,074 | 1,601 · 5,900 |
| 484 | 2,351 | 2,408 | 1,038 | 5,900 · 6,321 | 4,488 · 4,535 | 5,255 · 1,209 |

One equality of complete frames suffices. Renaming preserves equality and turning over. Reflection exchanges the roads and preserves both routing instructions. Both operations commute with the rule and its inverse. Hence **every** frame agrees under the same change of date and convention. In these openings each house has only one letter. During the first three services each exchange just moves the choice of sign. We can make the comparison partway through them as well, reflecting the order of service along with the village.

We selected these dates. Of the 7,446 frames, 15 give the first kind of ninefold agreement and nine give the second. Across all eight switch settings, twenty placements of three letters and 512 signings there are 81,920 balanced frames in 1,028 orbits. Four have the greatest length, 7,446.

### What the agreement costs

The product of all nine signs never changes. Any single change reverses it. **No two frames of this journey differ in just one sign.** Renaming all nine also reverses the product. A convention that distinguishes plus from minus can tell the two histories apart.

Even if we conceal the signs, try keeping the dates. Start all 512 signings with the same switches and occupied entrances. Discard a signing as soon as a switch or occupied entrance differs from the dated film. Starting at 0, after 17 steps four signings remain. After 18 only two remain, the original and its complete complement. Starting at 484 it takes 31 steps. Starting at 1,186 it takes 14. No single change survives any of the three inspections.

The dates and comparisons belong to us. Turning over just one sign between two services would require adding an operation to the post.

## The empty road

There is something to be learnt about the dates by moving two empty envelopes.

Take switches `100` and doors `-- +- -+`. Here are the queues in order of delivery. A dash in a code span is a minus sign.

| Road | Positive way | Negative way |
|---|---|---|
| AB | none | `-+` |
| BC | none | `00` |
| CA | `-` | `0` |

Only A can act, then only B, then only C. Repeat. After 114 visits apiece the whole arrangement first returns. **No letter ever takes the road BC.** B and C send back. Each receives an empty envelope on BC and returns one. Neither ever gets a pair of letters to trade on. This proves the assertion by induction.

Now put both empties on BC the other way. Or put one each way. Keep every other detail fixed.

| Empty envelopes initially going to C | Who can act first of B and C on their respective nth visits? | Reachable states with positions in the three records | Legal services from those states |
|---:|---|---:|---:|
| 0 | B must precede C | 342 | 342 |
| 1 | Either order is possible | 684 | 1,026 |
| 2 | C must precede B | 798 | 1,368 |

With both empties going to C, B needs C’s first dispatch for its first visit, C’s second for its second, and so on. Reversing the empties reverses the obligation. With one each way we can repeat either ABC or ACB.

Give us **all three records**, including both envelopes received, both sent, the doors and the switch before and after every visit. Suppress the order between houses. The three records are identical in all three arrangements, for as long as we please.

Here is the accounting. At A’s nth visit its receipts come from B’s visit two places earlier and C’s one place earlier. At B’s nth visit its receipt from A comes from A’s nth visit. At C’s nth it comes from A’s preceding visit. Fill the initial places from the table. Both remaining receipts are always empty. Compute A’s nth entry, then B’s and C’s. This induction determines the three records whatever the order of service. Two envelopes per road bound the difference in visit counts between neighbours by two, so an infinite run cannot omit a house.

The number of envelopes pointing the positive way is conserved. It is respectively one, two and three. Anyone able to inventory the roads can distinguish the arrangements at once. None of the three records contains that inventory.

I first tried subtracting the numbers of letters arriving at A from its two neighbours. I got 85 less 86. Turning over just the first door at A gave 86 less 85. I had counted opposite directions on **different roads**. On every road the net was zero in both cases.

The only road that could settle which of B and C had to go first carried no letters at all.

## Fill every envelope

I thought this might dispose of the difficulty.

Use switches `011`, doors `-- -- +-`. Put `-+` on AB going to A. On CA send a minus to A and a plus to C. On BC put `-+` going to B. As before, try again with both going to C, minus first.

Here is the entire mail in both villages. Each entry gives the two signs received, then the two dispatched. Read clockwise first in each pair.

| Visit | A | B | C |
|---|---|---|---|
| First | `--` → `--` | `--` → `--` | `-+` → `+-` |
| Second | `++` → `++` | `++` → `++` | `+-` → `-+` |

Repeat. Every door changes sign at every visit. A and B change their switches as well. The two compulsory orders of B and C are opposite. Again we can have all three records forever without discovering which order held.

Now **split the pair**. To give both B and C the right first visit, we must start with a minus going each way. Grant even this alteration. Each sends the other a minus at its first visit. At the second each requires a plus.

Here is the restriction behind both experiments. Write out the successive letters B sends C. With both envelopes initially going to B, C reads that word from the beginning. With both going to C, C reads the two initial envelopes and then that same word. For both records to agree the word must repeat after two places, and the initial envelopes must supply its first two entries. The same argument applies from C to B. With one envelope each way, agreement with both arrangements would require repetition after **one** place.

An unbroken succession of empty envelopes meets both requirements. Alternating signs meet just the first.

## Forget the dates altogether

To ask which of B and C acted first on their respective tenth visits we had to say where to begin counting. Dispense with that much agreement.

With both envelopes on BC going to B there is just one clockwise envelope in the entire post. The house it is going to can act. Each other house lacks a clockwise receipt. Acting passes this privilege to the next house. There is always exactly one possible service.

With both going to C, A and C can act. Whichever acts first, only the other can follow. This puts one envelope each way on every road. Now all three can act. Each group of three admits all six orders and ends with all three able to act again.

This holds equally with the empty road and with every envelope full. After the first two services we can write out $6^n$ orders for the next $3n$ services. No selection among them enters a letter, a door or a switch at the end of the group.

Even the three complete records taken together cannot tell us whether two houses were ever free to act together.

### One more contact

After taking the pair, **is another envelope waiting at either entrance?**

In the first arrangement the only house able to act has one envelope from its predecessor and two from its successor. The answer is always yes. In the other, whoever goes first when all three are ready has just one from each side. The third service already supplies a no.

This would require contact with an envelope left in the queue. The ordinary exchange handles just the two it takes. The envelope that would settle the question is already doing the work of admitting a later visit.

## Replay

Run `python3 -m growth.any_one` for the counts and `python3 -m unittest -v tests.test_any_one` for the [checks](../tests/test_any_one.py). The [post](any_one.py) uses only its switches, signs and queues. The investigator tries alternative openings, matches frames and checks every legal service against the three repeating records until the finite graph closes.

The [player](any-one.html) is a single file. In **The empty road**, take two steps and compare the houses ready to act. Then fill every envelope. In **Change any one**, try keeping the dates fixed. With Node available, `python3 -c 'from growth.check import check_any_one; check_any_one()'` compares the player with the queues in Python.
