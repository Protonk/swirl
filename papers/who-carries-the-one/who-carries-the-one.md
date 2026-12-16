# Who Carries the One?

**Abstract.** Two machines print normal decimals. Dido can add them as fast as they print. Change one rule about writing the answer and even the units digit can cost her a decision about halting.

> When may Dido write the digit to the left of the point?

Alice prints the positive integers congruent to 2 modulo 4 in increasing order. This time she writes them in decimal. At each knock she sends one digit. A second printer sends the amount needed to make nine. The bars below are for us.

~~~text
  0.2 | 6 | 10 | 14 | 18 | 22 | 26 | 30 | ...
  0.7 | 3 | 89 | 85 | 81 | 77 | 73 | 69 | ...
  -------------------------------------------
  0.9 | 9 | 99 | 99 | 99 | 99 | 99 | 99 | ...
~~~

Each input is normal. Alice prints about $X/4$ integers through $X$, enough for Copeland and Erdős. Complementing each digit permutes the words of every fixed length. Each input therefore has a unique decimal expansion. Together they have made a number with two.

After $N$ knocks the two truncations add to $1-10^{-N}$. Every such sum has units digit zero. In the limit $0.999\ldots=1$ exactly. Dido knows the rule. She can write $1.000\ldots$ before the first knock.

## Change one digit

At the ends of $10,30,50,\ldots$ the first printer sends zero. Give the second printer a program. At each such end run one more step. If that step first signals a halt, send eight in place of nine just this once. Count a halt on entry at the first check. Every digit is delivered after finite work.

Try a halt at the second check. It comes at position 14. Dido sees thirteen nines, an eight and then nines forever in the sum row. How much is she owed?

Give Dido the program too. Pay her for a decimal written from left to right, one digit at a time, with no erasures. Every digit must eventually appear. Would she sign if a tail of nines is allowed? Would she sign if it is forbidden?

<!-- page break -->

## Two orders

**Allow the nines.** Write the units digit zero and the point immediately. Add each pair as it arrives. Every column totals eight or nine. If the exception occurs at position $k$, the resulting value is
$$
\sum_{i=1}^{\infty}9\,10^{-i}-10^{-k}=1-10^{-k}.
$$
For $k=14$ the spelling ending in zeros has fourteen nines after the point. The spelling Dido delivered has an eight in the fourteenth place. Both settle the bill.

**Forbid the nines as a permanent tail.** If the program halts, the units digit is zero. Otherwise the sum is one and Dido must begin with one. A uniform writer could be run until it issued its first digit. That would decide halting. The obstruction holds even with the program in hand and no fixed deadline.

Cover the program and give her just the columns. On the all-nine run, every finite appointment at which she might issue one leaves a later check available for the eight. This second argument concerns what she sees. The first concerns what she can compute from a description.

## What was paid for?

Changing one digit affects at most $r$ starts of any word of length $r$. Even the limiting frequencies of words made of aligned **pairs** of digits are unchanged by the exception. A listener who keeps an address can still catch it.

For accuracy $10^{-N}$ the partial sum through column $N$ always suffices. The remaining columns contribute between zero and $10^{-N}$. For the canonical units digit, grant instead a known last check by which any halt must occur. Dido can now wait that long and settle the matter.

Cover the program again. Let Dido correct the units digit once, but make her write each fractional digit at its own knock in the spelling without permanent nines. At the first knock a halt at the first check and a program that runs forever give her the same pair, 2 and 7. For $0.9999$ she owes a nine. For $1.0000\ldots$ she owes a zero. Correcting the units digit won’t help.

## Sources

[Copeland and Erdős, *Note on Normal Numbers*, pp. 857–860](https://users.renyi.hu/~p_erdos/1946-01.pdf). The count eventually exceeds $X^{1-\epsilon}$ for every $\epsilon>0$. [The Address of a Zero](../the-address-of-a-zero/the-address-of-a-zero.md) gives the binary printer. Run `python3 -m swirl.carries` for the two decimal orders. The finite tests check every first signal through check 64 and silence through that bound.
