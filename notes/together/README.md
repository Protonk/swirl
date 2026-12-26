# Walk five. I’ll walk eleven.

I have (147,76). You have (76,147). We each kept an appointment. Each of us can help fill the place we just made.

Put our papers together and we get (223,223). We’re finished.

**Keep yours still. I’ll make one addition.**

```text
    mine         yours       together
 (147,223)  +  (76,147)  =  (223,370)
```

Now we can say 593. If we both took that extra step we’d have (370,370).

The question [left at the last meeting](../underway/mirrors.md) was whether we needed to keep two papers from the same meeting together. We let them change hands. One extra step works for any two travellers who pass the last check. Then we took the checks away.

| Final checks kept | My additions | Yours | Total before joining |
| --- | ---: | ---: | ---: |
| Both | 1 | 0 | 1 |
| Mine | 1 | 2 | 3 |
| Neither | 5 | 11 | 16 |

These are the least totals for **two fixed walks followed by one join**. Each road gets one actual traveller from a successful second meeting. The walks start at departure. Neither of us has to see the other paper, know how many other desks there are, or wait for a message that the work is over.

## Who let us out?

Here are the parts of [the machine](../underway/README.md) we kept. On each positive paper, replace the smaller entry by the sum, keeping the columns in order. A join adds the two left entries and the two right entries, spending both papers. If the entries agree there’s no move.

A first meeting gives us a joined paper and a visitor who walks away with the result of an addition. Send the visitor on to set up the next desk. Send the joined paper to a traveller who has already written 9. **Any first meeting can supply that paper.** Keep one delivery per traveller. Nobody turns a slip over or uses one twice.

At the second desk the large mark is $D$ and the small one $x$ is 3 or 5. To open it, the traveller must keep $D$ and write a word whose reflection about $D$ is $x$. So the departing traveller holds

$$
D,\quad 2D-x
$$

in either order. The two residents join. A miss leaves them at the desk and gives us no traveller on this outlet.

The optional **final check** compares the reflections on the joined residents and the departing traveller before either moves again. This is the extra comparison after the hit. We keep the contact that opens the desk throughout.

### How the two 147s got here

Start three copies. In the first two, workers with (30,1) and (33,1) meet a visitor with (3,34). In the third, (11,23) and (34,3) meet (3,37). Leave the first joined paper at home and exchange the other two. Keep each moving visitor on its own route.

| At the first two desks | First | Second |
| --- | --- | --- |
| Joint delivered | (63,65) | (68,60) |
| Add the traveller’s (7,9) and the holder’s (1,2) | (71,76) | (76,71) |
| Hit the marks 76 and 5 | (147,76) | (76,147) |
| Residents join | (43,81) | (43,81) |
| Both reflections | 5 | 5 |

The third desk misses. We don’t need to hear about that. Either successful joined resident can cross to (124,81) and leave a vacancy. The two travelling papers together are exactly the stopped join we started with.

I had expected each successful exchange to leave the same papers as an ordinary run. The second 147 broke that prediction. [Why two successes out of exactly two were misleading](pair.md).

## Why a single addition works

Call the distance between the two entries the gap. To stop a join, the papers must have equal gaps pulling in opposite directions.

Let the first visitor erase $p$ and keep $k$. Its own addition, a join with (3,2) and a crossing make $D=2k+p+5$. At the last check the traveller reflects to $x$ and the residents to $x+p-3$. The [calculation](../underway/mirrors.md#read-the-visitors-erasure) uses only the local visitor and the successful hit, wherever the joint came from. Agreement forces $p=3$, making $D$ even.

The gap on departure is $D-x$. After one addition it’s $D$. One checked paper stays still with an odd gap. The other moves once and has an even gap. They can’t cancel.

Give up one check. The checked traveller can still bring an even gap by walking once. On the other road two additions give a gap of $2D-x$, always odd. For instance, (77,40) walks to (77,117) while (71,37) walks through (71,108) to (179,108). Join them to get (256,225).

It matters which road has the check. Leave the unchecked (83,43) still. Move the checked (77,40) to (77,117). Their join is (160,160).

What if we know [at least one passed](shorter.md#someone-checked-one-of-them) but either could have taken either road? We’re back up to sixteen additions.

## Take away both checks

The gap after a move is the lower entry before it. The new lower entry is the old higher one. From the two gaps $D-x$ and $D$, each next gap is the sum of the previous two.

| Steps | Gap | Remainder on division by eight |
| ---: | --- | --- |
| 5 | $8D-3x$ | 7 or 1 |
| 11 | $144D-55x$ | 3 or 5 |

The two sets of remainders are disjoint. The arithmetic does this work even when we give neither traveller a way to read a remainder.

Try the same two papers that just stopped at 160.

```text
 (83,43)    five steps   ( 544,  879)
 (77,40)  eleven steps   (9053,14648)
                         ------------
                         (9597,15527)
```

The first desk’s joined residents (46,24) cross into the empty place and write 70 on the right. Offer our result there. It writes 25124 on the left and comes back. Offer that very paper again. It writes 40651 on the right and stays.

We spent two travellers to fill **one** vacancy. The other desk still waits. At any genuine vacancy the same [return rule](../room/side.md#how-much-of-the-road-must-reach-the-desk) needs at most four consecutive offers. Nobody supplied the visitor who might open the newly filled desk.

## What the builder paid

There are two entrances and a place to wait at each end. A worker makes an addition at each station along a road. The join needs both papers. The first to arrive may wait indefinitely. Waiting tells nobody whether another paper exists. A checked entrance takes its input only from an actual successful check. The fixed roads supply the difference between our jobs even when the two arrivals look identical.

With permission to compare the written columns directly we could join immediately when they agree and advance either paper once when they differ. The prices in the table are for doing without that comparison or any other choice of length at run time.

[Try every cheaper pair of walks](shorter.md). The witnesses start at first meetings, so a stopped join can’t be blamed on supplying a paper that could never reach the exit.

## What would you take away next?

Give (993,498) the five-step road and (89,46) the eleven-step road. They join to (16910,27344). Let the first person make a single extra addition on the way. The join becomes (27344,27344).

**Can we let one traveller stop to do an extra addition without telling the other?** Keep the final checks out. Give the builder a choice of road lengths before either paper arrives.

[Let either traveller choose.](detour.md) What changes if we both say yes?

## Replay

From the repository root run

```sh
python3 -m notes.together.replay
python3 -m notes.together.one_check
python3 -m notes.together.detour
python3 -m unittest -v tests.test_together_pair tests.test_together tests.test_one_check tests.test_detour
python3 formal/check.py
```

[The two roads](../../swirl/underway.py) use the existing move and join. The [bench](replay.py) supplies the travellers. [Lean](../../formal/Swirl/Together.lean) proves the departure shape, the consequence of agreement, all three constructions and the return to a vacancy. The cheaper pairs are a separate finite check. [The tests](../../tests/test_together.py) include all 4,368 interleavings of the two walks in the example. The [cross-language replay](../../formal/Replay.lean) compares 180 runs in Lean, Python and JavaScript.
