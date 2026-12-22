# Three decisions at thirteen

**Prediction, entered before checking the Lean comparison.** From table 13
and free slips (5,3), (3,5), the three meeting rules should give the same
first four calls, 8,8,13,13. The uncut rule should leave a table at 34
with no free traveller, the Thirteen cut should leave a table at 13
and next call 8, and the Glider cut should leave a table at 21 and next
call 13. I expect all three to conserve the two columns at the meeting
itself. The equal columns require no further move on their joined slip.
Choosing what to release and in which order requires another rule.

## What has to happen

Suppose both arrivals were made by positive unequal slips calling the
same table $e$. The retained entry $y$ was the larger entry before the
move. Thus $0<e-y<y<e$.

The arrivals are each of the form $(e,y)$ or $(y,e)$, possibly with
different retained entries. If their columns add to equal numbers,
the orientations must be opposite and the retained entries must agree.
With the same orientation one column is strictly greater at both
arrivals. With opposite orientations, equality says $e+y_1=e+y_2$.

Their joined slip is $(e+y,e+y)$, which cannot make another
smaller-to-sum move. Include the old table $(e,e)$ and the stock in each
column is $2e+y$. This is the stock at the meeting, after the caller
has made its addition. The addition itself changes the stock.

The Lean lemmas `positive_move_guest`, `balanced_guests` and
`balanced_join_quiet` establish these statements. `complete_conserves`
proves column conservation for both legal arrivals and every cut choice.
`complete_with_queue_conserves` also retains the columns of an arbitrary
waiting queue.

## Three ways to spend those columns

In the literal uncut continuation an unequal total leaves as one free
traveller. If the total agrees on both sides, it becomes one quiet table.
The uncut and unequal conservation theorems apply even without the
arrival hypotheses.

For opposite guests at table $e$, the Thirteen cut keeps table $e$ and
releases, in this order,

$$
(e-y,2y-e),\quad (y,e-y),\quad (y,e).
$$

The departures contribute $e+y$ on each side. Adding the old table gives
$2e+y$. On a legal arrival, $2y-e>0$. The additional requirement
$2y-e<e-y$ selects a left-heavy first departure. Equivalently $3y<2e$.
It is an extra condition on the cut. At $e=9$ and $y=6$, the guests
could have come from $(3,6)$ and $(6,3)$. The Thirteen release would
start with $(3,3)$, so the gate rejects it. The Python table rule then
uses the ordinary uncut continuation. The browser Thirteen road
explicitly rejects an out-of-scope cut.

The Glider cut makes table $e+y$ from the two guests and releases
$(y,e-y)$ and $(e-y,y)$ from the old table. The departures contribute
$e$ to both columns and the new table contributes $e+y$.
The arrival inequalities already guarantee both releases are positive
and unequal.

The Lean lemmas `thirteen_pieces_live`, `glider_pieces_live`,
`thirteen_gate_iff` and `thirteen_fallback` establish these legality
and gate properties. The pure functions `thirteenGate`,
`thirteenPieces` and `gliderPieces` are executable independently.

If the arrivals are instead both $(13,8)$, their joint columns are
$(26,16)$. Include the old table and a single traveller $(39,29)$ leaves,
giving the next word 68. All three rules share this unequal branch.

## Give the relief one more call

Keep the FIFO service rule and both opening travellers. Lean evaluates
the following trace.

| Cut | First four calls | Table just after | Free queue just after | Fifth word |
| --- | --- | ---: | --- | --- |
| Uncut | 8, 8, 13, 13 | 34 | empty | silence |
| Thirteen | 8, 8, 13, 13 | 13 | (5,3), (8,5), (8,13) | 8 |
| Glider | 8, 8, 13, 13 | 21 | (8,5), (5,8) | 13 |

All three continuations have columns $(34,34)$ and agree on the first
four utterances. The release rule sets the next table and free slips,
and the queue rule makes a specific caller speak first. Give the
Thirteen departures in the order $(8,13),(5,3),(8,5)$. The columns
still agree and the fifth word is now 21. Lean checks this comparison too.

A reader hearing the first four calls cannot distinguish these
continuations, even given the fact that the guests balanced. The fifth
call distinguishes the three named experiments, provided an actual
quiet queue is observable. A lost or interrupted call would require
a separate observation rule.

## Replay and scope

The [Lean module](../formal/Swirl/Meeting.lean) imports the common
slip definitions. Its executable `complete` handles the three meeting
continuations, and `call` and `trace` implement one table, one seated
guest and an ordered free queue. Every theorem and finite example is
checked by Lean's core without an admitted proof.

The existing [Python table](../swirl/tables.py) has a dictionary of
tables and uses the uncut rule or gated Thirteen cut. The
[Python Glider](../swirl/glider.py) and [browser Glider](../site/glider/flight.js)
use the Glider rule. The [browser Thirteen road](../site/thirteen/road.js)
has a multi-table and sweep apparatus. The Lean field here has a single
table. Multiple-table collisions, retirement of travellers, and distributed
appointments would require further rules.

Run from `formal` with `lake build Swirl.Meeting`. The finite examples
also check the three turned openings through word 68 and the gate
boundary at table 9. The existing Python opening comparison is in
[tests/test_glider.py](../tests/test_glider.py).
