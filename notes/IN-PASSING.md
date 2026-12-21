# In Passing · Torus and Klein bottle

[Watch](https://protonk.github.io/swirl/pencil.html) · [Animate with Reduce Motion enabled](https://protonk.github.io/swirl/pencil.html?motion=on) · [The four drawings](QUARTET.md) · [The earlier tables and travellers](TABLES.md)

> Two travellers carry a pencil. When does its point meet its own mark?

The round traveller moves, then the square one. Their pencil stretches between them. Halfway along it, a red point draws on the surface. On its next visit the point turns hollow and rubs out the stroke. A little pigment stays behind.

Look for the small red ring. The first time the pencil gets back to it on the Klein bottle, the travellers have exchanged places. Look across at the torus. Where is the point?

The lines below the drawings lay out the two traces straight. One space from dot to dot is one move. The page opens partway through a stroke.

[![The two pencils on the torus and the Klein bottle](../site/trace.png)](https://protonk.github.io/swirl/pencil.html)

Drag either drawing to turn it. Pinch or scroll to zoom. When enlarged, pan with two fingers or Shift-drag. Double-tap or double-click to put it back. With a drawing focused, use the arrow keys, plus, minus and Home. The travellers keep going. With Reduce Motion enabled, choose **Animate** beside *Swirl* for this visit.

## What the travellers can tell

Follow the pencil on sheet 3 of [*When, Again?*](https://github.com/Protonk/widdershins/blob/main/papers/when-again/when-again.md#two-straight-roads). Put Alice on row zero at column zero. Put Dido on row one at column one. Each moves two columns right when her turn comes. Label the columns A, B, C and repeat.

~~~text
moves       0    1    2    3    4    5    6
seating    AB   CB   CA   BA   BC   AC   AB
Alice       0    2    2    4    4    6    6
Dido        1    1    3    3    5    5    7
point      ½   1½   2½   3½   4½   5½   6½
~~~

As in [the joined strips on sheet 6b of *Back Where?*](https://github.com/Protonk/widdershins/blob/main/papers/back-where/figures/joined-strips.svg), let the readings between the marks count too. Join points two rows apart. To come back from three columns to the right, try two ways of joining the strip.

| On returning from column `x+3` to column `x` | Row 0 | Row 1 | Row ½ |
| --- | ---: | ---: | ---: |
| Torus. Subtract one row. | 1 | 0 | 1½ |
| Klein bottle. Subtract the row from one. | 1 | 0 | ½ |

The two rules agree exactly when $y-1 = 1-y$ modulo two, hence exactly on the two roads. That holds between chairs as well as at them. Choose the join in secret. Give each guest her chair letters and her companion's reports. Match every move and delivery in the two plays. Their records agree forever.

Now let the point make a mark at the first seating. On arrival at the fourth seating, BA, report whether the point covers the mark. This one answer distinguishes the joins. The drawings give this sight to the viewer. The seating game gives neither guest that report.

## A sign under erasure

Put $s=6(y-1/2)$ modulo twelve. The return rules become $s+6$ and $-s$. The roads at three and nine are the common boundary of the two Möbius bands in the Klein bottle. The point follows the middle of the band at zero. After three moves the pencil occupies the original segment with the ends exchanged. On the torus the point has reached six. It takes another three moves to get to zero.

The torus joins by two translations. For the bottle, put the cut at the point's row and take the signed distance from it. On crossing the strip that distance reverses. See [Toledo, Definitions 4.5 and 4.6 and Figure 4.4, page 46](https://www.math.utah.edu/~toledo/4510notes.pdf#page=46).

The [journeys](../site/journeys.js) follow one shared sequence. The [drawing](../site/engrave.js) maps the whole pencil onto each surface, including the points between the two guests. In the three-dimensional picture the neck passes through the wall. A traveller stays on the same sheet. Ink is indexed by position along the route, so two strokes crossing on the screen cannot erase one another.

The [browser](../site/trace.js) spends 2.3 seconds showing each move. Changing that speed would leave the seating and the trace alone. One cycle of writing and rubbing takes twelve moves on the torus and six on the bottle. Open [site/pencil.html](../site/pencil.html) locally with the rest of the folder beside it. Run `node tests/trace.cjs` from the root for the [checks](../tests/trace.cjs).

**For the next player.** Can the guests put the point's answer into their next exchange of letters?
