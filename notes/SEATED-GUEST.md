# Who may sit down

**Prediction, entered before running the formal checks.** A guest whose
last word was the table's address $e$ must have one entry $e$ and retained
entry $y$ satisfying $0<e-y<y<e$. I predict these inequalities are
sufficient as well as necessary. A positive free slip can have an
arbitrary ratio and can even have equal entries. It need not be the
result of a move. I predict $(5,1)$ can move but cannot already be seated
at table 5, and $(4,4)$ is a quiet free slip.

For the next reader, I also predict a Thirteen cut at table 10 with
retained entry 7 will be refused, even though all three hypothetical
departures $(3,4),(7,3),(7,10)$ are live. The gate chooses more than
whether the departing slips can move. I will examine the rule and run
this case separately.

## The address and the last move

The [slip module](../formal/Swirl/Slip.lean) builds with Lean 4.33.1,
core and Std. Its theorem `guestAt_iff_positive_move` states that a
pair is a guest at table $e$ exactly when some positive slip with sum
$e$ moves to it. The predecessor of $(e,y)$ must have been $(e-y,y)$,
and that of $(y,e)$ must have been $(y,e-y)$. In either orientation the
entry replaced by $e$ was positive and strictly smaller than $y$.
This gives $y<e<2y$.

Conversely, these inequalities imply $0<e-y<y$. Both reconstructed
predecessors above therefore make proper positive moves with word $e$.
Each reaches its stated guest, keeping the two places in order. The
kernel proof supplies an explicit predecessor for either orientation.

The shared theorem `guestAt_iff_address_admissible` proves that
`GuestAt e s` is equivalent to the conjunction of $\max(s)=e$ and
`admissible e (min s.1 s.2) = true`. This is Freehand's saved-seat
check. The retained-entry inequality alone does not identify the
table. For example, $(6,4)$ is a legal guest at 6, but must be refused
at 5, even though 4 passes the arithmetic inequality for 5.

A positive free slip makes a move exactly when its entries differ.
This is the theorem `live_iff_positive_movable`. Freehand's moving
queue therefore accepts positive unequal entries without the seating
ratio. Its hash reader refuses an equal pair in the moving queue.
Mathematically $(4,4)$ is a positive slip at rest, as the kernel
checks, and cannot have been a seated guest from a positive move.

I tested the [hash reader](../site/freehand/field.js), which checks the
address separately, with these fragments.

| Fragment | Result |
| --- | --- |
| `#1//5.1.500/6,1` | Free $(5,1)$ accepted |
| `#1/5.500.5.1//6,1` | Seat rejected |
| `#1/5.500.5.3//6,1` | Seat accepted |
| `#1/5.500.6.4//6,1` | Seat rejected |
| `#1/4.500.4.4//6,1` | Seat rejected |
| `#1//4.4.500/6,1` | Free moving queue rejected |

## What the Thirteen gate buys

I checked the prediction at table 10. Incoming slips $(3,7)$ and $(7,3)$
both call 10 and produce opposite legal guests $(10,7)$ and $(7,10)$.
The Lean replay, Python and the JS modules all give the hypothetical
Thirteen pieces $(3,4),(7,3),(7,10)$ and a false gate. All three pieces
are positive and unequal. The released columns would sum to $(17,17)$
and the old table would contribute $(10,10)$, conserving the meeting's
$(27,27)$ stock.

The gated Python table rule and the Lean Thirteen continuation leave
an uncut table at 27 with no free traveller. The browser Thirteen road
throws `Outside the cut rule.` and leaves the first guest seated.
This narrower domain is documented in
[Three decisions at thirteen](MEETING-RULES.md). The Glider cut makes
table 17 and releases $(7,3),(3,7)$ in Lean and both runtimes.

The strict gate enforces the return of the first release to the old
table. Write $x=e-y$ and $z=2y-e$ after a legal opposite meeting. Then
$x+z=y$, and the three releases are $(x,z),(y,x),(y,e)$.

- If $x>z$, the first piece calls $y$ and becomes $(x,y)$. It then calls
  $x+y=e$ and becomes $(e,y)$. The second release has meanwhile
  seated itself at $e$ as $(y,e)$. The two guests complete another
  meeting.
- If $x=z$, the first release is quiet.
- If $x<z$, the first release calls $y$ and becomes $(y,z)$. Its next
  call is $y+z=3y-e>e$. It passes the table, and all its future calls
  increase. The second release has seated itself at $e$, but neither
  of the other two travellers will return to $e$.

The [return theorem](../formal/Swirl/Return.lean),
`thirteen_first_second_word`, proves the arithmetic for a moving
first piece. Its second word is $e$ exactly when the gate is open.
With the gate closed, the second word exceeds $e$. The theorem
concerns the slip alone. The conclusion about a complete next
meeting assumes a single available table at $e$, FIFO service of the
three releases with no other waiting travellers, and no interruption
or manipulation of the pieces. Under those assumptions the gate
selects a repeatable meeting, beyond conservation and liveness.

I tried the hypothetical release directly, using the usual Python
arrival rule on its departures. In the allowed example $(e,y)=(13,8)$
the fourth word restores the table. In the extra case $(10,7)$ it
misses the table.

| Release | Four calls | Field after call four |
| --- | --- | --- |
| $(13,8)$ | 8, 13, 21, 13 | Empty table 13, free $(21,13),(5,3),(8,5),(8,13)$ |
| $(10,7)$, hypothetical | 7, 10, 17, 11 | Table 10 holds $(7,10)$, free $(17,10),(7,11)$ |

For the next trial let a player propose an alternative cut for
$(10,7)$ with the same two columns and a return of two travellers to
table 10. Check the four-call cycle as well as the liveness of the
departures.

## Replay

Run `lake build` and `lake build Swirl.Return` from `formal`.
The finite replay generated by `lake env lean --run Replay.lean`
includes these lines.

```json
["cuts",10,7,true,false,[[3,4],[7,3],[7,10]],[[7,3],[3,7]]]
["meet",10,[10,7],[7,3],[[27,null,[]],[27,null,[]],[17,null,[[7,3],[3,7]]]]]
```

Run this from the repository root to reproduce the two releases and
their first four calls with [Python's table rule](../swirl/tables.py).

```python
from collections import deque
from swirl import slips, tables

for e, y in [(10, 7), (13, 8)]:
    field = {e: None}
    free = deque(slips.thirteenPieces(e, y))
    print("gate", slips.thirteenGate(e, y), "pieces", list(free))
    for _ in range(4):
        s = free.popleft()
        free.extend(tables.arrive(s, field, split=True))
        print(sum(s), field, list(free))
```

The standard `formal/check.py` compares the executable cut functions
and the runtime meeting branches. For the extra browser cases run
this JS with Node from the repository root.

```js
const rules = require('./site/slips.js');
const Thirteen = require('./site/thirteen/road.js');
const Flight = require('./site/glider/flight.js');
const Paper = require('./site/freehand/field.js');

const tables = new Map([[10, null]]);
console.log(rules.admissible(10, 7), rules.thirteenGate(10, 7),
            rules.thirteenPieces(10, 7));
console.log(Thirteen.arrive(tables, [3, 7]), [...tables]);
try { console.log(Thirteen.arrive(tables, [7, 3])); }
catch (error) { console.log(error.message, [...tables]); }
console.log(Flight.move({table: 10n, seated: [10n, 7n],
                         queue: [[7n, 3n]]}));
for (const fragment of ['#1//5.1.500/6,1', '#1/5.500.5.1//6,1',
                        '#1/5.500.5.3//6,1', '#1/5.500.6.4//6,1',
                        '#1/4.500.4.4//6,1', '#1//4.4.500/6,1']) {
    try { console.log(fragment, Paper.unpack(fragment)); }
    catch (error) { console.log(fragment, error.message); }
}
```
