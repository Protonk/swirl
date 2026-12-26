# Two successes out of how many?

[Two reflections](../underway/mirrors.md) gave a way to test what three people had erased much earlier. That argument followed two papers out of a meeting and assumed each reached its own destination.

Run exactly two copies. Each first meeting succeeds. Either leave both joined papers at home or exchange them. Each is used once. Keep the moving visitors on their original roads. Let the two second desks release travellers only when their two reflections agree.

**If both travellers get out, both first visitors erased 3. All four earlier workers erased 1 on the right.** The two papers can go on working together even if their makers are unknown.

## A calculation for the bench

Call the larger entry on a first visitor’s input $k$ and the smaller $p$. Its successor joins (3,2) and crosses to make the large mark $D=2k+p+5$. Write $x$ for the small mark that stays, 3 or 5. At a second hit, agreement of $x$ and $x+p-3$ gives $p=3$ locally. This part holds even if the other desk never releases.

We now have $D=2k+8$ at each destination. Let $h$ be the corresponding first visitor’s larger entry at the source of the joint that came here. The earlier calls at that source were $h-3$ and $h$. Neither column $L,R$ of the incoming joint can exceed their sum $2h-3$.

The traveller has (7,9) and receives $(6-x,2)$ from the holder. The two entries just before the hit are

$$
(L+13-x, R+11).
$$

Their upper bounds are $2h+7$ and $2h+8$. To hit, the larger must equal $2k+8$. So $k$ cannot exceed $h$. Follow both deliveries. The two sources are the same two destinations in some order. Neither inequality can be strict.

The first column falls short of $D$. The second must reach it. Hence $R=2h-3$, and the first column must equal $D-x$, giving $L=2h-5$. To attain the upper bound on the right, both earlier workers wrote there. The two positive amounts erased sum to $R-L=2$.

Both travellers therefore leave with the larger entry on the left, $(2D-x,D)$. Joining them leaves a move. Their first joint call exceeds the word at either remaining desk. Even one traveller alone would call $3D-x$, larger than its own crossed resident’s $3D/2+2x$ since $D$ is at least 20. If the first joint call lands on the wrong side, the very next offer stays.

## Spend the papers once

At $k=34$ the first visitors can start with (3,34) and (34,3). Each desk sends a separate (63,65). Exchange the two. The exits give (147,76) and (149,76). Join them to get (296,152).

| In separate runs | First offer | Next offer |
| --- | --- | --- |
| Beside (79,120) | (296,448) stays | |
| Beside (124,81) | (296,448) returns | (744,448) stays |

The two-input join can wait for actual papers. It never reads a tally. Withhold one delivery and no addition on the shared paper is possible. The argument used every source having a successful destination to put the same bound on every incoming column. A third desk can send a joint without getting its own traveller out. [See what happens to the two who do get out.](README.md#how-the-two-147s-got-here)

## Check the exchange

Run `python3 -m notes.together.pair`. The [bench](pair.py) takes ordered pairs of positive live inputs whose calls are distinct and at most ten, with both orientations of the matching first visitor. This gives 2,720 first meetings. It exchanges the joints of every ordered pair of meetings. Repeated physical preparations with the same relevant outputs count with their multiplicities.

| Second desks releasing | Ordered pairs |
| ---: | ---: |
| 0 | 7,363,408 |
| 1 | 34,912 |
| 2 | 80 |

All 80 double releases have the stated erasures and refill either vacancy in separate runs. This enumeration concerns exchanged joints only. The derivation above also covers straight deliveries.
