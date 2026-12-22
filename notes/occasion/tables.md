# Waiting at 179 without prepaid seats

We predicted that whichever of the visitor and its matching helper first reaches a private table, the same guest will eventually leave it for 179. A free helper at the other fitting should neither prevent nor license Dido's answer. Withhold a necessary helper and the shared table cannot complete. If both necessary helpers and visitors act, unused helpers need never move.

Each lane starts with a visitor and two independent helper slips (27,6) and (22,12). Each lane has its own empty tables 33 and 34. Only the shared table 179 is accessible from both lanes. There are six free slips, five empty tables, and an empty local outlet. No helper is seated in advance. An enabled step selects any movable free slip and applies the existing uncut `swirl.tables.arrive` rule to its address map. A common-table release enters the outlet, where Dido can move it immediately, once, even with free actors elsewhere. The observer hears only that call and takes its parity. After this observation the delivered slip remains in her possession. Her subsequent travels are outside the experiment.

At a table addressed by $e$, join the two guests and $(e,e)$. A balanced result stays quiet. A live result can make another move. [The local rule](../../formal/Swirl/Occasion.lean) proves that either guest can arrive first.

| Opening | Third call | Guest then | Local release | At 179 |
| --- | ---: | --- | --- | --- |
| (7,6) | 33 | (20,33) | (80,99) | (179,99) |
| (6,7) | 33 | (33,20) | (93,86) | (93,179) |
| (8,5) | 34 | (21,34) | (77,102) | (179,102) |
| (5,8) | 34 | (34,21) | (90,89) | (90,179) |

Write $a,b$ for the retained numbers beside the two 179s. Opposite orientations cannot balance because the two lists of retained numbers are disjoint. The new slip's next move says $4(179)+a+b$. A 33 brought an odd number and a 34 an even one. Even means agreement.

**Who owns that next word?** Two (7,6) visitors produce (537,377). Move it once and hear 914. Move it again and hear 1451. If someone else takes the first move, Dido's parity reading gives the wrong answer. We supplied the exclusive outlet from this table. We also chose 179 and the helpers to get this result. [Let Dido come late](README.md) by changing the apparatus.

The investigator retains the entire cut as a hashable tuple of free lane occupants, table contents and outlet state. It enumerates every enabled transition with memoization. At every transition it checks both columns of the material account, including seated guests, tables and held delivery, against the increase due to the actual move. It checks the impending outlet call whenever available and every actual heard call against the deal's two original third calls (33 versus 34). No global step, queue or stopping signal is consulted for delivery.

`python3 notes/occasion/tables.py` gives these exact sums of per-deal counts for all sixteen ordered openings.

| Reachable cuts | Edges | Available delivery cuts | Heard cuts | Terminal cuts | Finite maximal runs | Answered runs |
|---:|---:|---:|---:|---:|---:|---:|
| 5248 | 17984 | 64 | 64 | 16 | 10063872 | 10063872 |

The enabled graph is finite and acyclic. Every complete run in this finite experiment produces the correct answer. There are four delivery cuts per deal, reflecting the two unused helpers' possible histories of seating or remaining free. Retaining either one in hand does not prevent Dido's move.

For the left opening (7,6) and right (8,5), withholding the left (27,6) helper gives 144 cuts and 20160 finite maximal permitted runs, none with a delivery. Withholding the left unused (22,12) helper gives 164 cuts and 48384 runs, all answered. Withheld slips remain in the material account. Only the investigator imposes these restrictions.

Maximal means no further permitted move is enabled within the experiment. We impose no deadline or fairness condition. A participant may withhold an enabled move forever, which the finite graph records as a prefix without a delivery. The physical layout, static address matching, materials and parity interpretation are supplied before the deal. One observer does not thereby gain access to the complete cut or to which helper waits.
