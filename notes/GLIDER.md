# Glider

[Watch](https://protonk.github.io/swirl/glider/) · [Start moving with Reduce Motion enabled](https://protonk.github.io/swirl/glider/?motion=on) · [Open locally](../site/glider/index.html)

Put a single table at 13. Send (5, 3) and (3, 5) towards it, in that order. Leave the rest of the road empty.

Take the first free slip. Replace the smaller number by the sum and call it out. If you call the table’s number, sit down. Otherwise join the back of the queue. A second arrival settles the meeting.

## One change to the cut

Try this opening with [the cut from Thirteen, thirteen](THIRTEEN.md). The first meeting leaves the table at 13 and sends out (5, 3), (8, 5) and (8, 13). The first two come back to 13 as opposite guests. The third says 21 and can never return. Each meeting gives the same three departures. Leave it alone and you have a stationary table sending one more traveller away at every meeting.

Change just that cut. Let the guests **become** the next table. The old table supplies both travellers.

At 13 the guests are (13, 8) and (8, 13). Their columns add to (21, 21). Cut the old (13, 13) at the 8 the guests carried in. This gives (8, 5) and (5, 8). These are exactly the slips they held a move ago. Send the one with the larger number on the left first.

| Call | Table | Seated | Free, in order |
| --- | --- | --- | --- |
| Opening | 13 | | (5, 3) (3, 5) |
| 8 | 13 | | (3, 5) (5, 8) |
| 8 | 13 | | (5, 8) (8, 5) |
| 13 | 13 | (13, 8) | (8, 5) |
| 13 | 21 | | (8, 5) (5, 8) |

Read the opening and the last row down the road 3, 5, 8, 13, 21. **Every entry is one place ahead.** Even the order of service is back. The numbers themselves grow.

## Why it keeps going

Take positive integers a > b. Set y = a + b and e = y + a. Start with a table at e and the queue (a, b), (b, a). Two calls of y leave (a, y), (y, a). Two calls of e bring (e, y), (y, e) to the table.

The guests make (e + y, e + y). The old table splits into (y, e − y) and (e − y, y). Their columns sum to (e, e), so both columns balance at the meeting.

Since e − y = a and e + y = 2y + a, we have the same opening with (y, a) in place of (a, b). Now y > a > 0, so we can repeat the argument. For consecutive Fibonacci numbers the substitution advances each entry one Fibonacci index. The intermediate rows follow the same substitution. The first three calls change the queue’s order, the side of its first slip or the occupancy of the table, so four is the first return up to translation.

## Turn one over

Start with two copies of (5, 3). Both still call 8 and then 13. The guests are both (13, 8). As in [the ordinary meeting](../swirl/tables.py), add both guests and the table. One traveller leaves with (39, 29). The fifth call is 68. With opposite guests it was 13.

## On the page

The [browser](../site/glider/flight.js) keeps the slips as integers. The [drawing](../site/glider/draw.js) places a light at the larger number on its slip, on the side that carries it. In landscape the left side turns to the top. The wings join the free slips to the table. The faint strokes show recent paths. The ruler, the strokes and the spacing of calls never enter a move.

After five digits the ruler gives the Fibonacci index, with F7 = 13. The calls show their first and last two digits separated by an ellipsis. The lone traveller can land between marks. Only its drawn position is rounded down to a ten-thousandth of the interval.

Run `python3 -m swirl.glider` to print both openings. [Replay the checks](../tests/README.md#come-at-eight).

**For the next watch.** Leave a second empty table at 34. The guests at 21 are about to make a table there. What rule for that meeting would let you tell, from the calls alone, that someone got there first?
