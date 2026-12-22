# A sky on the Klein bottle

[Glider](https://protonk.github.io/swirl/sky/?freehand=#1/13.500/5.3.400,3.5.600/6,1) · [Turn one slip over](https://protonk.github.io/swirl/sky/?freehand=#1/13.500/5.3.400,5.3.600/6,1) · [A seated guest](https://protonk.github.io/swirl/sky/?https://protonk.github.io/swirl/freehand/#1/13.500.13.8//6,1)

On [Freehand](https://protonk.github.io/swirl/freehand/) draw a traveller, then choose **Sky**. Or paste a complete Freehand link after `https://protonk.github.io/swirl/sky/?`. You can also open **Controls → Open a Freehand link** in [the original sky](https://protonk.github.io/swirl/sky/).

**Copy sky** gives the next player the opening paper, the chosen direction and any starting eye supplied in the address. **Freehand** takes you back to that paper. A link keeps the cut between calls, even if you sent it halfway through a flight.

## Pass the guest

[Ahead](https://protonk.github.io/swirl/sky/?ant=448&view=ahead&freehand=#1/13.500.13.8//6,1) · [Inward](https://protonk.github.io/swirl/sky/?ant=448&view=inward&freehand=#1/13.500.13.8//6,1) · [Outward](https://protonk.github.io/swirl/sky/?ant=448&view=outward&freehand=#1/13.500.13.8//6,1) · [Behind](https://protonk.github.io/swirl/sky/?ant=448&view=behind&freehand=#1/13.500.13.8//6,1)

Start **Inward**. Look for a shallow dotted line climbing to the right. One guest sits still at thirteen. The ant walks past her. Pause and turn the camera. The same walk stays under your finger.

At eye 730 the guest’s nearest image reaches the last mark **Ahead**. At 731 it appears on the left **Inward**. It passes through the middle at 768, sharing mark 32 with four more sights, and enters **Behind** at 806. At 832 the ant turns a corner. Try finding the guest again.

**360°** keeps a fixed compass. The four other views follow the direction of the next step. Inward looks left into the hexagon. Outward looks right across its edge. Each view covers a quarter turn. To send one by hand, put `?view=inward&freehand=` before the paper’s `#1/` position.

## The fourth call

The glider and the overturned slip both say 8, 8, 13, 13. In **360°** choose **Next call** four times from the start. The lower edge now shows eye 512. Hold the picture near that edge, a sixteenth of the way from the left, and find mark 16. Use Space and the arrow keys to move by one reading or one mark.

The glider sends four reports there. The other opening sends none. Choose Next call once more. The new words are 13 and 68.

Read **up** for later views. **Pause** holds the film. **Step** advances one reading. **Next call** stops at the next call interval. Both skies play at 16 readings per second initially, with 128 readings per call (eight seconds at that speed). Choose a speed or enter the lower-edge eye to jump and pause. After 16 intervals we replay from the opening. If the queue empties the ant keeps walking and the seated guests keep shining.

## Make the world

The [link](../../../site/freehand/sky-link.js) carries Freehand’s own `#1/` fragment. The short form puts `?freehand=` ahead of it. The reader also accepts a full URL encoded as the parameter value. It reads the position locally through [Paper.unpack](../../../site/freehand/field.js) and advances it with Paper.call. The pasted address is never fetched. Pan, zoom and lanes don't affect the eye.

Take the two walks of [Four](../../../notes/QUARTET.md#how-many-pencils) and make two regular hexagons of side one. Here are the six corner labels in order, starting at the left end of the bottom edge.

~~~text
0 1 2 0 3 2
1 2 3 1 0 3
~~~

Number the sides starting at zero. On the second hexagon begin the list at the index of the oldest table's Fibonacci interval, modulo six. At 13 it starts one place along, at 21 two places along. With no table start at zero. Match each road to the other occurrence of the same two labels, putting equal ends together. Moving the labels around the second hexagon rotates its attachments relative to the lamps. Undoing the rotation recovers Four if you forget the lamps. It is always a Klein bottle.

Put a copy of the paper on each face. Think of each ordered pair as a pencil. Give the two entries parallel tracks inset ⅛ and ⅝ of a side length from the boundary. Each corner has an integer address. Use the [ruler](../../../site/freehand/ruler.js) to give F₅ address 5, F₆ address 6 and so on, interpolating between marks with Freehand’s billionth-interval precision. Every free or seated slip lights the middle track at inset ⅜. Average the two addresses **before** reducing modulo six. Empty tables set no light.

Our ant begins halfway along side zero on the first face’s outer track. She advances one side length per interval, turning 60° halfway through it. Each reading comes from [unfolding](bottle.js) across roads. Three regular hexagon corners meet at each vertex, filling a turn. Copies therefore tile the plane. Draw a straight ray towards each lifted light. This instrument admits direct sights, including ones that go round the bottle. Neither travel time nor a relay is required.

We admit whole rings of hexagons around the first, with six more hexagons per successive ring. Take up to eight rings while the opening gives at most 300 sights, always retaining the central hexagon. Keep that field of view for the whole film. Two opening slips give six rings, or 127 hexagons. A meeting can reduce how many lights they contain.

## What reaches the paper

For the whole sky use the 256 marks on the diamond of [One Ant](../README.md#the-walk). For a narrower view put a flat screen one unit from the ant. Measure a ray’s displacement along the chosen axis as d and to its left as t. Admit it when −d ≤ t < d. It hits the screen at t/d. Divide the interval [−1, 1) into 64 equal marks from left to right. At a shared edge only the next view counterclockwise takes the sight.

The [print](print.js) gives each sight one unit of ink. Inside its mark the bearing selects a single column of the canvas. We add the counts before choosing a colour. One arrival is blue. As more arrive together the dot turns pale and then warm. Each reading occupies one row, doubled on canvases taller than the 2,048 readings. We leave the gaps between readings alone. A line appears when the dots themselves meet.

Use **Inspect** (I) to select a mark and reading span and compare its counts with another construction. Hold to read the count in a single pixel and in the whole mark. A different screen width can change the first count. Press **D** to put each sight at the centre of its mark, **C** to switch colour on or off, **P** for ungrouped grey points and **L** for the 6× lens.

Run `node figures/ant-sky/freehand/check.cjs` for [the checks](check.cjs). They match every corner through eight rings in all six settings against Four, follow every copy through all 2,048 readings of the three openings, and add up the ink in each mark at five canvas sizes. With Playwright and Chromium installed run `node figures/ant-sky/freehand/browser.cjs` for the [round trip](browser.cjs) and the guest’s five arrivals in one pixel. Rebuild the [single file](../offline/one-ant.html) with `python3 figures/ant-sky/pack.py`.

**For the next player.** Give two identical travellers the same two empty tables in different orders. Can you make the calls agree forever and still tell which table was put down first from the sky?
