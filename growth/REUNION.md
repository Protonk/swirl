# Meet me at the bell

Alice waits 258 knocks for Dido. Arrange for them to speak at the same bell.

Now Alice waits 260.

[Open the portrait](reunion.html). Inspect the centre at 258 knocks. Choose **Hold the bit**. Give them two more knocks.

## Two ways to be punctual

Use [the open post](ROOM.md), side four, seed four, straight launch, opening 80. At a junction the first letter sets the clock to zero. A knock with mail counts once, however many letters arrive. A lamp flashes for mail on at least three of six consecutive knocks.

[Ring every four knocks](EXPOSURES.md). Alice closes a reading at the bell. Dido opens one. By the time Dido can speak, another bell has gone by. In two more knocks Alice will speak again.

Give Dido a place to keep one bit. She can hold her answer until then. On a wire known to run two knocks late, the receiver can subtract two. The clock and the identity of the wire do some of the work.

Or let Dido wait two knocks to **begin**. Now she reads the same six knocks as Alice.

## A portrait in dates

Watch through knock 8,192 after opening. Take every junction with 521 knocks available from its first letter. There are 16,499. Ring at 0, 4, 8 and so on. There are 516 possible starts, numbered 0 through 515. Alice gets the 129 starts at 2, 6, 10 and so on. Dido gets the 129 at 0, 4, 8 and so on. A reply comes six knocks after its start.

The junction pairs Alice's first flash with Dido's first, their second with their second, and so on. These two flashes need never have seen the same letter. Set a deadline on how long the earlier **delivery** can wait for its partner. If the date expires keep its place in the count. Each reader can number flashes as they arrive. The junction needs storage for pending dates and their ranks, over and above Dido's bit.

Put the two starting dates clockwise on a dial, zero at the top. Send the midpoint of the straight line joining them. Dispatch it as soon as both replies are in. Keep all the points, including repeats. This experiment supplies the circle. The mail and the pairing supply the separations.

| Maximum wait | Take turns | Hold the bit |
|---:|---:|---:|
| 0 | 0 | 11,215 |
| 2 | 18,111 | 11,215 |
| 258 | 26,906 | 26,901 |
| 260 | 26,906 | 26,906 |
| 516 | 26,997 | 26,997 |

The entire difference at 258 is in the following five reports.

| Junction | Pair number | Alice starts | Dido starts |
|---|---:|---:|---:|
| (2, 1, 3) | 34 | 238 | 496 |
| (2, 1, 3) | 35 | 242 | 500 |
| (2, 1, 3) | 36 | 246 | 504 |
| (13, 0, 3) | 1 | 34 | 292 |
| (46, 0, 2) | 26 | 250 | 508 |

On a 516-place dial each pair spans a diameter. All five send the centre. All five have Alice waiting. When Dido holds her bit all five miss the deadline.

A long wait can also finish near the rim. At (145, 0, 3) the first pair starts at 42 and 508. The wait is 466 knocks. The shorter way round the dial takes 50.

## What the receiver can afford

Restore the full wait. Keep the wires, the order of the two readers, the calendar and the rule for pairing public. For each point separately ask for both dates in order. Allow **every** pair of scheduled dates that meets the deadline. The receiver gets neither a model of the mail nor a consultation with neighbouring points.

Away from the centre, draw the perpendicular to the radius through the midpoint. Its two intersections with the circle give the dates. Only Alice can have one of them on her schedule. At the centre any of 129 diameters will do. No increase in precision can choose one.

Grant the receiver one more observation. Let a wire deliver each point immediately on a clock set to zero by the junction's first letter. A known fixed transit time works too. Try **Let the receiver hear when each point was sent**.

* **Take turns.** Subtract six from the dispatch knock for the later start. At the centre subtract another 258 for the earlier one. Their places on the bell clock give their names. There are 129 distinct dispatch knocks.
* **Hold the bit.** Both can now deliver at 504. Alice might have started at 238 and Dido at 496. Alice delivered at 244 and waited 260. Or Alice started at 498 and Dido at 240. Dido delivered at 248 and waited 256. Same point. Same dispatch knock.

The 129 diameters now have 65 dispatch knocks. One occurs once, the others twice. In each double case **who waited?** settles the matter. All five reports in the table arrive at double cases.

At twelve bits per coordinate the receiver reads every other pair exactly. Without dispatch times the five need eight bits apiece to name a diameter. With dispatch times they need none when taking turns and one apiece when speaking together. These are worst-case fixed lengths per report given its cell and available clock. The actual five all give the same answer to the last question.

## One place left empty

Keep the dates and add an unused place to the dial. On 517 places no two dates are opposite. The five now fall just off centre. Magnifying the old picture would have left them together.

Use the original schedules, the full wait and no dispatch times. With $b$ bits on each axis multiply each coordinate of the unit disk by $2^{b-1}-1$ and round to the nearest integer, ties upward. One code on each axis goes unused. For a cell with several possible date pairs, list them in order of Alice's date, then Dido's. Ask the sender for the shortest fixed-length index into that list. A sole entry costs nothing.

| Dial | Bits per axis | Occupied cells | Reports readable alone | Calendar pairs readable alone | Extra bits requested |
|---:|---:|---:|---:|---:|---:|
| 516 | 12 | 3,635 | 26,992 | 16,512 | 40 |
| 516 | 16 | 3,635 | 26,992 | 16,512 | 40 |
| 517 | 12 | 3,637 | 26,992 | 16,504 | 15 |
| 517 | 14 | 3,639 | 26,994 | 16,540 | 3 |
| 517 | 15 | 3,639 | 26,997 | 16,639 | 0 |
| 517 | 16 | 3,639 | 26,997 | 16,641 | 0 |

At fourteen bits all five have separate cells. Three still admit an alternative the post never sent. At fifteen bits only (186, 444) and (446, 188) share a cell. Neither occurred.

The readers made 4,256,742 comparisons. Alice flashed 28,180 times and Dido 28,153. In all, 1,218 junctions supplied pairs. The other 2,339 flashes had no partner. Sending the 26,997 points at twelve bits per axis costs 647,928 bits before repairs. Sending the ordered dates directly takes fifteen bits per pair, or 404,955 bits. These prices cover the payload of one transmission. They omit clocks, addressing, framing, storage and the request back to the sender. Changing the dial or precision needs a fresh transmission from the retained dates.

## Who sat together?

Exchange Dido's whole tapes between addresses with equal numbers of Dido flashes. Sort each group by the three coordinates and rotate by half its length rounded down. Both collections of tapes survive. Every junction keeps its original number of pairs.

| Full wait, 516 places | Pairs | Distinct date pairs | Inside half the radius | At the centre |
|---|---:|---:|---:|---:|
| Original | 26,997 | 3,639 | 175 | 5 |
| Exchange | 26,997 | 6,630 | 1,044 | 18 |
| Redate Dido's reply at delivery | 26,997 | 3,639 | 172 | 0 |
| Delay Dido's reading | 28,180 | 129 | 0 | 0 |

Count before rounding. A chord midpoint lies inside half the radius just when the shorter arc exceeds a third of a turn. On this dial that puts the absolute difference strictly between 172 and 344.

Redating puts both readers on the same set of places. An unequal pair and its exchange have the same midpoint. The 11,215 pairs that remain readable at twelve bits are precisely those that met without waiting after Dido held her bit. Delaying her reading instead makes every pair equal. Every point lands on the rim.

## The penny

[Try the penny](reunion.html#penny) on the two [travelling strips](EXPOSURES.md#the-deal) only. Use all four phases at all 136 junctions. The question concerns **every** six-knock window, including the ones neither reader saw. Did any qualify?

The old penny went to heads on a flash, whichever way it started. Try a rule we can undo. Leave the penny alone in the dark. At a flash read its **closing date** on a twelve-place clock starting at first contact. At 7, 8, 9 or 10 do nothing. Anywhere else turn it over. Wait for the last delivery, even if Dido is still holding a bit after the readings end. A change of face says yes.

In each phase 128 trials make no turn, five make one, one makes three and two make 35. Every answer is right. There are 8,190 shared periodic flip rules of periods one through twelve, counting repeated descriptions. The [exhaustion](reunion.py) finds just this one. The restriction matters. Both readers use the same clock, every dark answer leaves the coin alone, and the flip decision uses only the date modulo the period.

| Rule for meeting | Errors with turns | Errors setting heads on the first flash |
|---|---:|---:|
| Take turns | 0 | 0 |
| Hold the bit | 0 | 0 |
| Redate it | 10 | 0 |
| Look together | 32 | 6 |

At (650, 0, −2) in phase zero Dido flashes at 10 and Alice at 12. Hold Dido's bit until 12. Give the gate both original dates and it turns once. Give it 12 twice and it turns twice. Every shared rule on identical dates cancels in pairs here. Holding the exits fixed in the post also defeats the twelve-place rule, with 9, 6, 9 and 6 errors on the original schedules.

Given a flash and its date, the same operation restores the old face. Running the penny backwards requires a source for those controls. A change of face alone cannot tell one turn from 35. The experiment prices bits and waiting time. It has no heat measurement.

## To tell a friend everything

Hide the address on the original two strips. Make the list of possible tape pairs and the phase public. Each reader gets their own 129 replies. They send simultaneous fixed-length messages to let each recover the other's whole tape.

| Sender | Phase 0 | Phase 1 | Phase 2 | Phase 3 |
|---|---:|---:|---:|---:|
| Alice | 2 | 1 | 1 | 2 |
| Dido | 1 | 2 | 2 | 1 |

Send whether you ever flashed. When a second bit is called for, send whether you flashed at 47 or 48. Group the possible pairs by the recipient's tape. The largest group has two distinct sender tapes in the one-bit cases and three in the two-bit cases. The messages distinguish them within every group.

Give both the correct verdict first. Group by the recipient's tape **and** that verdict. The largest group now has two alternatives in every case. Each reader can send the same one-bit message.

Did you flash at 35, 36, 65 or 66?

## Replay

~~~sh
python3 -m growth.reunion
python3 -m unittest -v tests.test_reunion
python3 -m growth.check
~~~

The [Python referee](reunion.py) finds every window covering three successive occupied knocks. The [browser](reunion.js) counts directly on the recorded mail. The last check needs Node and Rust. It compares all completed junctions and both schedules of possible coordinates on both dials at every offered precision. The [integer intervals](gibbs.py) enclose both coordinates before rounding. At one sixth of a turn either side of zero the vertical coordinate is exactly minus one half. Keeping this value exact settles the four boundary ties when both readers can use those places.
