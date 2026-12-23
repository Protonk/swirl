# Can we spend fifty-five twice?

I predicted that the four slips in the [appointment](../appointment/README.md) would pay for at most one use of (55,55). Give a receiver every call and every slip left over. Can they count how many tables we used?

Run `python3 notes/fifty-five/replay.py` from the root. The [replay](replay.py) consults the appointment game's available actions at each join and move. It counts a use when the table is an **input**. Making a table leaves it available.

| Opening | Joins before each call | Calls | Slips left | Uses |
|---|---|---|---|---|
| A P E Q | (A + P) + Q | 195 | (110,195), E | 1 |
| A P E Q | A + (P + Q) | 195 | (110,195), E | 0 |
| A P E Q A P | (A + P) + Q, (A + P) + E | 195, 195 | (110,195), (195,110) | 2 |
| A P E Q A P | (A + P) + Q, (A + E) + P | 195, 195 | (110,195), (195,110) | 1 |
| A P E Q A P | A + (P + Q), (A + E) + P | 195, 195 | (110,195), (195,110) | 0 |

A = (21,34), P = (34,21), E = (30,55), Q = (55,30). The two occurrences of A in the longer opening are separate originals. The same goes for P. Each join replaces both operands. There is no replenishment.

The [Lean argument](../../formal/Swirl/Spend.lean) puts a ceiling on uses in every finite history, even with the choice of joins widened. The five replays use the narrower game where **any two held slips** may join and a table needs a matching guest. Reimpose the game's additional guard on pairs and it refuses A + E. That costs us the last displayed route. Would it give a receiver enough to decide the count?

[Checks on the five deliveries](../../tests/test_fifty_five.py) · [Where a receipt can return twice](../two-hands/live.md)
