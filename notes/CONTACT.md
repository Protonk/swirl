# A note at the meeting

[17 first](https://protonk.github.io/swirl/sky/?ant=256&motion=off&align=meeting&freehand=#1/21.100,34.200,17.300,13.400/8.9.500,5.8.600/7,1) · [13 first](https://protonk.github.io/swirl/sky/?ant=256&motion=off&align=meeting&freehand=#1/21.100,34.200,17.300,13.400/5.8.600,8.9.500/7,1)

Both walks are paused at reading 256. Look under the note. One eye
counts **4 of 254** at mark 0, the other **3 of 254**. The lamps are in
the same places. A meeting changed where one observer draws the edge
of a mark. To follow the difference from the beginning, enter reading 0
in each walk and press **Next side** twice.

**Prediction before checking.** Swapping two empty tables which no traveller can
reach keeps the later words and the fixed-registration reports. The old
registration may change immediately. Reversing the two travellers due at
17 and 13 should change the contact note even though both eventually sit
at their tables. I expect the exact midpoint and the contact appointment
to be necessary for the note.

## Arithmetic and the installed compass

Freehand's ordered table list chooses the first table with address equal to
the caller's sum. An unoccupied match is replaced in place with a seated
guest. A second guest invokes the Glider cut, removes the old table and
appends any resulting table at the end. The free releases append to the
queue. The Lean model erases horizontal lanes and preserves these ordered
operations, including duplicate addresses.

The theorem `below_same_words` compares two papers with identical queues
and arbitrary tables below every current caller's sum. A move cannot
decrease the sum, so the hypothesis persists by `below_preserved`.
No caller ever reaches those tables and every finite prefix of words agrees.
The result covers this sufficient scope. Other reachable tables can release
new slips, which may invalidate the hypothesis.

Try two free slips (5,3), (5,3) and two empty tables at 3 and 5.
Neither table can be reached. Exchange just the tables. Under the old
alignment every one of 2,048 rows of counts changes. With fixed alignment
zero rows change. With the meeting detector zero change. The result about
words holds at every length. The count comparison is a finite browser test.

An empty table alone does not establish that it is idle. Put an empty
table and a table bearing guest (13,8) both at 13. Send (8,5).
With the empty table oldest, the word 13 seats the caller and the queue
empties. With the occupied table oldest, the opposite meeting makes the
Glider releases and the next word is again 13. Both computations are
checked in Lean.

## One appointment

Put empty tables 21, 34, 17, 13 in order and travellers (8,9), (5,8).
The calls 17, 13 seat both travellers and the queue empties.
Exchange the travellers and the calls become 13, 17 with the same final
table list and empty queue. Exchange the first two tables and the two
calls still agree. Although 21 and 34 are above the initial words,
both travellers seat before ever reaching them. The general below-table
theorem is a separate sufficient condition.

The Fibonacci ruler has $F_7=13$, $F_8=21$. Both words lie in interval 7
under the convention that its lower endpoint belongs to that interval.
The exact midpoint is 17. At the first call, $7\bmod6=1$, so a matched
table at 17 supplies a contact. At the second call the phase is 2 and the
contact fails. Word 13 is the lower endpoint and cannot meet the strict
midpoint condition. The Lean examples compute the intervals and check the
latch for both orders, including the idle-table exchange.

## What the sky receives

The Freehand exposure advances one call for every 128 readings, so the
first call occurs at reading 128 and the second at 256. The contact
registration follows the fixed installation until a matched table
at the exact midpoint and proper call phase supplies its note. The note
then persists. It changes the detector cut without moving a lifted lamp.
The apparatus supplies a ruler, a pace of one side
per call interval and a contact across the tracks at equal folded
addresses. Only the yes or no reaches the detector. It keeps no word,
address or seat list. We chose the half-mark response. This example
isolates a difference made by a measuring instrument. It provides no
evidence of a force moving the lamps.

The older registration computes a peg from the first table's Fibonacci
interval modulo six. Swapping the empty 21 and 34 changes this peg from
2 to 3 before any caller moves. The fixed registration uses peg zero.
The meeting registration also uses peg zero and keeps the first
admitted contact. The checked reports distinguish the old registrations
at reading zero and the two contact appointments after both travellers
have sat. The latter comparison isolates the note because the final
arithmetic field and lamp positions agree. The counterexample to a
rounded midpoint in the browser checks uses an integer one unit above
the exact midpoint whose displayed rank rounds to 49.5.

Both walks start with two lamps. Both admit six rings, 127 hexagons.
The aperture depends on opening lamp count. Equal final papers alone
would be a bad control if different openings admitted different rings.
The two full films also let an investigator look ahead. The meeting
walk shows only the prefix acquired through the chosen reading.

The [Lean Paper model](../formal/Swirl/Paper.lean) and
[contact latch](../formal/Swirl/Contact.lean) prove the ordered arithmetic
and the contact test. The geometric projection and ink remain in the
[Freehand browser check](../figures/ant-sky/freehand/check.cjs), which
replays all 2,048 readings for the stated preparations, checks the
exact midpoint rejection and tests acquisition of the local prefix.
The Lean statement makes no claim about other celestial projections.

Run `lake build Swirl.Paper` from `formal`. All the Lean examples and
theorems compile against the actual shared Slip module.
