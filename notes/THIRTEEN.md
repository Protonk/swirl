# Thirteen, thirteen

[Watch](https://protonk.github.io/swirl/thirteen/) · [Start moving with Reduce Motion enabled](https://protonk.github.io/swirl/thirteen/?motion=on) · [How the tables work](../site/thirteen/reading.html)

Two copies of the road start on top of each other. Drag to separate them, or use the arrow keys. The second copy opens on the right or below. Its two callers at thirteen arrive in reverse order. The page separates the copies by itself if you leave it alone. Replay deals both openings again.

## Borrow the table

Start with the brief [table at 6765](TOMORROW.md#was-there-a-table). Before spending it, let (2584, 4181) and (4181, 2584) take a step apiece. They both say 6765 and meet there. Use [the cut](MEETINGS.md#one-change-of-rule). The table returns intact. Spend it as planned. We keep three departures.

~~~text
(2584, 1597)     (4181, 2584)     (4181, 6765)
~~~

This is where the drawing begins. We supply fourteen more tables at consecutive Fibonacci numbers from 8 to 4181. Each table e has one guest (e, y), where y is the preceding Fibonacci number. The opening stock and the order of service are part of the experiment.

At a cut the three departures in queue order are (e−y, 2y−e), (y, e−y) and (y, e). The first says y and arrives as (e−y, y). At y an opposite guest is waiting. The meeting sends a new traveller down one more place. Every ordinary traveller says increasing numbers. The descent belongs to a succession of travellers.

A sweep gives one move to each slip in the queue at its start. Append all releases to the back. The [full replay](../tests/test_thirteen.py) checks that the first fourteen cuts at distinct addresses run from 4181 down through 8 on both roads. Old tables are already disappearing behind the first visits.

## Exchange two neighbours

At the beginning of sweep fifteen, thirteen has (8, 13) seated. These are the third and fourth slips in the queue.

| Before | After saying thirteen | Joined to the waiting guest and table if first |
| --- | --- | --- |
| (5, 8) | (13, 8) | A cut sends (5, 3) towards eight. |
| (8, 5) | (8, 13) | The table is spent. One slip (29, 39) leaves. |

In the first order, the extra caller interrupts the return at eight. The last table disappears on sweep seventeen. On the second road, the early loss of thirteen saves eight. The first 255 words agree. The next two answers are 8 on the first road and 68 on the second.

After sweep seventeen on the second road, eight holds (5, 8). Only (3, 5) can still reach it. This caller makes (8, 5) and the cut releases (3, 2), (5, 3), (5, 8). One sweep later the first is (3, 5), the second has seated (5, 8) and the last has left. All other words exceed eight, and no other table can send anyone back. This proves the return for every subsequent pair of sweeps.

## In the drawing

The [browser queue](../site/thirteen/road.js) keeps the whole company through the decision. It can then retire a traveller after a word above 6765. Its later words only increase. The [drawing](../site/thirteen/draw.js) interpolates positions between addresses. The fine lines mark routes. A dot in a triangle marks the larger side of a seated guest. The [clock](../site/thirteen/watch.js) spaces the arrivals within a sweep and gives the two at thirteen longer. Arrival order comes from the queue alone.

Run `python3 -m unittest -v tests.test_thirteen` and `node tests/thirteen.cjs`. The [comparison](../tests/thirteen.cjs) uses two independent computations for 48 sweeps, then checks the return of the visible states after 2,000 more.

**For the next watch.** Keep the same opening. Is there another pair of adjacent callers saying the same number whose exchange leaves a different table working forever?
