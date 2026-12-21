# In Passing

[Watch](https://protonk.github.io/swirl/) · [Animate with Reduce Motion enabled](https://protonk.github.io/swirl/?motion=on) · [The earlier torus and Klein bottle](IN-PASSING.md)

Watch Five and Six. In the time it takes Five to draw one line, Six draws three and rubs them all out.

[![Three, Four, Five and Six, with a row of dots for each pencil](../site/quartet.png)](https://protonk.github.io/swirl/)

* Choose a name to enlarge a drawing. Its companions keep going below it. Choose another name to switch, or the same name again to see all four together. Escape also brings them back.
* Each interval between dots is one move. A solid point writes and a hollow point rubs. On Four and Six, tap a row to follow one pencil. Tap it again to see them all. With the rows focused, press Space or Enter to cycle through them.
* Drag to turn a drawing. Pinch or scroll to zoom. When enlarged, pan with two fingers or Shift-drag. Double-tap or double-click to reset. With a drawing focused, use the arrow keys, plus, minus and Home.
* **Swirl** opens a short guide. If you use Reduce Motion, choose **Animate** for this visit.

## How many pencils?

Put the points around a circle. Join every pair by a road. On arrival, look back along the road you took and choose the next road counterclockwise. At the next point choose clockwise. Keep alternating. A walk is complete when you recover both the directed road and the sense of the next turn.

On Three there's only one way to go at each point. One trip round the triangle brings you back with the opposite turn. A second trip restores it. The walk has six moves.

Take each walk and its reverse together as the boundary of one disc. Give it one pencil. Join the discs along matching roads, keeping the numbered endpoints together. Every road has two sides. At a point, consecutive roads bound the corners of the discs in circular order. The corners fit together all the way round the point.

| Points | Roads | Pencils | Moves per lap | Euler characteristic | Surface |
| ---: | ---: | ---: | ---: | ---: | --- |
| 3 | 3 | 1 | 6 | 1 | Projective plane |
| 4 | 6 | 2 | 6 | 0 | Klein bottle |
| 5 | 10 | 1 | 20 | −4 | Nonorientable genus 6 |
| 6 | 15 | 3 | 10 | −6 | Nonorientable genus 8 |

Each road reverses the local sense of turning. Going round any triangle reverses it three times, so these surfaces are nonorientable. Count points minus roads plus discs to get the Euler characteristic $χ$. The [classification of closed surfaces, Theorem 6.8.4](https://math.ucsd.edu/~justin/Papers/knotes.pdf#page=101) gives the nonorientable genus $2-χ$.

## Where the mark lies

The round traveller follows the roads. The square one follows a line just inside the disc. They take turns going from one place behind to one ahead. Each move takes one end of the [pencil](../site/journeys.js) two places and its middle one place. The middle draws on the first lap and rubs out the line on the second.

The [drawing](../site/impression.js) bends the pencil with the [sheet](../site/sheets.js). We chose the heights and bends to make the roads visible. Sheets can pass through one another in the picture. Each mark belongs to a particular disc and a distance around its walk. A crossing on the screen cannot erase it.

We start all seven pencils together. After 60 moves they all reach their starting marks. Three and Four have made ten laps each, Five has made three and Six has made six. **Only Five has switched from writing to rubbing.** After 120 moves even the ink is back where it began.

The [page](../site/quartet.js) opens 8.43 beats into the walk at 1.45 seconds per beat. Open [site/index.html](../site/index.html) offline with the rest of the folder beside it. Run `node tests/quartet.cjs` from the root to [check](../tests/quartet.cjs) every turn and seam for three through six points and sample the pencil and its trace at eighths of a move.

**For the next player.** At move 60, could either end of the pencil on Five tell which lap it was on from the stations alone?
