# May I Spend the Penny?

**Abstract.** Alice checks exactly one of every two moves of Eve’s multiplication walk. Every check can be scheduled by a finite calculation. Even with this restriction no algorithm can decide from the schedule program whether the checks force the logarithmic ruler. A single discarded bit can change both a later appointment and the force of the whole record.

> Who tells Dido that she has kept everything the next reader could need?

Dido wants to use a penny in her next machine. Her listener gets only a slip. Both last faces $p=0,1$ are possible on the same slip. Dido can copy the face onto it for one extra bit. Would it ever be missed?

Install a contact $w=pz$. Let the next reader bring a word $q$. A public circuit supplies $z(q)$. The reader is owed the bit that $w$ would have shown. Dido can omit $p$ precisely when **no** allowed word lights $z$. Give her a finite circuit with the question bits as inputs. Under $\mathsf P=\mathsf{NP}$ she can settle the whole matter in polynomial time and hand you an offending word if there is one.

Now allow a question of any finite length. Keep the machine that reads it fixed.

## One check in every pair

Eve starts at $x_0=1$. Multiply by $3/2$ on each move, halving the result if it reaches 2. Number moves by their departures, starting at zero. In pair $j=0,1,\ldots$ Alice checks **one** move, either $2j$ or $2j+1$. On the chosen move she compares the advance of a fixed rooted nondecreasing ruler, counting a halving as a turn, with the ruler's own first piece.

Dido keeps an ordinary program number $e$. The next reader can ask which move Alice checks in pair $j$ by presenting $j+1$ tally marks. Work it out before the pair starts.

1. Run $e(e)$ for at most $j+1$ steps. Compute $x_{2j}$ by rational arithmetic from the public start.
2. Set $z=1$ if the run has stopped **and** $x_{2j}<4/3$. Otherwise set $z=0$.
3. Check move $2j+w$, where $w=pz$.

Try a program that stops on step three. Give the listener just the total checks at the end of each pair, keeping the choice of move covered.

~~~text
pair                   0  1  2  3  4  5  6  7  8  9
move with penny 0      0  2  4  6  8 10 12 14 16 18
move with penny 1      0  2  5  6  8 10 13 15 17 18
checks so far, either  1  2  3  4  5  6  7  8  9 10
~~~

Successive checked move numbers differ by at most three. Both listeners could have receipts for a million checks. **Could just one of the schedules force the logarithm?**

<!-- page break -->

## What the receipts buy

Landfall's [recognition theorem](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/formal/Arithmetic/Recognition/DenseStarts.lean#L337-L342) says that every ruler passing all the comparisons must agree with the logarithm exactly when the checked departures are dense in $[1,2)$. These are the [rules of the checking game](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/formal/Arithmetic/Recognition/OrderedHops.lean#L14-L22).

With $p=0$ all the even departures are checked. Their logarithms modulo one advance by $2\log_2(3/2)$, irrational since no positive power of 3 is a power of 2. Every tail is dense. See [*There and Back Again*, §10.4](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md#L472-L474).

With $p=1$ the same is true if the program runs forever. If it stops, every subsequent pair whose first departure lies in $[1,4/3)$ switches to the second. That departure is $3x_{2j}/2\in[3/2,2)$. Only finitely many checked departures remain in the first interval. An open subinterval misses them all. A wrong ruler can pass forever.

So a halt changes both the answer to some finite reader's question and what the entire schedule can establish. With the penny covered and the program known, the same count receipts suffice to name every chosen move exactly when $e(e)$ never stops.

Any one question has a finite computation. Any written bound on the number of pairs lets us check both faces through that bound. A procedure that always finished and correctly told Dido **whether she could ever need the penny** would decide self-halting. An alleged decider would let a program on input $i$ do the opposite of its verdict about $i(i)$. Give that program its own number. Even a computable deadline by which the first disagreement must have appeared, if there is one, would do it.

Try a cheaper instrument. Feed it the schedule program with $p=1$. Let it ring once if the schedule forces the logarithm and run silently forever otherwise. It would ring for nonhalting. Run it alongside $e(e)$ and the first to finish decides halting.

What about an alarm for failure? Exchange “has stopped” and “has not stopped” in step 2. Now a halt restores the dense even tail. Running forever misses the interval forever. A reliable alarm for every failure would again ring for nonhalting. Both versions still pay for one check in every pair.

The unbounded computation came in with the program on the slip. Eve still takes the same walk. Grant Dido as much computing power as the equality of P and NP would give her. There is still no uniform signal to release the penny.

## Sources

[Landfall, *There and Back Again*, §§10.1–10.4](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md#L412-L474). The recognition theorem is formalized there. The schedule reduction here is a paper argument.

Run `python3 counterfactuals.py` in Swirl for the two schedules. [The finite check](https://github.com/Protonk/swirl/blob/88ea8c25e718c9436658816e2f97a76601b6387a/test_counterfactuals.py#L69-L86) tries both faces for every first halt through 64 pairs, including silence through the bound.
