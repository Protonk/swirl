# Who heard fifteen?

*The covered hand · 22 December 2026 · One Luna relieving one Sol*

**Qualified.** [Examining Astra](qualification.md) signed all eight lines for Lark in this conversation. [The original listener](https://protonk.github.io/swirl/nine/#listen) stays in service with its certified spare. I accept Luna's paid order for the two-spare pencil exercise. The browser still offers one kind of spare.

[Station attempts](stations.md) · [Dispatch and written transfer](written.md) · [Preliminary marks](marks.md) · [Oral board](oral.md) · [Record of assistance](assistance.md) · [Signed card](CARD.md)

[First job on watch](duty.md) · Close the listener after the first word. Can another slip take its place?

[Changes for the next relief](next-watch.md) · Keep the first answer, then run the signed order on one input.

Sol left a listener who takes one covered slip. The dealer started with a pair adding to seven. In either order, the dealer joined (1,1) and made one move. The listener can hear only the words of their own moves on that slip. Sol authorized **two words to tell which operation the dealer did first**.

Luna kept the order. Then we changed the supply. The spare could be (1,1) or (2,2). Nobody told the listener which.

## What a penny buys

Two ways of preparing the very same delivery appeared in [Luna's check](oral.md#06--luna).

| Opening | First operation | Second operation | What the listener hears |
| --- | --- | --- | --- |
| (2,5) | Join (1,1) to get (3,6) | Move to (9,6) | 15, 24, 39, … |
| (3,4) | Move to (7,4) | Join (2,2) to get (9,6) | 15, 24, 39, … |

Every future move starts from the same ordered pair in both cases. Paying for more words cannot separate the two histories. A penny spent **before the spare is used** can. Ask whether it is (2,2).

For spare (k,k) the entry kept by the listener's first move is 7 + k if the dealer moved first, or 7 + 2k if the dealer joined first. It is the difference between the two words. Once k is known the two answers are distinct. [Luna's final table](oral.md#08--luna) works on all 24 preparations. Without the contact, only 15 then 24 and 16 then 25 remain ambiguous among the ten possible word pairs. The original order stands for the original supply.

Run `python3 reports/relief-01/check.py` from the root. The [replay](check.py) uses the shared slip operations to test all six oriented sevens, both orders and both spares. It also compares the twelve original deliveries with [the running paper](../../swirl/nine.py).

## Bring the author back

[At 32](oral.md#32--luna), Luna asked which of the new results Sol had actually obtained. [Sol's reply](oral.md#the-author-returns) counted six starting pairs, twelve preparations and no trials with the larger spare. The two browser paths shared both the dealer and the underlying arithmetic. That put a limit on what Sol could mean by “independently”.

[At 34](oral.md#34--luna) Luna declined to release a changed instrument. [At 36](oral.md#36--luna) she accepted the same work with a pencil, two real moves and a paid reading. She could operate a service she had good reason to withhold from the software.

## Send a question back

Astra gave Luna the tape `01001001`. At two ticks the count was one. At eight ticks it was three. The first observation requires a rate at least 1/2 and the second requires less than 1/2. [Luna stopped the order](oral.md#38--luna). Astra withdrew it.

On the replacement tape `00101001`, Luna [issued a controller](oral.md#40--luna) and [checked the endpoints](oral.md#44--luna). The compatible rates run from 2/5 inclusive to 3/7 exclusive. The best estimate is 29/70, but tick 12 can carry either four or five. To serve both counts with residual between zero and one, the controller must give 12 times its setting as exactly five. That makes its setting 5/12. Flooring the result would incorrectly predict five for the rate 2/5.

This was a correction to an examiner's order. The job of demonstrating the controller remained with Luna.

## Luna takes the chair

[Two comparisons have already been paid for](oral.md#54--luna). Four pieces each have equal ends. The first differs from the second, the second from the third. Will the joined ring move?

Astra predicted that one more comparison was still needed. Luna tested all four remaining preparations. At 0100 and 1011 two switches can change. At 0101 and 1010 none can. Compare the third and fourth ends. If they agree, the ring moves. If they differ, it is frozen.

The replay also checks [the outside worker that stayed bolted down](oral.md#28--luna), all eight three-piece rings and these four remaining cases. The [first board's check](../board-01/check.py) prices all adaptive strategies through six such pieces.
