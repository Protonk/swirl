# Do we see the same sky?

[Watch](https://protonk.github.io/swirl/sky/) · [An apology for *see*](https://protonk.github.io/swirl/sky/#apology) · [Take it away in one file](offline/one-ant.html) · [The first telescope](../starry-night/README.md#one-star)

> A light lasts five seconds. Nobody who brings it to us at the start is still bringing it at the end.

[![Blue and gold streams of light made from the views of hundreds of ants](horizon.jpg)](https://protonk.github.io/swirl/sky/)

**Hold anywhere.** The line at your finger is one ant’s view. Slide up or down to change ants. Slide sideways to count the messages from one direction. With the keyboard, hold Space and use the arrows. Shift moves ten places at a time. Hover over the asterisk for a footnote. Tap it or press Enter on it for the full explanation.

**Whose eye is it?** The [drawing](view.js) spreads a stretch of the walk over the whole screen. Each line belongs to the ant in that place. The [gesture](walk.js) supplies a height and a bearing. We take the count directly from the chosen eye. Pick a fleck of light. Does it have a messenger?

The ant one place behind us sees what we saw a step ago. The next sees what we saw two steps ago. A vertical strip of the photograph can be read as a crowd’s view at one instant or one ant’s view over time.

On a Mac, from the Swirl root, run `open figures/ant-sky/index.html`. If you have Reduce Motion on, choose **Animate**. You can append `?motion=on` to the address. To shift the whole field halfway round, try `?ant=1024&motion=on`. The page runs offline.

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

For the [road](road.js), take the opening slip $(3,5)$ from [the game](../../README.md). Start at zero. Add the odd numbers from 1,023 down to −1,023, then subtract them in the same order. Call the successive positions $q(0),q(1),\ldots$. The first half returns to zero. The second half draws its negative. At place $k$ the ant stands at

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

## Where the light comes from

The [reader](view.js) uses the same scale as the rolling photograph. Let $x,y$ run from zero to one across the page and down it. If the picture spans $L$ steps and the lower edge is at $t$, read place $⌊t-(1-y)L⌋$ modulo 2,048 and direction $⌊256x⌋$ (255 at the right edge). The [grains](shore.js) give each arrival in this line one bead. Their size and lacquer belong to the drawing. The [photograph](plate.js) uses the finer bearings too. Each arrival deposits one unit of light, split over neighbouring samples. The crowd in its receptor supplies the warmth of its colour. The print adds grain, scatter and a soft glow. A bright speck on the print by itself gives us no count.

Try to date the peak of the light at 42 from the picture. In the window from step 198 through 279 the [check](check.cjs) finds three answers.

| Measurement | Step of maximum |
| --- | ---: |
| Arrivals at the eye | 243 |
| Ink before spreading, two adjacent samples in the coarser store | 244 and 245 share a row |
| Sum of red, green and blue on the six by two patch of the developed plate | 254 |

The latter two readings use the browser's negative before resizing, the background wash or the lettering. The larger patch of light survives the last report. The eleven steps between the first and last maxima belong to our treatment of the photograph. The ant has already moved on.

From the Swirl root, run

~~~sh
node figures/ant-sky/check.cjs
python3 -m unittest -v tests.test_ant_sky
python3 figures/ant-sky/pack.py
~~~

The [Python check](../../tests/test_ant_sky.py) reads direction 42 directly from the integer legs. The last command remakes the portable file. The [Pages build](../../.github/workflows/pages.yml) checks that copy and serves it at `/swirl/sky/` alongside the existing homepage.

**For the next player.** Our ant saw the light come and go. Could she tell that the company changed if we let her keep the counts and took the road away?
