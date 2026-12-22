# What must happen at a table?

Take the two slips (5,3) and (3,5) to table 13. All three machines call
8, 8, 13, 13. Now [ask for one more call](../notes/MEETING-RULES.md).
The arithmetic determines the stock at the meeting. The way the table
spends it can leave silence, 8 or 13. Changing just the order of the
three departures can give 21.

| Question | What Lean establishes | What the experiment supplies |
| --- | --- | --- |
| [Who can sit?](Swirl/Slip.lean) | A positive move can seat exactly the pairs with high entry equal to the address and low entry strictly between half the address and the address. | The starting paper. A free traveller need never have sat anywhere. |
| [What can leave?](Swirl/Meeting.lean) | Balanced arrivals are oppositely oriented with equal retained entries. All three completions conserve both columns **after** the caller moves, including a waiting queue. | The cut, its domain, and who goes first. A move itself increases stock. |
| [What can be remembered?](Swirl/Contact.lean) | An exact midpoint and clock test, and how a single bit changes on a sequence of visits. Missing a visit cannot set the bit. | Which encounters reach the receiver, the ruler, its phase, and the use of the bit. |

From this directory run `lake build` and `lake env lean Audit.lean`.
The pinned Lean toolchain needs only its standard library. The audit
checks the transitive axiom dependencies of definitions and theorems in
the imported `Swirl` namespace. It allows `propext`, `Quot.sound` and
`Classical.choice`. The examples use kernel reduction.

This library begins with the smaller-to-sum games. Other arithmetic in
the repository includes the [one-bit bell](../welcome/one-bit/Bell.lean)
and the [lens](../growth/lens/Focus.lean). Neither follows from a slip move.
