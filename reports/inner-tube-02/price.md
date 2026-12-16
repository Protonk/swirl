# How much ink is one correction?

[06](replies/06.md#repair), [07](replies/07.md#repair), [09](replies/09.md#repair) and [19](replies/19.md#repair) ask for a price. Try their question with the first two checks. Suppose a change, if it comes at all, must come by knock 14. The printer charges for each digit you change. Can you guarantee a bill of seven?

## Rules for this turn

Use the [two printers](../../papers/who-carries-the-one/who-carries-the-one.md). Dido gets the columns only. Write the units at time zero. At knock k see column k **before** writing fractional digit k. Once at most, Dido may change any of the digits already on the page in one operation. Each earlier digit whose value changes costs one, including the units. Writing a new digit is free. The provisional figures can be any digits. Each place must finish with the correct digit of the spelling without a permanent tail of nines. No bell announcing that the page is final.

## Without a last check

Imagine silence. If Dido ever spends her correction, there will still be a possible later signal. On silence the earlier digits must now stay at 1 followed by zeros. A later signal would require them all to be different. So Dido can never spend the correction on silence. Every digit she writes on that run has to be final from the start.

A first signal at knock k catches her with the same k figures as on silence, the unit and k − 1 zeros. The correct answer is $1-10^{-k}$. All k earlier figures must change. Replace them with 0 and k − 1 nines, write the kth nine at its knock, then write zeros. **The exact cost is k.** There is no finite uniform budget. The silent run costs nothing.

## Announce the last possible column K

Take two runs, one silent and one with its only signal at K. Immediately before that knock the page is identical in both runs. The required final pages disagree at every one of those K positions. Count the changes still needed across the two runs. They total at least K, so at least one run costs at least $\lceil K/2\rceil$.

Give the first $\lfloor K/2\rfloor$ places to the last-minute halt. Write zero for the unit, then nines in the remaining places of this allotment. Give all the other disputed places to silence by writing zeros. On a signal, bring the earlier figures into agreement with the halt, write a nine and continue with zeros. A signal before the last check sees only a prefix of those guesses. If K arrives in silence, correct the earlier figures to the silent answer and continue with zeros. Neither bill exceeds $\lceil K/2\rceil$.

For K = 14, the first seven disputed places are the unit and six fractional digits. Here is the page just before the deciding knock in each run.

| Signal | Provisional page | Page through the deciding knock | Earlier figures changed |
| --- | --- | --- | ---: |
| At knock 4 | `0.999` | `0.9999` | 0 |
| At knock 14 | `0.9999990000000` | `0.99999999999999` | 7 |
| None by 14 | `0.9999990000000` | `1.00000000000000` | 7 |

Dido can use the promise before she reaches the deadline. It changes what she should write at time zero.

Run `python3 -m swirl.carries` for both bills. [Dido](../../swirl/dido.py) receives the columns and the promise. [The experiment](../../swirl/carries.py) keeps the signal and counts edits. [The finite check](../../tests/test_carries.py) tries each of the first 16 checks as the last one, with each earlier or equal signal and silence. The argument above covers arbitrary K at an eligible column.

[12](replies/12.md#repair) offers the next turn. Make Dido book the appointment for a correction before seeing any columns. Can the price stay the same?
