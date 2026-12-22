# Freehand

[Open the paper](https://protonk.github.io/swirl/freehand/) · [A guest at thirteen](https://protonk.github.io/swirl/freehand/#1/13.500.13.8//6,1) · [Open locally](../site/freehand/index.html) · [Glider](GLIDER.md)

## Leave someone half a glider

Choose Tables and tap 13. Choose Numbers and draw from 5 to 8. Let go.

The traveller holds (5, 8), says 13 and sits down with (13, 8). The table can wait as long as you like. Copy the link and give it to someone else.

The dot sits on the left because 13 is on the left. Follow its thread down to 8, the other number the guest carries. Compare [a guest carrying 12](https://protonk.github.io/swirl/freehand/#1/13.500.13.12//6,1). The end of that thread falls between two marks. Zoom in to read the number.

On their sheet, Numbers is already selected. A stroke from 8 to 5 says 13 and brings (8, 13). The guests become (21, 21). The old table gives back (8, 5) and (5, 8). [Four calls](GLIDER.md#why-it-keeps-going) carry this arrangement one place along the road. If they draw from 5 to 8 instead, the two guests and table add to (39, 29).

## Two instruments

Tables holds the entire company still, even during a flight or the opening of another table. Press on empty paper to see the outline of a table, move it to the intended mark and lane, then lift to leave it. Lift an existing empty table to change its number or lane. Lift a table with a guest to move it across its own number, keeping the guest and the number intact. A relocated table with a new address or lane goes to the back of the table queue. A tap on an existing table restores its place. A light stays on the paper while Tables is selected.

Choose Numbers to resume the same call at the place and time where you left it. Start at a number, turn as often as you like and lift. Each stretch in one direction draws an ordered pair as a thread and a light. Drawing from 5 down through 3 and back up to 5 draws (5, 3) and (3, 5). A press and lift at just one number does nothing. You can write with several fingers at once. Each valid stroke enters in one piece, in the order you lift your fingers.

You can finish the last stretch on the outline of a table. Draw from 5 into the triangle at 13 and the pencil draws (5, 8), with its first call directed towards 13. Start at 8 and draw to that same triangle to write (8, 5). Ending on blank paper beside it writes (8, 13) as usual. The rule uses the actual table's number minus the last turn's number as the second entry. A nonpositive or equal entry would give no such traveller, so the pencil shows the ordinary snapped stroke in those cases. The earlier turns are unchanged. Where the inferred number falls between the ruler's marks, its own number appears during the stroke. A guest's exposed thread end is also an exact starting number, even between marks.

The pencil records the target number as the hand reaches the triangle. If someone lifts that table while the hand stays still, the slip still calls the number already shown. Moving the pencil off the triangle goes back to the ordinary stroke. The first call goes to the oldest table then available at the number, if any.

In Numbers, touch a light to pick it up. A short tap turns it over. Hold it longer to give someone else a turn. A table takes its guest along when lifted. Everything you put back goes to the back of its line. A brief tap on a table or an interrupted hold restores the old position if nobody has called in the meantime. Once a call has been made, the returning piece goes to the back.

Choose Move in either instrument to drag or pinch the ruler. Choose it again or select an instrument to return to writing. Moving the paper leaves the chosen instrument's clock running or stopped. Use the arrows at the edges to find something that has gone out of sight. The circle between − and + brings you home. With Reduce Motion enabled the arithmetic in Numbers continues in steps. Choose Show the flights in the information panel for continuous movement. Undo returns to the position before your last intervention, including any flight already in progress. Overlapping hands count as one intervention. Keyboard players can choose T or N, use the arrows to choose a number, and Enter to start and finish a placement or a stroke.

## One queue

There is one queue of free travellers for the entire sheet. Give the front slip one move. Its call is the sum of its entries. The oldest table at that number takes the caller, wherever across the sheet you put it. With no such table, the updated slip goes to the back of the queue.

A second guest settles a meeting. If the guests add to equal columns, use [Glider’s cut](GLIDER.md#one-change-to-the-cut). Otherwise add the table to the guests and send that single traveller out. Facing opposite ways alone is insufficient. At 13, (13, 8) and (9, 13) give (22, 21), so (35, 34) leaves.

A table made at an occupied number goes behind every table already there. Leave an empty table at 21 before finishing the meeting at 13. The next two guests at 21 spend that earlier table making one at 34. The younger table at 21 stays behind.

## What travels in a link

Choose **Sky** to send the same position to [the ant on a Klein bottle](../figures/ant-sky/freehand/README.md). Each traveller or seated guest supplies a light. The faces stay fixed as the paper moves. Choose **Meeting detector** to [carry one bit from an encounter](CONTACT.md). **Oldest table** reproduces the earlier drawing, including old links without a named alignment. The order of the tables still determines who takes a caller at a shared address.

[The field](../site/freehand/field.js) records tables, seated guests and free slips in order, plus where they were put across the paper. Each caller goes through [the same arithmetic](../site/glider/flight.js) as in Glider. The [player](../site/freehand/play.js) commits a call on arrival. In Tables, the current call spends no further time. A caller keeps its place on the ruler while its destination may change; when Numbers resumes it follows the remaining part of the journey toward the new destination. Lift the table during an approach and the caller can miss it. Pick up the caller itself in Numbers and you get the slip it carried before the move.

Copy link records the last completed position and the view in the address after the #. It leaves behind the undo list, the recent calls and the ink of journeys already made. A traveller partway to a meeting starts that move again. A new blank paper starts in Tables. Links start in Numbers, ready to continue on their own. Links are limited to 65,536 characters in the fragment. A file link works where the same checkout is available. To transfer the position to another checkout, keep the part beginning with #.

[The ruler](../site/freehand/ruler.js) spaces Fibonacci numbers equally, beginning with F2 = 1. Zooming in subdivides the gaps with integer marks. The drawn distance inside a gap is rounded down to a billionth of the interval. The pen picks the closest visible mark and allows four pixels of difference before changing marks. At six digits the ruler labels Fibonacci numbers by index. Long calls show their first and last two digits. [The field's draft](../site/freehand/field.js) makes the same pieces for the live pencil and for release. The draft remains outside the field until the hand lifts. The [drawing](../site/freehand/ink.js) threads a light to a table within its next two calls, if one exists. A later hand or an earlier arrival can change that meeting.

Run `node tests/freehand.cjs` for [the arithmetic checks](../tests/freehand.cjs). The [browser checks](../tests/freehand-browser.cjs) also exercise table placement in a stopped scene, frozen flight and opening, retargeting after resume, undo, and the two instruments with touch and keyboard.

**For the next watch.** Two tables are at 21. Only one has a guest. How long can you go on hearing the same calls if I change which table is served first?
