# Routes between addresses

Prediction before checking. The three Thirteen releases have exactly the
routes drawn by In Passing when the gate is open. A same-side meeting
leaves words between successive Fibonacci numbers, so it cannot reach
another table at an even Fibonacci index. The clock and dispatch order
require separate rules.

Let address $i$ have $e=F_{6+2i}$ and retained entry $y=F_{5+2i}$.
The opening is $(e,y)=(8,5)$, so $y<e<2y$ and $3y<2e$.
The next address has $(e',y')=(2e+y,e+y)$. The first two inequalities
persist and $3y'<2e'$ follows from $y<e$. Lean's `gate_step` proves
preservation of both arrival inequalities and the gate.

At an opposite meeting the three ordered Thirteen departures follow
these routes.

| Release | After first move | After second move |
| --- | --- | --- |
| $(e-y,2y-e)$ | $(e-y,y)$, word $y$ | $(e,y)$, word $e$ |
| $(y,e-y)$ | $(y,e)$, word $e$ | |
| $(y,e)$ | $(e+y,e)$, word $e+y$ | $(e+y,2e+y)$, word $2e+y$ |

The gate makes the first release left-heavy before it calls $y$.
The word $y$ is at the odd Fibonacci index just before $e$, and $e+y$
is the odd index just after $e$. Neither is an address in this installation.
The first two travellers therefore return to address $i$ from opposite
sides, and the third arrives at $i+1$ on the right. The two moves of a
loose arrival at an absent table are identical to the third route, or
its reflection. These are `first_route`, `second_route`,
`loose_right` and `loose_left` in Lean.

## The same-side exit

Two left-heavy guests and the old table produce $(3e,e+2y)$.
The right-heavy case reflects it. The first replacement word is
$4e+2y$ and the second is $7e+2y$. Since a positive unequal pair
replaces its smaller entry by the sum, each subsequent word is the
sum of its preceding two words. The successive Fibonacci numbers
from three indices beyond $e$ are $3e+2y,5e+3y,8e+5y$.
Direct subtraction shows

$$
3e+2y<4e+2y<5e+3y<7e+2y<8e+5y.
$$

Strict inequality is preserved when two positive consecutive terms
are added. Hence each later word lies strictly between two successive
Fibonacci numbers. No later word equals even an intervening odd
Fibonacci number, let alone an installed address. The Lean recurrence
`advance_between` proves this interval preservation for all natural
indices, and `spent_bounds` instantiates it. `spent_first_moves`
checks the first two replacements starting from the actual joined slip.
The executable `nthWord` follows the move kernel and returns word zero
at the next actual call, or no word from a quiet slip.
`nthWord_advance` proves by induction that a positive unequal slip in
either orientation has every word of the recurrence. The first two
words of a sorted slip $(a,b)$, with $0<a<b$, are $a+b$ and $a+2b$.
A move produces the opposite orientation of $(b,a+b)$, giving the
induction step. `spent_actual_bounds` combines this identity with the
strict interval bounds for every actual call of either retired
orientation.

## The compressed clock

The browser computes its destinations once with the
[generated moves](../site/slips.js) at table 8, retaining 5.
The next table is 21, retaining 13. The proof in
[Passage](../formal/Swirl/Passage.lean) explains why the address
offsets and sides still work as the entries grow. An independent
[browser check](../tests/passing.cjs) uses the full integers at
indices 0 through 1,100. It compares both orientations and all four
outcomes with the actual dispatches, in order.

The [renderer’s road](../site/passage.js) retains just the address,
larger side, state of the table and traffic appointments. It can compress
the verified routes across intervening non-address words because
nothing on the installed road can intercept them. It retires the
same-side exits because their subsequent words cannot be addresses.

This arithmetic licenses the compressed destinations and directions.
It does not choose when an arrival will occur. The model additionally
grants its prepared seating stream, the timing stream with its
independent cursor, the earliest-date priority queue and its tie-break
by dispatch order, the delay and lead for each compressed route, and the
way a traveller's lane is carried on a pass. A different table set,
intervening contact, timing convention or queue tie-break would need
another argument. In particular, two routes ending at the same table
do not have a forced order of arrival.

The [Python check](../tests/test_passing.py) replays the original
integer slips with these appointments and compares the date, address,
side and action digest through 1,200 seconds. The Lean module proves
the arithmetic route and bounds separately from that finite clock
comparison. Build it from `formal` with `lake build Swirl.Passage`.
