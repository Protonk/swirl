# In Passing · Tables and travellers

[Watch the first version](https://protonk.github.io/swirl/tables.html) or open [site/tables.html](../site/tables.html) in a browser. The page works offline with the rest of `site/` beside it. Later versions follow [two pencils](IN-PASSING.md) and [seven](QUARTET.md).

Drag to let the meetings move on without you. Pinch or scroll to zoom. Double-tap or double-click to catch up. The arrow keys, `+`, `−` and Home do the same work.

With Reduce Motion enabled the view starts still. Choose **Animate** beside *Swirl* to start the travellers where you’re looking, or [open the moving page](https://protonk.github.io/swirl/tables.html?motion=on). Your device settings stay the same.

## One more guest at 55

There is a guest waiting at every table on the road from 8 to 21 to 55 to 144 and on. Send a single extra guest to 55, the mirror of the one already there. [The cut](MEETINGS.md#one-change-of-rule) restores 55, sends two guests back to it and sets another traveller on the way to 144. Nobody comes from 8 or 21 to interfere. Each of the two short trips takes a finite time. The same meeting can happen again and again.

We supply the waiting tables, the order of arrivals and the shape of the road. A table that meets two alike guests disappears. The pair leaves the Fibonacci road and the picture. Other travellers keep crossing the gap. The camera follows the first meetings at successive addresses. It comes in 169.82 seconds into this particular order and shows 0.62 seconds of it per second on screen.

## What the browser computes

[Routes between addresses](PASSAGE-ROUTES.md) follows all three pieces.
It also shows why the traveller who leaves after a same-side meeting
can keep making calls forever without reaching another table on this road.

At address $i$ let $e=F_{6+2i}$ and $y=F_{5+2i}$. Every arrival on this road has one of two forms, $(e,y)$ or $(y,e)$. Two ordinary moves take $(e,y)$ through $(e,e+y)$ to $(2e+y,e+y)$, preserving the larger side. The same holds in reflection. At a cut, the two returns fill opposite sides, and the traveller sent on has its larger entry on the right when it reaches the next table. That is why the [browser](../site/passage.js) can use an index and a side for each arrival.

The [twenty-minute check](../tests/test_passing.py) begins with 1,100 tables and runs the actual integer slips through [the table rule](../swirl/tables.py). It uses the opening draws of [Openwork](../swirl/openwork.py) with seed 787. The first 1,100 draws after the glaze choose the seated guests. The next draw begins the timing sequence. The browser keeps two positions in that sequence, so a glance down the road can prepare more tables without changing any dates.

In that interval 725 addresses receive 197,783 visits. The [browser checks](../tests/passing.cjs) compare the date, address, side and outcome of every visit against the [Python record](../tests/passing.json), both in one run and in eighth-second steps while looking ahead. The live page keeps going past the check.

The [fold](../site/fold.js) places 60 consecutive triangles in each strip. The [drawing](../site/paper.js) gives each traveller a small sideways offset along the same curves so that a crowd can go round a corner several abreast. Only the drawing uses that offset. The order at a table still comes from the exact integer dates.

To inspect individual sums or run the shorter study backwards, open [Openwork](../figures/openwork/README.md).
