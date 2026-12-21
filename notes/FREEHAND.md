# Freehand

[Open the paper](https://protonk.github.io/swirl/freehand/) · [A guest at thirteen](https://protonk.github.io/swirl/freehand/#1/13.500.13.8//6,1) · [Open locally](../site/freehand/index.html) · [Glider](GLIDER.md)

## Leave someone half a glider

Tap 13. Draw from 5 to 8. Let go.

The traveller holds (5, 8), says 13 and sits down with (13, 8). The table can wait as long as you like. Copy the link and give it to someone else.

The dot sits on the left because 13 is on the left. Follow its thread down to 8, the other number the guest carries. Compare [a guest carrying 12](https://protonk.github.io/swirl/freehand/#1/13.500.13.12//6,1). The end of that thread falls between two marks. Zoom in to read the number.

On their sheet, a stroke from 8 to 5 says 13 and brings (8, 13). The guests become (21, 21). The old table gives back (8, 5) and (5, 8). [Four calls](GLIDER.md#why-it-keeps-going) carry this arrangement one place along the road. If they draw from 5 to 8 instead, the two guests and table add to (39, 29).

## A stroke

Move the pencil over empty paper to see the outline of the table a tap would leave. Start at a number, turn as often as you like and lift. Each stretch in one direction draws an ordered pair as a thread and a light. Drawing from 5 down through 3 and back up to 5 draws (5, 3) and (3, 5). Staying at 5 makes (5, 5), a table. The outlined table or the lights are visible before you lift. You can write with several fingers at once. Each stroke enters in one piece, in the order you lift your fingers.

You can finish the last stretch on the outline of a table. Draw from 5 into the triangle at 13 and the pencil draws (5, 8), with its first call directed towards 13. Start at 8 and draw to that same triangle to write (8, 5). Ending on blank paper beside it writes (8, 13) as usual. The rule uses the actual table's number minus the last turn's number as the second entry. A nonpositive or equal entry would give no such traveller, so the pencil shows the ordinary snapped stroke in those cases. The earlier turns are unchanged. Where the inferred number falls between the ruler's marks, its own number appears during the stroke. A guest's exposed thread end is also an exact starting number, even between marks.

The pencil records the target number as the hand reaches the triangle. If someone lifts that table while the hand stays still, the slip still calls the number already shown. Moving the pencil off the triangle goes back to the ordinary stroke. The first call goes to the oldest table then available at the number, if any.

Touch a light to pick it up. A short tap turns it over. Hold it longer to give someone else a turn. A table takes its guest along when lifted. Everything you put back goes to the back of its line. A brief tap on a table or an interrupted hold restores the old position if nobody has called in the meantime. Once a call has been made, the returning piece goes to the back.

Choose Move to drag or pinch the ruler. Choose Draw to write again. Use the arrows at the edges to find something that has gone out of sight. The circle between − and + brings you home. With Reduce Motion enabled the arithmetic continues in steps. Choose Show the flights in the information panel for continuous movement. Undo returns to the position before your last intervention. Overlapping hands count as one intervention.

## One queue

There is one queue of free travellers for the entire sheet. Give the front slip one move. Its call is the sum of its entries. The oldest table at that number takes the caller, wherever across the sheet you put it. With no such table, the updated slip goes to the back of the queue.

A second guest settles a meeting. If the guests add to equal columns, use [Glider’s cut](GLIDER.md#one-change-to-the-cut). Otherwise add the table to the guests and send that single traveller out. Facing opposite ways alone is insufficient. At 13, (13, 8) and (9, 13) give (22, 21), so (35, 34) leaves.

A table made at an occupied number goes behind every table already there. Leave an empty table at 21 before finishing the meeting at 13. The next two guests at 21 spend that earlier table making one at 34. The younger table at 21 stays behind.

## What travels in a link

[The field](../site/freehand/field.js) records tables, seated guests and free slips in order, plus where they were put across the paper. Each caller goes through [the same arithmetic](../site/glider/flight.js) as in Glider. The [player](../site/freehand/play.js) commits a call on arrival. Lift the table during an approach and the caller can miss it. Pick up the caller itself and you get the slip it carried before the move.

Copy link records the last completed position and the view in the address after the #. It leaves behind the undo list, the recent calls and the ink of journeys already made. A traveller partway to a meeting starts that move again. Each copy can continue on its own. Links are limited to 65,536 characters in the fragment. A file link works where the same checkout is available. To transfer the position to another checkout, keep the part beginning with #.

[The ruler](../site/freehand/ruler.js) spaces Fibonacci numbers equally, beginning with F2 = 1. Zooming in subdivides the gaps with integer marks. The drawn distance inside a gap is rounded down to a billionth of the interval. The pen picks the closest visible mark and allows four pixels of difference before changing marks. At six digits the ruler labels Fibonacci numbers by index. Long calls show their first and last two digits. [The field's draft](../site/freehand/field.js) makes the same pieces for the live pencil and for release. The draft remains outside the field until the hand lifts. The [drawing](../site/freehand/ink.js) threads a light to a table within its next two calls, if one exists. A later hand or an earlier arrival can change that meeting.

Run `node tests/freehand.cjs` for [the checks](../tests/freehand.cjs).

**For the next watch.** Two tables are at 21. Only one has a guest. How long can you go on hearing the same calls if I change which table is served first?
