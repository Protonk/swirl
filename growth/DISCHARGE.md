# The other lightning rod

Two lightning rods on two apartment buildings in São Paulo sent up leaders. One connected. At the other rod the current reversed.

What could you learn about the connection if you were stationed at the rod that missed?

[Open the viewing room](rod/index.html) · [Twelve prints](rod/two-calls.jpg) · [The arithmetic](discharge.py)

From a checkout on a Mac, run `open growth/rod/index.html`. The post and both high-speed films run directly from disk in a recent browser. For the laboratory plate see [Double pulse](#double-pulse).

![The same four delays on three openings of the post. Blue is the first call alone. Gold is every departure changed by the second call.](rod/two-calls.jpg)

## Wait one more delivery

Start at opening 77. Try the two buttons **33** and **34**. In each case send one call at service zero and the other at the indicated service. Suppose you had printed two copies of the first call, started the second late, and added them door by door, cancelling in pairs. When would the mail give you away?

| Second call | First false prediction | House | Adding | Playing |
|---:|---:|---|---|---|
| 33 | 44 | (11, 0) | 000010 | 000001 |
| 34 | 36 | (2, 0) | 000001 | 100000 |

One delivery later buys you an answer eight deliveries earlier.

At house (2, 0) the first call found the mark `110010` and left `110011`. A letter comes back there at 35. Send the second call at 33 and it gets there **with** that letter. The house sends both straight through. Send at 34 and the returning letter has already changed the mark to `111011`. The house turns the new arrival.

Here is the full check for that opening. For delays 1–29 the first disagreement comes four deliveries after the second call, for 30–33 it comes eleven after, for 34–64 it comes two after. These are the 64 cases in [the test](../tests/test_discharge.py). The two words in the table are the departures of the whole house at that service, including any traffic already there.

## Who writes on whom?

Give each house six incoming lanes, six outgoing lanes and six marks, all in the same cyclic order. Read words from the right, beginning with lane zero. A lane keeps its heading when it enters the next house. Even a zero is a delivery. A house combines the next item from each incoming queue before it sends.

* With exactly one marked door, turn every arrival one lane forward. Also send the arrival on the exceptional lane straight ahead.
* With exactly one unmarked door, do the same thing with the turn reversed.
* In every other case send everything straight ahead.

Add contributions on a lane modulo two. Now toggle each mark by the bit the house sent on that lane. Those toggles are precisely the strokes in the print of the actual run. A photograph adds strokes over an exposure. The house retains their parity and uses it.

The rule is reversible. Given the new marks and the departures, toggle once more to recover the old marks. If there was an exceptional lane, undo the turn. The extra copy now lies a lane away from the original, so add the original there again to cancel it. Each road is invertible too. Undoing a whole service ends by subtracting the contribution of the returning belt seat. The [test](../tests/test_discharge.py) inverts all 4,096 local pairs and takes the post backwards across the seams with no saved film.

### The control

Hold the marks fixed. Each local rule now adds exactly, including when it forks. Routing permutes lanes and the next belt word adds at the inlet. By induction the two-call run equals the sum of the single-call runs at every service. The interaction plate must stay black for every opening and every delay.

Let the mail write again. In **Overlay**, blue is the run with the first call alone. Gold is the difference between that run and **Together**, the actual two-call run. Gold includes departures suppressed by the second call. **Interaction** subtracts the delayed blue copy from the gold. All comparisons use the full address, heading and service before any projection onto the screen.

Opening 77, delay 16, services 0–179 inclusive give these counts of ones.

| Marks | First call alone | Changed by second | Interaction | First disagreement |
|---|---:|---:|---:|---|
| Held | 16,285 | 9,199 | 0 | none |
| Written | 16,027 | 30,313 | 39,319 | 20 |

At service 4 house (4, 0) sends `000001` and changes `111100` to `111101`. At 20 it turns the second call to `100000`. This accounts for the two strokes on the first interaction plate. **Inspect** shows the predicted and actual departures at one of the first houses to disagree. A shared departure is white.

## Ask A about B

For **The witness** we keep opening 77. House A is at (−59, 44) and B at (4, −37). They are 81 roads apart. No step changes the second coordinate by more than one, and 63 steps (1, −1) and 18 steps (0, −1) suffice. Wrapping either coordinate would take longer.

A already has a mark of weight eight, the fourth from the right. Count an empty mark as yes. Does it say whether B has ever received at least two ones in the same delivery, up to and including the service at which we read A?

A belt of 512 seats supplies the alternatives. Seat zero calls. Either no other seat calls or just one of the remaining 511 does. Delay zero in the player means the single call. Each trial starts with empty mail. The investigator compares A's mark after service with B's history of arrivals through that service.

| Read A after service | Wrong on | Correct on |
|---:|---|---:|
| 146 | delay 16 | 511 of 512 |
| 147 | none | 512 of 512 |
| 148 | delay 17 | 511 of 512 |

At 147 there have been meetings for delays 1–7 and 9–16. Delay 8 is worth playing. A says yes at 96, then withdraws it at 136. B gets a single one at 139. Compare delay 17 with no second call. Through 179 the entire local record at A is the same. The meeting at 148 in just one run defeats **every** answer restricted to that record.

We chose the houses, bit and reading date by looking at runs. Extending the comparison from 65 openings to the full belt kept the agreement. Over services 0–221, 147 is the only perfect date on which both answers occur. A second seat beyond the last service inspected agrees throughout with no second seat. No bell has been provided to tell A when to read. The two houses can have a common past. In particular the agreement gives us no transmission time from B to A.

### Two ways to spoil it

Keep delay 16. Magnify B. At 147 the word delivered to B is `001100`. By then the only nonzero word A has received was `001000` at 104.

* **Flip near B.** Change the initial mark at (6, −39) from 57 to 61. The first nonzero arrival there comes at 145. The way through (5, −38) is lost. At 147 B receives `001000`. The meeting disappears. Every word received and sent at A and every mark there agrees through 147.
* **Flip at A.** Restore that house. Change A's opening mark from 11 to 3. At 147 the meeting stands and A gives the opposite answer. **All the mail at every house agrees through 220.** At 221 the word `010000` finds mark 1 in the first run and 9 in the second. The first house turns it to `100000`. The second sends it straight.

The last comparison is particularly cheap to check. Until the first disagreement only A can have a different mark. Its nonzero receipts through 220 come at 104, 168, 183 and 192, with words 8, 16, 16 and 2. In both runs all four go straight. The final one leaves the two marks 1 and 9. We can photograph every departure in the post, right down to its service and lane, and miss the distinction that A has been using to answer us.

## What the viewer brings

The post is a 401 by 401 periodic triangular grid. The six headings in order are (1, 0), (0, 1), (−1, 1), (−1, 0), (0, −1), (1, −1). The belt at the centre adds its current seat to the incoming word and advances a place. Calls carry a one on lane zero. The seats are prepared at the outset and retain their contents.

Number the houses in row order from zero. At house `v` in opening `k` take the six-bit sector of Eve's walk at visit `v + 1 + k`. The sector is the floor of 64 times the visit number times the base-two logarithm of three halves, reduced modulo 64. [TABANRNG](../swirl/tabanrng.py) certifies the same floors using the fraction 6083727/10400200 throughout the required range. The browser's largest numerator is below 2⁵³ and the distance of a nonintegral quotient to an integer is at least 1/10400200. No random draws enter.

The layers are a convenient way for us to service the queues. With initial inputs in place, the next layer at a house needs only the preceding departures of its neighbours and, at the inlet, the next belt seat. Immutable input batches make the result independent of the order of ready houses. The sparse programs skip zero words since they leave all marks unchanged. No house needs a count of the services at a distant house.

The stack raises each successive departure one level. An optional shear translates entire levels using the integrated motion of two decaying horizontal harmonics. The plan looks straight down without shear or perspective. Drag to turn, shift-drag to pan, scroll to zoom. Space plays the stack, and arrow keys step the exhibits when focus is outside the controls. The screen supplies the orientation, exposure, glow and brightness scaling. No one in the post gets to read the canvas.

[Choose one of twelve prints](rod/sheet.html) to play it. **Save sheet** regenerates the JPEG. [In plain sight](../figures/in-plain-sight.md) supplies the chess tree used for comparison.

## Two cameras

In the São Paulo flash of 1 February 2017, six upward leaders were reported. The two instrumented rods were A on P1 and B on P2. B connected. At A the investigators measured a reversal reaching −701 A. The instrument record is in [Saba and colleagues, figures 1, 2, 4 and 7, sections 4.3–4.5](https://doi.org/10.1029/2022JD038082). This single observation suggested our question about the other house. The post makes no prediction of that current.

Camera data © Marcelo M. F. Saba (2022), INPE. [Supplementary data for “Upward leaders from instrumented lightning rods competing to connect a downward leader during a lightning attachment process”](https://doi.org/10.5281/zenodo.7244891), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The excerpts in `rod/recordings.js` retain that licence. We selected frames, kept their timestamp fractions and exposures, and repacked the original pixel bytes with gzip and base64. The viewer decodes the ten-bit codes, adjusts contrast and optionally masks columns, marks high codes or takes maxima across exposures. These codes do not measure calibrated radiance.

| Camera | Image | Frames per second | Zero-based file indices | Separate late sample |
|---|---|---:|---|---:|
| V12 | 128 × 360 | 70,000 | 25–50 | 98 |
| V711 | 368 × 416 | 37,800 | 21–35 | 61 |

Both files share the UTC second 1485975670. Discard the two status bits of each TIME64 fraction before subtracting tags. The zero of the viewer is V12 frame 50. The authors use the attachment as their origin. Choose the closest V711 tag for each V12 tag. Some neighbouring steps therefore share one V711 picture. With a longer exposure selected, each camera takes the pixelwise maximum over its own last available frames in the excerpt. The late sample always stands alone. The two cameras span different intervals even at equal frame counts.

The display uses `255 × (code / 1015)^exponent`, clipped to byte range. The gold overlay counts codes at least 1014 in the displayed region before contrast adjustment. A covered right side excludes columns from 83 in V12 and 126 in V711 onwards. This is a crop of the view, with all contributions to the recorded pixels retained. See the [Vision Research CINE format](https://phantomhighspeed.my.salesforce-sites.com/servlet/fileField?id=0BE1N000000kD2i), TIME64, section 5.1.2 and tagged blocks 1002 and 1003.

To rebuild the excerpts, download the two files from the record above. [The extractor](rod/archive.js) checks both SHA-256 digests. Node needs no packages.

~~~sh
node growth/rod/archive.js "V12 attachment.cine" "V711 attachment.cine"
~~~

## Double pulse

[Nijdam, Takahashi, Markosyan and Ebert, figure 4, p. 7](https://arxiv.org/pdf/1310.4307v2#page=7) put two successive exposures in different colours. Each panel is a separate trial in artificial air. The interval changes between trials. The chess print selects different continuations from one position. The gold in the arithmetic print is a comparison between two runs. All three operations can put gold beside blue.

The authors' figure stays local. Choose the saved arXiv v2 PDF in **Double pulse** or install the plate beside the player once.

~~~sh
node growth/rod/archive.js --plate /path/to/1310.4307v2.pdf
~~~

Both routes check the embedded JPEG's digest. The viewer frames individual panels, sets the delay labels outside the pictures and turns each view by half a turn. The source PDF and the ignored local copy stay out of Git.

## Checks

~~~sh
python3 -m growth.discharge
python3 -m unittest -v tests.test_discharge
python3 -m growth.check
~~~

The last command uses Rust and Node for Swirl's larger checks. For this room it compares both implementations on all gate outputs, the opening sectors, four films and every distinct belt prefix through service 221. It checks both edits and unpacks every archived frame. The comparison uses the mail before drawing.
