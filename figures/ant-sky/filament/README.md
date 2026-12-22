# Inspect a filament

Pause the sky and open **Inspect**. The window is specified by the detector
mark, first reading and number of readings, with readings wrapping at 2,048.
The white bars count the reports at that mark. The second graph gives each
report's measured position inside the mark, with the centre at ½. Select a
reading by dragging either graph, using the slider or stepping with the arrow
buttons. Adjacent marks can be included. Set the within-mark resolution
to halves or quarters to count reports in those sub-marks. A boundary
belongs to the sub-mark on its right. Binning uses the original integer
remainder or the direct recorded offset before rounding for display.
The two charts stay aligned by reading. In coarse modes, bars give the
counts in each division, and the comparison gives the number of readings
with any different division count. Select the first differing reading to
see the two vectors side by side. Bearings restores the raw positions. The 90° views have two outer walls,
so a detector at a wall has only one neighbour.

The data comes from `AntSky.look` or `Bottle.record(field).look` using integer
reading numbers. Neither the printed ink nor its pixels enter this
measurement. The meeting detector keeps acquired readings only and omits the full-film inspector. The ant can count the reports at her mark. The investigator's
record also gives their bearings and identities. For the original sky the
closest companion, who delivers the message, has fixed relative identity
$d$, the stride. All ants advance together, so its road place is
$(k+d) \bmod 2048$ at reading $k$. The displacement from the eye to that
companion is an integer vector. Divide its entries by their common positive
gcd to display the exact reduced ray. The within-mark offset is the rational
remainder $((128s+r)\bmod 2r)/(2r)$, where $s$ is the diamond side
coordinate and $r=|dx|+|dy|$. For direct Freehand reports the recorded
offset is the floating-point value returned by Bottle, displayed to six
decimal places. Each image index names a position in the current frame's
lifted list of lamps. The table shows its slip, lift index and coordinates.
Image indices may be reused at a call.

## Two filaments

[Inspect original mark 110](https://protonk.github.io/swirl/sky/?inspect=110,256,57), readings 256 through 312. There is no report at
either endpoint and one at each of the 55 intervening readings. The exact
ray is (-537, 215) throughout. The stride is $623-2k$, so the messenger
identity changes on every occupied reading. This is a continuity of counts and
bearings that survives in the raw reports without connecting their ink.

In Freehand, place a table at 36 and draw the traveller from 5 to 31. Call
once to seat the pair (36,31). [View that paper in the 360° sky](https://protonk.github.io/swirl/sky/?ant=684&align=oldest&inspect=110,684,57&freehand=#1/36.500.36.31//9,1), at mark
110 from reading 684 through 740. [Edit the paper in Freehand](https://protonk.github.io/swirl/freehand/#1/36.500.36.31//9,1). There is the same count on each reading.
Image #209 supplies every occupied reading and moves across the right half
of the detector while the original ray stays in the left half. This is a
match of the **counts per reading**, and the held-out split distinguishes
the two constructions. The summed absolute differences of the two
half-mark counts are 110, and the corresponding sum for the two adjacent
marks is 15. Splitting into halves or quarters distinguishes 55 of the 57
readings, with the first difference at original reading 257 (candidate
reading 685). No equivalence of their wall clocks or their wider skies follows.

## Find in Freehand

Search is on demand over the small library in `find.js`. The 31 seated
papers are constructed with `Paper.place`, `Paper.write` and `Paper.call`.
The remaining three start with a table and an uncalled traveller. The search
replays all 2,048 readings for each paper in the earlier oldest-table alignment using `Bottle.record`, with the
selected direction and mark. For each possible starting reading, including
wraparound, it adds the absolute differences between the matching counts
of the two windows. Retain the earliest best start per paper, sort by score,
and offer the first six papers. A score of zero means an exact count match
over that window. All other scores count the magnitude of the mismatches.
Split and neighbour scores are held out of the ranking. They compare the
same aligned readings and use the same absolute-error measure.

The search is deliberately bounded to those 34 small constructions and
2,048 possible starts per construction. It does not enumerate all papers,
all cuts, or all possible ways of rescaling a clock. It yields to the
browser between batches of two papers and can be cancelled. The inspector
overlays each candidate's counts and measured bearings in amber. Open
the matching sky at its actual start in that explicit earlier alignment or take the paper back to Freehand to
edit it. The construction hints give the steps from a blank paper.

For the mark 110 example, the first three paper candidates have score zero
at reading 684: tables 36, 44 and 89 with seated guests (36,31), (44,26)
and (89,86). Each is replayed by the search. The test checks the complete
count sequence and the held-out scores of the first.

## A full lap

The current direct 360° sky cannot reproduce all the original counts
reading for reading over a full lap, regardless of the alignment. Each
direct frame holds the installed list of lifted lamp positions for 128
readings. In each lifted hexagon a lamp lies at inset 3/8 and the eye lies
on the central hexagon at inset 1/8. Interiors of distinct lifted hexagons
are disjoint, and the two inset polygons in the central hexagon are
disjoint. Thus there is no zero displacement. Each direct image reports
once at every reading and the total of all detector counts is constant
within a frame. At most 15 transitions before the seam and 16 per cyclic lap can change that
total. The original sky changes its all-mark total 1,683 times between
successive readings within 0–2,047 alone (its first two totals are 230
and 234), and 1,684 times including the seam. The full original lap has 421,836 reports. A cyclic alignment
cannot change the number of transitions.

Run from the repository root:

```sh
node figures/ant-sky/filament/check.cjs
```

The finite check covers the witness, all search papers and phases, buildable
paper round trips, cyclic readings, quarter-view wall neighbours, all-mark
original totals and the direct frame totals in every library exposure.
