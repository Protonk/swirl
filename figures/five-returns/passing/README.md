# In Passing · Four, five, six

[Open the drawing](index.html) · [Follow one walk](../index.html#six) · [The original In Passing](../../../notes/IN-PASSING.md)

~~~sh
open figures/five-returns/passing/index.html
node figures/five-returns/passing/check.cjs
~~~

Watch Five. When it has written its line once, Six has already written its three lines and rubbed them out.

* Each row of dots follows one pencil. One interval is one move. A solid point writes and a hollow point rubs. On a drawing with several pencils, tap a row to follow one. Tap again to see all of them. With the rows focused, use Space or Enter to cycle.
* Select a name to enlarge a drawing. The arrows beside it go from three to nine points. Select the name again or press Escape to see the opening three together.
* Drag to turn. Scroll or pinch to zoom. When enlarged, pan with two fingers or Shift-drag. Double-tap to reset the camera. With the drawing focused, use the arrow keys, plus, minus and Home.
* **Swirl** opens a short guide. With Reduce Motion enabled, choose **Animate** for this visit.

The drawing runs offline from `index.html` alone. The guide links to a separate step-by-step drawing in this checkout.

To edit the page, change [the template](index.html.in) or its scripts, then run `python3 figures/five-returns/passing/pack.py` from the repository root. This includes the [road rules](../roads.js), the original [pencil calculation](../../../site/journeys.js) and the other drawing files in the HTML. A browser opening a local file can restrict access to folders above it.

## What returns

Join every pair of stations in convex position. On arrival take the next road around the station in the sense you carry. Reverse your sense with each move. To complete a walk, recover the same directed road and the same sense. Pair each walk with its reverse and fill that boundary with a disc. The [construction](../README.md#what-we-supplied) gives a closed surface. We put one pencil on each face and start them together.

| Points | Pencils | Moves around one face | Moves to write and rub |
|---:|---:|---:|---:|
| 3 | 1 | 6 | 12 |
| 4 | 2 | 6 | 12 |
| 5 | 1 | 20 | 40 |
| 6 | 3 | 10 | 20 |
| 7 | 1 | 42 | 84 |
| 8 | 4 | 14 | 28 |
| 9 | 1 | 72 | 144 |

At three, each arrival has only one onward road. After a circuit of the triangle the turn is reversed. A second circuit restores it. The single face gives $3-3+1=1$, a projective plane. This applies the road rule to three points. The original seating game supplies its own joins. For the other lengths see [Every second move](../SIX.md#every-second-move).

On the opening three drawings the first simultaneous return takes $\mathrm{lcm}(6,20,10)=60$ moves. Four has made ten laps, Five has made three and Six has made six. **Only Five has changed from writing to rubbing.** The full pattern repeats at 120. The page opens 8.43 beats into the calculation, at 1.45 seconds per beat. The common pace and starting phase are choices for the comparison.

## Where the mark lies

Give each face a coordinate $t$ that counts roads along the walk and a second coordinate $r$ across the strip just inside it. The circle moves along the actual roads at $r=0$. The square follows an inset copy at $r=1$. The two take turns advancing two places. At the start of a move their positions along the walk differ by one. The moving end goes from one place behind to one ahead.

Interpolate between the ends in the strip before projecting it. At $r=1/2$ the red point has moved exactly one place for every two places travelled by one end. Every walk has even length, so both ends recover their starting places together. The inset gives the pencil a place to write on each side of a road. Ink belongs to a face and a distance around its walk. Even a road visited twice by one walk has two distinct margins.

[The mesh](sheets.js) uses a single set of vertices down each road. A half-turn of the strip switches its sides. Consecutive sides around a station meet in the order of the turn rule. Additional rings close each face toward its centre. Each refinement gives a shared edge one new point regardless of which way either face reads it. The mesh uses three rounds of Catmull–Clark subdivision for three through six points and two for the larger drawings.

The heights, widths and bends are drawing choices. Four is a different drawing of the Klein bottle. The three-dimensional pictures can fold through themselves. No claim of a regular immersion is needed here. The [renderer](impression.js) uses a depth buffer to lighten distant lines. Neither depth nor pixel rounding participates in the choice of a road, a return or an erasure.

[The check](check.cjs) covers three through nine points. It compares every directed arrival in both senses with the original rule, checks both uses of every seam vertex, counts the sides of every mesh edge and compares Euler characteristics. It checks the pencil at eighths of a move and eighths of its length, and the common ink cycle at eighths of a move.

**For the next player.** At move 60, could either end of the pencil on Five tell which lap it was on from the stations alone?
