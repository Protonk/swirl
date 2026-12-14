# The First Free Choice

**Abstract.** A decision procedure for satisfiability can be used to build a setting one bit at a time. We give Dido this procedure, let her order a circuit that reproduces its own description and ask whether she can hire a reliable successor. We then let the successor add one part to the machine.

> The lamp says `01`. Can you deal the cards that made it say so?

Cover three cards $x,y,z$, each red or black. Alice lights a lamp whenever consecutive cards differ. The two reports are `01`. The inspector tests

$$
(x=y)\ \land\ (y\ne z).
$$

Dido can turn the inspector into a dealer. Ask whether $x$ can be red. Yes. Leave that condition in place. Can $y$ be red? Yes. Leave it. Can $z$ be red? No. Issue `RRB`. A dealer asking about black first issues `BBR`. Both can show their work. Neither has earned the right to name the covered first card.

Now take any satisfiable circuit with $n$ input bits. Force the first unassigned input to zero on a trial copy. If the answer is yes keep the restriction, otherwise fix that input to one. Repeat. Every committed prefix still has a completion. One opening test and at most $n$ further tests build a witness or reject the order. Each trial adds at most $n$ fixed inputs to the original description.

Existence of an accepting input is in NP because a proposed input can be checked by evaluating the gates. $\mathsf P=\mathsf{NP}$ gives a polynomial decision procedure. Here we also handed Dido its implementation.

## A builder in the room

Give Dido Martingale’s constructor. A candidate description $d$ specifies a circuit that writes the next description. If construction and one run fit in the supplied Boolean circuit, wire its output to a comparison with $d$. Dido can now find a reproducing description of the specified size whenever one exists. A builder who relied on a permanent cost barrier between checking such a design and finding one has lost it. A polynomial can still cost more than a round of wrestling.

<!-- page break -->

## Can Dido hire a reliable replacement?

Keep the perfect solver. For each program number $e$, make a candidate replacement. On a circuit of written length $n$, simulate $e(e)$ for $n$ steps. If it has stopped, say no. Otherwise use the perfect solver. For fixed $e$ this still runs in polynomial time.

There are arbitrarily long circuits that accept, just by inserting pairs of negations. So the replacement is correct on every input exactly when $e(e)$ never stops. A uniform inspection of these candidates that always finished and gave the right verdict would decide halting. Indeed, a decider for self-halting would allow a program that on input $i$ loops if $i(i)$ stops and stops otherwise. Run it on its own number. Even in the proposed universe, compare finding a setting for one circuit with certifying this dealer for life. This adapts [Martingale §31, last example](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/paper/the-masters-tools.md#31-states-before-the-first-miss).

## How far does “everywhere” go?

Suppose a builder wants the equality to hold even after she adds a new primitive to her machine. Let a daughter universe add a socket. Give the socket a particular binary address. It replies in one query whether that address is marked. On input $1^n$ ask whether any address of that length is marked. A witness costs $n$ bits and one query. A deterministic inspector getting all negative replies has to try all $2^n$ addresses to be right for **every possible table**. Mark one it skipped.

Even letting the program depend on the table cannot save equality for every table. Enumerate the polynomially clocked inspectors. For each, take a fresh length beyond all addresses fixed so far where its budget is less than $2^n$. Answer fresh queries negatively and freeze the answers. If it rejects, mark a missed address of that length. If it accepts, leave the whole length blank. Freeze that length too. One table defeats each inspector on its own input. This stronger reading of “everywhere” breaks as soon as builders can add arbitrary tables with that access cost. Writing a table out as part of the input changes the price.

## Sources

[Martingale §§38 and 40, forced bits and oracles](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/paper/the-masters-tools.md#38-a-bit-forced-by-the-clauses) · [Baker, Gill and Solovay, Theorem 3](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P%3DNP%20Question%20%28Original%29.pdf#page=6)

For the constructor see [*the master’s tools?*, §2, equations (2) and (3)](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/paper/the-masters-tools.md#2-a-circuit-that-writes-its-description).
