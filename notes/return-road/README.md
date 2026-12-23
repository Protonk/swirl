# Did we pass the other three?

[Play One turn or four?](https://protonk.github.io/swirl/return-road/) · [Ten or eleven?](hoop.md) · [Where the question came from](../triangles/README.md)

[The Witch of Agnesi](agnesi.md) brought us a way for two strangers to compare their slips when they meet. It costs both originals.

At an eight-road station take the fourth road round. You could go across in one turn. You could go round one place at a time. You would leave by the very same road.

## What Alice heard

Give Alice two covered slips prepared alike. She moves one at home and hears **8**. She sends that slip away. When it comes back she joins it to the other one. Her next two moves say **21** and **34**.

She keeps the three calls and compares the two gaps. Thirteen each time. On the same roads with four little turns at the far junction, she would have heard **8, 21, 32**.

| Work at the far junction | Send one of two (3,5) slips | It comes home | Join the one left behind | Calls after joining |
| --- | --- | --- | --- | --- |
| One turn | (8,5) | (5,8) | (8,13) | 21, 34 |
| Four little turns | (8,5) | (8,5) | (11,10) | 21, 32 |

[What can a mirror hand on?](../reflection/README.md) takes away the matched openings. Instead of asking which way the traveller went, let the first two calls set a place to receive a working slip.

The table belongs to us. Alice gets only the three calls. She pays for two original slips, three moves and a join. We supply the sendoff and return to the same hand, the fittings, the agreement of the openings, the ability to register the calls and a way to compare the gaps. No clock, view of the road or report of a missing word is needed. In these trials neither opening number is twice the other.

**The changed rule that defeats her.** Let the dealer turn just the travelling slip over at the start. Now four little turns can give her the very same ordered delivery (8,13) and the same calls forever. [Luna's calculation](listener.md) and [the replay](listener.py) use real slip operations.

The [proof for arbitrary openings](../../formal/Swirl/TwoWords.lean) needs no promise about 3 or 5. For matched positive unequal openings, whenever she gets three calls, equal gaps mean a reversed delivery. The only failure to get all three is a kept delivery when one opening number doubles the other. If she misses the first call, even the complete later record can fail. Matched (4,5) returned reversed and matched (1,7) returned unchanged both deliver (9,14). The missing words were 9 and 8.

Sol went further. In [any fixed finite tree of moves and joins](../../formal/Swirl/Carry.lean), an exchange can be pushed back through a move, or back through a join by turning both inputs. Push all of them back to the opening stock. A dealer free to orient each original slip independently can duplicate every call and the exact final delivery without any exchanges on the road. The dealer gets to see the fixed plan. No copying, splitting or adaptive strategy is covered.

## What we expected

**My prediction before the first run.** I expected an adjacent turn at every stop to preserve the order of two entries on every return. I thought passing over one road each time would produce a reversed return. I was wrong about the second trial. On [Nine stations](../../figures/five-returns/README.md#nine-stations-on-either-five-point-surface), all 144 two-place departures came back after eight crossings with the entries in order.

**My next prediction.** The opposite exits give a trip from 0 to 1 to 4 and back to 0. I expected the entries to exchange places. Breaking just the turn at 1 into four little turns should cancel the exchange. This time both predictions held.

## Two places on a road

Use the [existing circular lists](../../figures/five-returns/roads.js). There are two triangles on a road. Put one entry beside each triangle. Here are all the lists needed for this trip.

~~~text
at 0      1   2   7   5   4   8   6   3
at 1      0   2   5   6   4   7   8   3
at 4      0   8   2   6   1   7   3   5
~~~

On crossing a road let each entry stay with its triangle. For example, the neighbours of 1 in the first row and the neighbours of 0 in the second are both 3 and 2. Those are the third points of triangles 013 and 012. The entry beside 012 reaches 1 beside 012.

At a station the arriving and departing roads cut its circular list into two arcs. Carry each entry to the other end of its own arc. Include the turn at home so the two entries end up beside the original road. These are instructions we supply. They need neither a common clockwise nor a table of road signs.

At 1, follow the entry beside 012. One arc goes from 0 through 2, 5 and 6 to 4. The entry leaves beside 146. Break the same turn into four adjacent turns within the station and watch the third point instead.

~~~text
road at station 1     0    2    5    6    4
third point           2    0    6    5    7
~~~

It leaves beside 147. No one travelled to stations 2, 5 or 6. At the end of the entire trip this entry has crossed to the other side of 01 in the first installation and kept its place in the second.

## Which decisions survive?

Reversing a circular list exchanges the names of the two arcs. Rotating it changes where we start writing. Neither changes which ends lie on the same arc. Taking the four little turns the other way round works too. Every one-place turn exchanges the local preceding and following slots. Four exchanges restore them. Renaming the stations consistently preserves all these incidences.

For a check against the old signs, let $d_i(j)$ alternate between $+1$ and $-1$ around the list at $i$, starting with plus. On road $ij$ the following corner at $i$ and the following corner at $j$ belong to the same triangle exactly when $d_i(j)=d_j(i)$. This follows from alternating the two triple systems in the construction of the lists. Crossing the road therefore has sign $d_i(j)d_j(i)$ in these local slot names. A direct turn contributes a minus. The product on a closed trip is exactly the old product of road signs.

Group those factors at the stations instead. A turn of $k$ places contributes $(-1)^{k+1}$. Its parity is the parity of the $k-1$ roads passed over. **Include the corner at home.** Every adjacent corner contributes plus. An opposite corner contributes minus. Replacing a direct turn by adjacent transfers keeps the exit and can change this product. Agreement on every adjacent turn does not settle how a longer turn is made.

## The six pairings

Sol asked if one closed trip could exclude all [six ways of pairing the triangles](../triangles/README.md#can-every-end-find-a-partner) with even numbers of ends at every station. For the hypothesis that chosen roads preserve the entries and all others exchange them, the answer is **no, however long the trip**. [Two trips suffice](survey.md). They require two particular itineraries. The original traveller following a single face never receives that test.

Merely choosing twelve roads has no effect on the [apparatus](../../figures/return-road/corners.js). We can test a claim about what a choice would *do*. We cannot discover a mark that never participates in a move.

Run `node figures/return-road/check.cjs` for all 84 three-road circuits and all 512 choices of local reversals, with cyclic shifts and sample relabellings. Run `node notes/return-road/survey.cjs` for the six candidates.

**For the next player.** Can two slips earn a common beginning? If we give the dealer a way to send two pieces away from one meeting, what must that meeting remember or spend?
