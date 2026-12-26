# Do we see the same sky?

[Bring a Freehand machine](freehand/README.md) · [See the glider on a Klein bottle](https://protonk.github.io/swirl/sky/?align=fixed&freehand=#1/13.500/5.3.400,3.5.600/6,1)

[Watch](https://protonk.github.io/swirl/sky/) · [How we drew the sky](https://protonk.github.io/swirl/sky/#apology) · [Take it away in one file](offline/one-ant.html) · [The first telescope](../starry-night/README.md#one-star)

> A light lasts five seconds. Nobody who brings it to us at the start is still bringing it at the end.

[![Fine white filaments drawn from the messages that reach each ant](horizon.jpg)](https://protonk.github.io/swirl/sky/)

**Hold anywhere.** The line at your finger is one ant’s view. Slide up or down to change ants. Slide sideways to count the messages from one direction. With the keyboard, hold Space and use the arrows. Shift moves ten places at a time. Hover over the asterisk for a footnote. Tap it or press Enter on it for the full explanation.

**Pause** to freeze the sky. Step advances by one reading and Eye jumps to a named reading at the lower edge. The same speed selector sets both skies, initially 16 readings per second. Choose **Inspect** (I), then tap a mark or drag along its readings. With the keyboard use the arrows and Enter. Escape cancels. The preset [Mark 110](https://protonk.github.io/swirl/sky/?ant=256&inspect=110,256,57) opens a stretch of 57 readings. It includes zero, 55 ones, zero. The inspector lets you look for a Freehand construction with the same counts.

**Open Controls** to try these switches by touch or press the matching key.

| Key | Switch | What changes |
| --- | --- | --- |
| P | Plain points | Return to ungrouped grey dots, one arrival per pixel deposit. |
| J | Joined blocks | Draw the earlier joined strokes with variable block widths. |
| F | Joined fine lines | Draw the earlier joined strokes, splitting every block down to individual pixels. |
| G | Grain and glow print | Draw the earlier colour photograph with grain and scatter. |
| L | 6× lens | Move the pointer, drag a finger or use the arrows. The lens enlarges the pixels already drawn. Hold still on a touch screen to read the counts. |
| C | Colour dots | Switch the raw dots between their count-dependent colours and grey. |
| D | 256 directions | Group the sights at the centre of each mark. In a joined drawing use the whole mark rectangle. |

**Whose eye is it?** The [drawing](view.js) spreads a stretch of the walk over the whole screen. Each line belongs to the ant in that place. The [gesture](walk.js) supplies a height and a bearing. We take the count directly from the chosen eye. Try holding the same spot in each print.

The default instrument, shared with Freehand, puts each report into one column of its own reading and adds exact integer counts before choosing a colour. Every report is kept. Coincident arrivals contribute separately. Holding the sky reports the count for the chosen mark and pixel at the current resolution, even when viewing earlier artwork (where the pixel count describes raw dots).

The ant one place behind us sees what we saw a step ago. The next sees what we saw two steps ago. A vertical strip of the photograph can be read as a crowd’s view at one instant or one ant’s view over time.

On a Mac, from the Swirl root, run `open figures/ant-sky/index.html`. If you have Reduce Motion on, choose **Play**. You can append `?motion=on` to the address. The lower edge starts at place 1,024. Try `?ant=0&motion=on` to shift the field halfway round. The page runs offline.

## A place to look

Hold a sixth of the way in from the left, at mark 42 of the 256 directions. Where you hold determines when the light will reach you. Count steps from the moment your ant stands at place zero.

| Step | Reports in that direction | Last messengers, in places relative to our ant |
| ---: | ---: | --- |
| 198 | 0 | |
| 199 | 2 | −2, −1 |
| 243 | 56 | −62 through −7 |
| 278 | 1 | −80 |
| 279 | 0 | |

The light stays on for all 80 steps from 199 to 278. The drawing plays 16 steps a second. The first two messages pass through ants one, two, three, four, six and eight places behind us, counting their senders. The last travels by way of ants 320, 240, 160 and 80 places behind us. We are the only ant common to both ends of the episode.

At the peak, **56 senders reach one eye through 56 last messengers on 56 different rays**. A sufficiently fine eye would resolve the crowd. Our ant has 256 places to receive light.

## The walk

In the first telescope we named one source and one eye. Here we choose one ant to travel with. We supply a road, a rule for passing messages and an eye. Everybody has the same equipment. Nobody gets a lamp to themselves.

Give each ant a place $k$ modulo 2,048. Occupy every place once. Add one to every place together. That is the whole move.

For the [road](road.js), take the opening slip $(3,5)$ from [the game](../../welcome/opening.md). Start at zero. Add the odd numbers from 1,023 down to −1,023, then subtract them in the same order. Call the successive positions $q(0),q(1),\ldots$. The first half returns to zero. The second half draws its negative. At place $k$ the ant stands at

$$
P(k) = (q(512+3k), q(5k)).
$$

Summing the first $u$ odd increments gives $u(1024-u)$ on the first half. The browser uses that expression to get to any place directly. The horizontal coordinate starts a quarter of the way round. Both coordinates use the same step.

Each ant tries every stride $d$ from 1 through 2,047. Here is one offer ending at $k$, with the additions understood modulo 2,048.

~~~text
k + 4d  →  k + 3d  →  k + 2d  →  k + d  →  k
~~~

Keep the three bends of the [first telescope](../starry-night/README.md#one-star). At each bend the dot product of the two consecutive displacements must be positive. Reversing a path reverses and negates the two vectors at every bend, preserving all three decisions. We test the whole offer on one reading. The model supplies these lines of contact and a common orientation. It charges no travel time for a message.

An ant receives a bearing toward the last messenger for each successful offer. To count arrivals, cut each edge of the diamond $|x|+|y|=1$ into 64 equal pieces. Number the marks counterclockwise from the right corner. Where the ray crosses the diamond, take the nearer mark, giving a tie to the next counterclockwise mark. Our light is at mark 42. The eye gets the counts. The experiment keeps the routes.

On one reading the [check](check.cjs) tries all $2048 \times 2047$ offers. Every ant sends and receives. We get 421,836 arrivals, from 145 to 295 per eye. At most three reports to any eye share an exact ray. Because everybody advances together, the next reading permutes the complete collection of views. This also explains why the ants behind us can furnish the entire photograph without keeping a diary.

There is a second way to see the same sky. Since both 3 and 5 are odd, $P(k+1024)=-P(k)$. Add 1,024 to the five addresses on any route. All three turns still pass or fail together, and every bearing turns halfway around. The second half of the film is already in the first.

## Where the filaments come from

The optional joined [drawing](threads.js) keeps each bearing within its mark. When stride $d$ succeeds at places $k$ and $k+1$ and both reports arrive in the same mark, we join the bearings with a straight line. The same four companions carried both messages. We supply the straight segment between the two readings. Otherwise the stroke ends at its own bearing on the edge of the row. There are 232,808 joins in one lap, including the seam.

Give one eye and one mark a rectangle of area one. Each message deposits one unit of ink in its rectangle. A stroke deposits ink in each block in proportion to the fraction of the step it spends there. Split the longer side of a block if more than one stroke reaches it. Stop when the strokes separate or the block is one pixel. **Joined fine lines** continues to one pixel even for a lone stroke. **256 directions** uses the whole rectangle. For density $n$ the grey value is $255\sqrt{n/(n+24)}$, rounded to the nearest integer.

The picture advances down the screen. Read **up** from the lower edge for later steps in one ant’s journey. The [reader](view.js) uses the same table of pixel boundaries as the drawing. The lens enlarges an existing patch without smoothing it. The canvas uses the device resolution up to 8.4 million pixels and 4,096 pixels on either side.

At mark 42, compare steps 198 through 279. Here is what the [check](check.cjs) finds in a 1,360 by 800 window. Both local blocks and fine lines give these results.

| Measurement | Step of maximum |
| --- | ---: |
| Arrivals at the eye | 243 |
| Total ink across the mark | 243 |
| Mean grey over the mark at one pixel per CSS pixel | 243 |
| Mean grey over the mark at two pixels per CSS pixel on each axis | 244 |

At step 243 the count is 56. At step 244 it is 55. Changing resolution changes how the ink divides among pixels. We apply the brightness curve to each block before taking the mean. The slight change in which step looks brighter first appears in that conversion.

## The colour print

The [photograph](plate.js) uses the finer bearings too. Each arrival deposits one unit of light, split over neighbouring samples. The crowd in its receptor supplies the warmth of its colour. The print adds grain, scatter and a soft glow. With **256 directions** on, we first move the bearings to the centres of their marks. In the optional grain and glow print, the same test gives three answers.

| Measurement | Step of maximum |
| --- | ---: |
| Arrivals at the eye | 243 |
| Ink before spreading, two adjacent samples in the coarser store | 244 and 245 share a row |
| Sum of red, green and blue on the six by two patch of the developed plate | 254 |

The latter two readings use the browser's negative before resizing, the background wash or the lettering. The larger patch of light survives the last report. The eleven steps between the first and last maxima belong to our treatment of the photograph. The ant has already moved on.

From the Swirl root, run

~~~sh
node figures/ant-sky/check.cjs
python3 figures/ant-sky/pack.py
python3 -m unittest -v tests.test_ant_sky
~~~

The raw instrument check adds up all 421,836 reports at four canvas sizes, both grouped and ungrouped, checks each integer pixel against the diamond crossing, and verifies the Mark 110 example.

The [Python check](../../tests/test_ant_sky.py) reads direction 42 directly from the integer legs and checks that the portable file matches the sources. The [Pages build](../../.github/workflows/pages.yml) checks that copy and serves it at `/swirl/sky/` alongside the existing homepage.

**For the next player.** Our ant saw the light come and go. Could she tell that the company changed if we let her keep the counts and took the road away?
