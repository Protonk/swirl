# A sky on the Klein bottle

[Glider](https://protonk.github.io/swirl/sky/?freehand=#1/13.500/5.3.400,3.5.600/6,1) · [Turn one slip over](https://protonk.github.io/swirl/sky/?freehand=#1/13.500/5.3.400,5.3.600/6,1) · [A seated guest](https://protonk.github.io/swirl/sky/?https://protonk.github.io/swirl/freehand/#1/13.500.13.8//6,1)

On [Freehand](https://protonk.github.io/swirl/freehand/) draw a traveller, then choose **Sky**. Or paste a complete Freehand link after `https://protonk.github.io/swirl/sky/?`. You can also open **Controls → Open a Freehand link** in [the original sky](https://protonk.github.io/swirl/sky/).

**Copy sky** gives the next player the opening paper. **Freehand** takes you back to that position. A link keeps the cut between calls, even if you sent it halfway through a flight. Try turning a light over and opening a second sky.

## The fourth call

Both openings above say 8, 8, 13, 13. Choose **Step** four times from the start. The lower edge now shows eye 512. Hold the picture near that edge, a sixteenth of the way from the left, and find mark 16. Use Space and the arrow keys to move by one reading or one mark.

The glider sends four reports there. The other opening sends none. Take one more step. The new words are 13 and 68.

Read **up** for later views. **Pause** holds the film. **Step** stops at the next side. Playing takes four seconds per side, with 128 readings each. After 16 sides we replay from the opening. If the queue empties the ant keeps walking and the seated guests keep shining.

## Make the world

The [link](../../../site/freehand/sky-link.js) carries Freehand’s own `#1/` fragment. The short form puts `?freehand=` ahead of it. The reader also accepts a full URL encoded as the parameter value. It reads the position locally through [Paper.unpack](../../../site/freehand/field.js) and advances it with Paper.call. The pasted address is never fetched. Pan, zoom and lanes don't affect the eye.

Take the two walks of [Four](../../../notes/QUARTET.md#how-many-pencils) and make two regular hexagons of side one. Here are the six corner labels in order, starting at the left end of the bottom edge.

~~~text
0 1 2 0 3 2
1 2 3 1 0 3
~~~

Number the sides starting at zero. On the second hexagon begin the list at the index of the oldest table's Fibonacci interval, modulo six. At 13 it starts one place along, at 21 two places along. With no table start at zero. Match each road to the other occurrence of the same two labels, putting equal ends together. Moving the labels around the second hexagon rotates its attachments relative to the lamps. Undoing the rotation recovers Four if you forget the lamps. It is always a Klein bottle.

Put a copy of the paper on each face. Think of each ordered pair as a pencil. Give the two entries parallel tracks inset ⅛ and ⅝ of a side length from the boundary. Each corner has an integer address. Use the [ruler](../../../site/freehand/ruler.js) to give F₅ address 5, F₆ address 6 and so on, interpolating between marks with Freehand’s billionth-interval precision. Every free or seated slip lights the middle track at inset ⅜. Average the two addresses **before** reducing modulo six. Empty tables set no light.

Our ant begins halfway along side zero on the first face’s outer track. She advances one side per interval with a fixed compass. Each reading comes from [unfolding](bottle.js) across roads. Three regular hexagon corners meet at each vertex, filling a turn. Copies therefore tile the plane. Draw a straight ray towards each lifted light. The diamond of [One Ant](../README.md#the-walk) counts its direction. This instrument admits direct sights, including ones that go round the bottle. Neither travel time nor a relay is required.

We admit whole rings of hexagons around the first, with six more hexagons per successive ring. Take up to eight rings while the opening gives at most 300 sights, always retaining the central hexagon. Keep that field of view for the whole film. Two opening slips give six rings, or 127 hexagons. A meeting can reduce how many lights they contain.

## What reaches the paper

The [colour print](print.js) dims a distant image at distance d by a factor of 1/(1 + 0.32d²), spreads light along its track and adds grain and a glow. The [plain filaments](../threads.js) join successive bearings only in the same mark, on the same sheet of the unfolding, with no intervening call or restart. Press P to see them. Press D to group the lights by direction. Holding any print gives the counts before those operations.

Run `node figures/ant-sky/freehand/check.cjs` for [the checks](check.cjs). They match every corner through eight rings in all six settings against Four, compare the 2,048 readings with the ones kept for the plain print, and replay both openings through the disputed word. With Playwright and Chromium installed run `node figures/ant-sky/freehand/browser.cjs` for the [round trip](browser.cjs). Rebuild the [single file](../offline/one-ant.html) with `python3 figures/ant-sky/pack.py`.

**For the next player.** Give two identical travellers the same two empty tables in different orders. Can you make the calls agree forever and still tell which table was put down first from the sky?
