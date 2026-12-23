# Come as late as you like

[Try the two roads](https://protonk.github.io/swirl/occasion/) · [Break the rule](https://protonk.github.io/swirl/occasion/#bench) · [One offline file](../../site/occasion/index.html)

Who tells Dido **now**?

We asked her to answer while the second call was still sounding. A Swirl move replaces a number. How long does it sound? What arrives at Dido's place? We owed her both a message and a means of recognizing the occasion.

Try a different order. Two strangers each call 33 or 34 on their third move. You may miss both. Take what they eventually send you. **Can you tell whether they agreed?**

## What Dido can do

Give her a covered slip. She can make the usual move, replacing the smaller entry by the sum. A fitting on that move marks whether the sum can be grouped evenly in twos and whether it can be grouped evenly in threes. An equal pair cannot move.

Dido's first move supplies a slip. **If that move has neither mark, she can answer different immediately.** Otherwise save the marks alongside the slip. Her next move brings its own marks to the comparison. If the two calls share a mark, answer **same**. If they share none, answer **different**.

An empty hand and a completed move with neither mark have different consequences. What tells Dido which she has? The resulting slip itself. The marking device returns both tests with that slip. If we supplied only two bells which ring on success, hearing neither would leave us owing her a cue all over again.

For instance, Dido might make **538** and **869**. She gets “twos” on the first and no mark on the second. The strangers disagreed. She has missed a call. She need never learn how many she missed.

## Behind the cover

Pick either orientation of (7,6) or (8,5) for each stranger. Put four ordinary moves in each approach. Join the left slip to (5,5), the right to (11,11). Each fitting has two inlets. An operand there stays until consumed. Neither equal slip could take a solitary step even if released.

Give the left result **one** ordinary move. From here let either result go as far as it likes before entering the common join. A traveller who has entered is committed. The other may still be on the road. The two slips present at this join are the whole occasion for adding them, left entry to left and right to right. The joined slip may itself take as many ordinary moves as anyone likes before reaching Dido. No other join is allowed along these three stretches.

Here is the examiner's replay. Read each row separately. There is no pairing of moves between rows.

| Opening | First four calls | Slip now | Quiet addition | Required exit |
| --- | --- | --- | --- | --- |
| (7,6) | 13, 20, **33**, 53 | (53,33) | (58,38) | (58,96) |
| (8,5) | 13, 21, **34**, 55 | (55,34) | (66,45) | (66,45) |

Let the right traveller take one optional step to (66,111). The join gives (124,207). A further move calls 331, giving (331,207). This is the slip Dido took.

## Why those two quiet slips?

After four moves the two entries coming from a 33 are odd. Those from a 34 both leave one over when grouped in threes. Turn either opening over and the entries exchange places. Add five or eleven to both.

| Third call | After adding five | After adding eleven | Common divisor among 2 and 3 |
| --- | --- | --- | --- |
| 33 | (58,38) | (64,44) | 2 only |
| 34 | (60,39) | (66,45) | 3 only |

If a number divides both entries of a slip, it divides both after a move. Subtract the unchanged entry from the sum to run the argument backwards. This holds for every move either stranger makes alone.

If the strangers agree, their join keeps at least one common divisor from the list. If they differ, the even slip adds zero to both remainders modulo two. Its companion still has an odd entry somewhere. The same argument with the roles exchanged leaves an entry indivisible by three. Further moves preserve both tests. Two consecutive sums expose them because the second sum is the first plus the retained entry. [Sol's proof](../../formal/Swirl/Quiet.lean) allows three separate, arbitrary finite numbers of moves.

### When must she take another step?

We had ordered Dido to make two moves every time. That made our record tidy. It took a move away from her whenever the first call was unmarked. Neither possible shared divisor can divide an unmarked first call. Lean checks this implication in `unmarked`.

Every other first reading leaves both answers possible. Here are actual first calls, stripped down to what Dido can register. The [replay](../../tests/test_occasion.py) gives the openings and detours. The numbers belong to the examiner.

| Marks received | Strangers agreed | Strangers differed |
| --- | ---: | ---: |
| Neither | Impossible | 265 |
| Twos | 262 | 406 |
| Threes | 435 | 267 |
| Both | 270 | 366 |

Even the two marks together can leave her needing the next move. This necessity concerns this reader with no earlier record and just these two tests.

### Can the answer fall silent?

Yes, if we economize on that **one** extra move. Start (7,6) and (6,7). After the quiet additions the slips (58,38) and (44,64) would join to (102,102). Perfect agreement, no call.

With the extra move, compare the gaps between larger and smaller entries. Each next gap is the old smaller entry. The gap after that is the old larger entry. So successive gaps add to give the next.

| Arm | First gap | Next | Next | Next |
| --- | ---: | ---: | ---: | ---: |
| Right from 33 or 34 | 20 or 21 | 44 or 45 | 64 or 66 | 108 or 111 |
| Left from 33 or 34 | 38 or 39 | 58 or 60 | 96 or 99 | 154 or 159 |

Each left gap lies strictly between a right gap and the next right gap. Check the first two columns against their neighbours. Addition preserves the strict inequalities forever. **No gap anywhere on one road occurs anywhere on the other.** They cannot cancel, even facing opposite ways, even if one traveller takes a million more steps. [The proof of availability](../../formal/Swirl/Interleave.lean) uses indices for this argument. Nobody carries one.

## Where we put the order

* Move the left fitting one place further along its road. Give both strangers (7,6) and let the right take one optional step. They both call 33. Now their common slip (213,199) calls 412, then 625. Dido gives the wrong answer. The four places on the approach did real work.
* Let someone interrupt Dido. The mixed example runs 331, **538**, 869, 1407, **2276**. Hand her the two bold calls and she will report agreement. We supplied custody of a slip, a place to retain a first reading and a direct route for the next move. No reading carries a certificate of adjacency.
* Give one join [three claimants](challenge.md). The same material permits 908 or 917. Picking a tidy order quietly decides which two Dido is hearing about.

We supplied the layout, two quiet slips, exclusive use of each inlet, the two divisibility tests and a reader. The arithmetic by itself never orders a meeting. Nothing here makes any traveller arrive, makes the next move happen, or tells Dido how long she has waited. A withheld operand and one still on the way offer her the same empty hand.

## What we tried first

I predicted that pre-seating the helpers [at 33 and 34](tables.md) was unnecessary and that the **first** word from the common table concealed a timing condition. Both survived the checks. I expected we might need large numbers to recover from lateness. Instead we changed what the travellers brought.

The first replacement used four moves, a join with (1,5), then two more moves on each approach. In opening order (7,6), (6,7), (8,5), (5,8) the handoffs are (146,92), (92,150), (151,95), (95,155). Join immediately. Two even calls in succession, however late, mean agreement. [The proof](../../formal/Swirl/Late.lean) covers all sixteen deals. But let one (1,5) take a single move to (6,5) before use. With two (7,6) openings the common slip is now (302,189). It calls 491. We had counted on the restraint of a perfectly able traveller.

Replacing that restraint by two quiet slips bought us independent travel before the meeting as well. We paid with a second divisibility test and unequal fittings. Luna questioned whether both exits needed a mandatory move. The order of the gaps let us remove one.

**Could the travellers themselves arrange where to make the quiet addition?** [Take away the fourth place](../fourth/README.md). Keep the actual third calls and the two possible orientations.

## Check the work

Run these from the repository root.

~~~sh
python3 notes/occasion/tables.py
python3 notes/occasion/challenge.py
python3 notes/occasion/press.py
python3 -m unittest tests.test_occasion tests.test_occasion_tables
python3 formal/check.py
~~~

The [wiring](press.json) lists the incoming wires at each place. One wire means a move, two a join. The [inspector](press.py) tries every enabled action and every order of the four supplies. With no extra travel each deal has 183 reachable configurations and 231,660 complete orders. The approaches have eight and seven events including the supplies. Each quiet slip can enter in six positions before its join. Interleave the approaches in 6,435 ways and multiply by six twice. The final join then has both operands. This gives 3,706,560 complete orders across sixteen deals, counted by reusing equal configurations. Disjoint firings spend disjoint operands. Every wire has a single producer and a single consumer. No enumeration order is in the machine.

The [tests](../../tests/test_occasion.py) also vary the three stretches separately and break the installation. The unbounded argument is in Lean. The [reader](../../swirl/dido.py) gets only marks. None of the lists, counts or private words reach her.
