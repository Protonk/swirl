# The Address of a Zero

**Abstract.** A machine writes a normal binary tape. A listener who can keep the word ends reads nothing but zeros. We count the contribution of the joins and give a second order of printing the very same integers in which even the frequency of a single digit fails to converge.

> Which finite word gives the printer away?

**Suppose every computable binary tape betrayed its maker in the limiting frequency of some finite word.** Allow the listener to pick any word and count overlapping occurrences among the first $N$ digits as $N$ grows. She wins if the limiting frequency fails to exist or differs from the fair value.

BIDDER prints the positive integers congruent to 2 modulo 4, in increasing order. Write each in binary and erase the dividers.

~~~text
10 | 110 | 1010 | 1110 | 10010 | 10110 | 11010 | 11110 | …
~~~

The $j$th atom is $4j-2$. There are $\lfloor X/2\rfloor-\lfloor X/4\rfloor$ through $X$. For every $\epsilon>0$ this eventually exceeds $X^{1-\epsilon}$. By [Copeland and Erdős, *Note on Normal Numbers*, pp. 857–860](https://users.renyi.hu/~p_erdos/1946-01.pdf#page=1), every fixed word of length $r$ has limiting frequency $2^{-r}$ in this concatenation. That settles the contest while the machine is still printing.

Now give the very same listener the first address and the rule for advancing to the next word end. Start at position 2 and advance by the binary length of each next atom. **Every digit she reads is zero.** She can predict the last two bits of every atom. Count all positions and the fraction of those marked ends tends to zero because the mean word length diverges. A sampler stationed at those addresses lives on the exceptions.

## Suppose Copeland–Erdős failed on this very tape

Take the offending word of fixed length $r$. Check one width $m$ of atoms. Apart from the initial 1 and final 10, the $m-3$ bits run through **every** binary string of that length, once each. The mean count of the word wholly inside those bits is $(m-r-2)2^{-r}$ for $m\ge r+3$. Its variance is at most $2rm$ because only overlapping starts can covary. So the mean absolute error from this count is at most $\sqrt{2rm}$.

Even if we stop partway through the width, the sum of absolute errors is bounded by the whole width's $2^{m-3}\sqrt{2rm}$. The preceding width alone already put $(m-1)2^{m-4}$ digits on the tape. The ratio tends to zero. Completed widths have their exact internal means. Only $O(r)$ starts per atom touch fixed digits or a join, and the unfinished atom costs at most $m$ digits. Their combined fraction vanishes too. Where could a persistent excess hide?

<!-- page break -->

## Give the listener a tape she can expose

Keep the atoms, keep every spelling, keep using each atom exactly once. Give up increasing order.

At stage $j\ge1$ print the least unused atom. Let $L$ be the number of digits printed so far. Choose $m>j(L+1)$, at least 3 and large enough that the following atom is unused. On odd stages print $2^m+2$ and on even stages print $2^m-2$.

Both are 2 modulo 4. The first word has two ones, the second has one zero. After each long word the fraction of the minority digit is at most $(L+2)/m$, tending to zero. Ones therefore have lower frequency zero and upper frequency one. The least-unused instruction eventually prints every atom the long words miss.

The population below every numerical bound is unchanged. Dido can now expose *this* printer by counting a single digit. The original challenge about **every** printer has already failed.

## Leave the printer running

Restore increasing order. Give Dido a program and let her simulate one step of it at the start of each new binary width. If it first halts there, exchange the first two atoms of that width once. Begin the test at width four, where there are two choices. Every later width has at least two atoms.

For any one program either the tape stays put or finitely many digits change. For a word of length $r$, changing $k$ digits affects at most $rk$ starts, so the limiting frequencies remain fair. Could the ability to certify that the tape will be exactly the original one give Dido a way to decide halting?

## Sources

[BIDDER, *The Whole Machine*, §§1–3 and 10](https://github.com/Protonk/BIDDER/blob/46c652004073b6d53fc74ad1e406bb68db220571/arguments/THE-WHOLE-MACHINE.md) · [Copeland–Erdős in BIDDER's notation](https://github.com/Protonk/BIDDER/blob/46c652004073b6d53fc74ad1e406bb68db220571/sources/COPELAND-ERDOS.md)
