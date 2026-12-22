# A sky on the Klein bottle

[Glider · fixed](https://protonk.github.io/swirl/sky/?align=fixed&freehand=#1/13.500/5.3.400,3.5.600/6,1) · [Earlier turned slip](https://protonk.github.io/swirl/sky/?align=oldest&freehand=#1/13.500/5.3.400,5.3.600/6,1) · [Earlier seated guest](https://protonk.github.io/swirl/sky/?align=oldest&freehand=#1/13.500.13.8//6,1)

On [Freehand](https://protonk.github.io/swirl/freehand/) draw a traveller, then choose **Sky**. The new handoff explicitly chooses fixed alignment. Or put `?align=fixed&freehand=` before the paper’s `#1/` position. Old untagged handoffs retain the earlier drawing. You can also open **Controls → Open a Freehand link** in [the original sky](https://protonk.github.io/swirl/sky/).

**Copy sky** gives the next player the opening paper, the alignment, the chosen direction and any starting eye supplied in the address. For the meeting detector it carries the current replay cut. **Freehand** takes you back to that paper. A link keeps the cut between calls, even if you sent it halfway through a flight.

## Pass the guest

[Ahead](https://protonk.github.io/swirl/sky/?ant=448&view=ahead&align=oldest&freehand=#1/13.500.13.8//6,1) · [Inward](https://protonk.github.io/swirl/sky/?ant=448&view=inward&align=oldest&freehand=#1/13.500.13.8//6,1) · [Outward](https://protonk.github.io/swirl/sky/?ant=448&view=outward&align=oldest&freehand=#1/13.500.13.8//6,1) · [Behind](https://protonk.github.io/swirl/sky/?ant=448&view=behind&align=oldest&freehand=#1/13.500.13.8//6,1)

Start **Inward** in the earlier oldest-table drawing. Look for a shallow dotted line climbing to the right. One guest sits still at thirteen. The ant walks past her. Pause and turn the camera. The same walk stays under your finger.

At eye 730 the guest’s nearest image reaches the last mark **Ahead**. At 731 it appears on the left **Inward**. It passes through the middle at 768, sharing mark 32 with four more sights, and enters **Behind** at 806. At 832 the ant turns a corner. Try finding the guest again.

**360°** keeps a fixed compass. The four other views follow the direction of the next step. Inward looks left into the hexagon. Outward looks right across its edge. Each view covers a quarter turn. To send one by hand, put `?view=inward&align=fixed&freehand=` before the paper’s `#1/` position.

## The fourth call

In the [earlier glider drawing](https://protonk.github.io/swirl/sky/?align=oldest&freehand=#1/13.500/5.3.400,3.5.600/6,1) and the [earlier overturned slip](https://protonk.github.io/swirl/sky/?align=oldest&freehand=#1/13.500/5.3.400,5.3.600/6,1), the slips both say 8, 8, 13, 13. In **360°** choose **Next call** four times from the start. The lower edge now shows eye 512. Hold the picture near that edge, a sixteenth of the way from the left, and find mark 16. Use Space and the arrow keys to move by one reading or one mark.

The glider sends four reports there. The other opening sends none. Choose Next call once more. The new words are 13 and 68.

Read **up** for later views. **Pause** holds the film. **Step** advances one reading. **Next call** stops at the next call interval. Both skies play at 16 readings per second initially, with 128 readings per call (eight seconds at that speed). Choose a speed or enter the lower-edge eye to jump and pause. After 16 intervals we replay from the opening. If the queue empties the ant keeps walking and the seated guests keep shining.

## Make the world

The [link](../../../site/freehand/sky-link.js) carries Freehand’s own `#1/` fragment. The fixed short form puts `?align=fixed&freehand=` ahead of it. The reader also accepts a full URL encoded as the parameter value. It reads the position locally through [Paper.unpack](../../../site/freehand/field.js) and advances it with Paper.call. The pasted address is never fetched. Pan, zoom and lanes don't affect the eye.

Take the two walks of [Four](../../../notes/QUARTET.md#how-many-pencils) and make two regular hexagons of side one. Here are the six corner labels in order, starting at the left end of the bottom edge.

~~~text
0 1 2 0 3 2
1 2 3 1 0 3
~~~

Number the sides starting at zero and match each road to the other occurrence of the same two labels, putting equal ends together. **Fixed alignment** begins both lists at zero. Empty tables contribute no lamps, and their order cannot select the alignment.

**Oldest table · earlier** reproduces the previously issued drawing. It began the second list at the index of the oldest table's Fibonacci interval modulo six, even if the table was empty. At 13 that offset is one, at 21 two. With no table it starts at zero. Moving the labels rotates the attachments relative to the lamps, and exposes the oldest table's order as an extra input to the picture. Both installations give a Klein bottle. Earlier pages retain that setting and can be explicitly shared with `align=oldest`.

Put a copy of the paper on each face. Think of each ordered pair as a pencil. Give the two entries parallel tracks inset ⅛ and ⅝ of a side length from the boundary. Each corner has an integer address. Use the [ruler](../../../site/freehand/ruler.js) to give F₅ address 5, F₆ address 6 and so on, interpolating between marks with Freehand’s billionth-interval precision. Every free or seated slip lights the middle track at inset ⅜. Average the two addresses **before** reducing modulo six. Empty tables set no light.

Our ant begins halfway along side zero on the first face’s outer track. She advances one side length per interval, turning 60° halfway through it. Each reading comes from [unfolding](bottle.js) across roads. Three regular hexagon corners meet at each vertex, filling a turn. Copies therefore tile the plane. Draw a straight ray towards each lifted light. This instrument admits direct sights, including ones that go round the bottle. Neither travel time nor a relay is required.

We admit whole rings of hexagons around the first, with six more hexagons per successive ring. Take up to eight rings while the opening gives at most 300 sights, always retaining the central hexagon. Keep that field of view for the whole film. Two opening slips give six rings, or 127 hexagons. A meeting can reduce how many lights they contain. The opening lamp count fixes this optical budget as part of the experiment setup. Adding, removing or reordering never-visited empty tables does not affect it. If two histories begin with different numbers of lamps, equal final papers and equal receipt bits need not imply equal admitted images. An experiment comparing such histories would also need to set the same ring budget at the opening.

## What reaches the paper

For the whole sky use the 256 marks on the diamond of [One Ant](../README.md#the-walk). For a narrower view put a flat screen one unit from the ant. Measure a ray’s displacement along the chosen axis as d and to its left as t. Admit it when −d ≤ t < d. It hits the screen at t/d. Divide the interval [−1, 1) into 64 equal marks from left to right. At a shared edge only the next view counterclockwise takes the sight.

The [print](print.js) gives each sight one unit of ink. Inside its mark the bearing selects a single column of the canvas. We add the counts before choosing a colour. One arrival is blue. As more arrive together the dot turns pale and then warm. Each reading occupies one row, doubled on canvases taller than the 2,048 readings. We leave the gaps between readings alone. A line appears when the dots themselves meet.

In the full-film modes, use **Inspect** (I) to select a mark and reading span and compare its counts with another construction. Hold to read the count in a single pixel and in the whole mark. A different screen width can change the first count. Press **D** to put each sight at the centre of its mark, **C** to switch colour on or off, **P** for ungrouped grey points and **L** for the 6× lens.

Run `node figures/ant-sky/freehand/check.cjs` for [the checks](check.cjs). They match every corner through eight rings in all six settings against Four, follow every copy through all 2,048 readings of the three openings, and add up the ink in each mark at five canvas sizes. With Playwright and Chromium installed run `node figures/ant-sky/freehand/browser.cjs` for the [round trip](browser.cjs) and the guest’s five arrivals in one pixel. Rebuild the [single file](../offline/one-ant.html) with `python3 figures/ant-sky/pack.py`.

## A meeting the observer can attend

[Meet at 17](https://protonk.github.io/swirl/sky/?ant=0&motion=off&align=meeting&freehand=#1/21.100,34.200,17.300,13.400/8.9.500,5.8.600/7,1) · [Miss the meeting](https://protonk.github.io/swirl/sky/?ant=0&motion=off&align=meeting&freehand=#1/21.100,34.200,17.300,13.400/5.8.600,8.9.500/7,1)

The **Meeting detector** keeps the fixed installation and the same walk. Its own 360° detector starts unshifted. When a real call strikes a table, the observer may receive a note if that table occupies the same folded longitudinal address across the tracks as her footfall. At her *t*th side, her address is *t* + ½ modulo six. For a word *n* in the Fibonacci interval [Fᵢ,Fᵢ₊₁), the exact contact test is 2*n* = Fᵢ + Fᵢ₊₁ and *i* ≡ *t* (mod 6). It tests the actual matching seat of Paper.call only, using integer arithmetic before the rounded drawing. The first such receipt sets one bit in her detector. The detector does not retain the word or contact index. It shifts her own compass by half a mark; the world and lifted lamps stay installed at zero.

If the unrounded diamond coordinate is *q* in mark units, the unshifted detector takes floor(*q* + ½) modulo 256 and the shifted one takes floor(*q*) modulo 256. In both cases the difference from the corresponding floor selects the column inside that mark. Every previous report remains counted once.

In both examples, 21 and 34 are idle tables throughout. The first queue seats (17,9) at 17 on call 1, then (13,8) at 13 on call 2. The observer has reached 1½ when 17 is called, and the table's rank is 7½, exactly the same folded address. A note arrives on reading 128. In the reversed queue, 17 is called one side later when she is at 2½. Table 13 has integral rank 7, so neither call there coincides. After both calls the papers, lamp positions and fixed geometry agree. At eye 256, the observer with the note counts four arrivals at mark 0. The other counts three. Their detector conventions now differ and their total arrivals agree. Swapping only the idle tables leaves both fixed and meeting reports unchanged in the finite check.

Use **Next side** twice in each example. The caption reports whether a local note arrived, how many sights fell at mark 0, and the total the observer counted at this reading. The current reading is at the lower edge and earlier acquired readings appear above it. Enter a reading to replay from the opening to that cut. Future rows stay blank, even after rewinding an accumulated replay. The observer can review her paid history of acquired readings and detector settings. The single active bit is the only additional setting of her detector. The 360° detector and acquired marks are the controls for this experiment. The observation boundary excludes the other cameras and the full-film inspector.

The finite check includes every reading of both idle-order permutations, the same final paper with different local receipts, an unseated call of 17, a rounded half-interval that fails the exact integer gate, and conservation of integer ink in an acquired prefix. It does not equate the order of reachable tables sharing an address, where choosing the oldest matching table can change an actual call.

**For the next player.** Can the observer receive a different note at an actual meeting, then test her detector with a second local observation?
