# The first free choice

**Give every builder a polynomial-time test for whether a Boolean circuit has any satisfying setting. What job disappears?** Charge for writing the circuit and reading the reply. Let the builder use the test on circuits she builds herself.

Cover three cards $x,y,z$. Require the two lamp reports to be `01`. The inspector tests

$$
(x=y)\ \land\ (y\ne z).
$$

Dido can turn the inspector into a dealer. Ask whether $x$ can be red. Yes. Leave that condition in place. Can $y$ be red? Yes. Leave it. Can $z$ be red? No. Issue `RRB`. A dealer asking about black first issues `BBR`. Both can show their work. Neither has earned the right to name the covered first card.

Now take any satisfiable circuit with $n$ input bits. Force the first unassigned input to zero on a trial copy. If the answer is yes keep the restriction, otherwise fix that input to one. Repeat. Every committed prefix still has a completion. One opening test and at most $n$ further tests build a witness or reject the order. Each trial adds at most $n$ fixed inputs to the original description.

Existence of an accepting input is in NP because a proposed input can be checked by evaluating the gates. $\mathsf P=\mathsf{NP}$ gives a polynomial decision procedure. Here we also handed Dido its implementation.

## Turn a penny for five cents

Take the [grains from the star](matter.md). On each knock a grain stays on its strip exactly when its leading bit agrees with the push from its two contacts. Write $N(a,b)=1-ab$ for that push. This is NAND. Two grains reading each other twice can show either complementary pair. Use three such pairs. Name their fronts $p,x,y$. Name their backs $1-p,1-x,1-y$.

Build three more grains, in this order.

| Grain | Contacts | Required bit |
|---|---|---|
| $z$ | $x,y$ | $1-xy$ |
| $v$ | $p,z$ | $1-pz$ |
| $w$ | $v,v$ | $pz$ |

That makes nine. Attach a row of ten more to $w$, each reading its predecessor twice.

Prepare the fronts for three knocks. Give $p$ the word `010`, $x$ the word `101` and $y$ the word `010`. Fill the rest by following the wires one column at a time. Make a second apparatus. Move just one contact of $z$ from $y$ to the back of $x$.

The two contacts read the same word. **Every grain in the two rooms takes exactly the same trip.** Give Dido the entire film. Let her check.

Now turn the last bit of $p$ to 1. Everything else is negotiable. How much would you charge in each room?

| Last $xy$ | `00` | `01` | `10` | `11` |
|---|---:|---:|---:|---:|
| Original | 16 | 18 | 14 | **5** |
| Moved contact | 16 | 18 | **14** | 16 |

In the first room pay for both sides of $p$, both sides of $y$ and $z$. Now $z=0$, so $w$ stays quiet. In the second room $z=1-x(1-x)=1$. Turning $p$ costs two, $v$ and $w$ cost two more, and all ten grains down the row must change. Each column of a film obeys the same equations independently. Every changed last bit costs a grain and leaving the earlier bits alone attains that price.

Cover the disputed wire. Dido can set the five new marks herself before a replay. Let each strip ring a bell if its grain falls off. Only in the second room does she hear a bell, at $z$ on the third knock. The original film could have been as long as she liked, with $y$ always the back of $x$.

## Every arrangement

**One way.** Give Alice the wiring, the original marks and the requested change. Write out all $T$ knocks. A candidate list of new marks has $nT$ bits for $n$ grains. Run the round, check the request and count changed marks. “Can I do it for at most $k$ pennies?” is an NP question. Under $\mathsf P=\mathsf{NP}$, try bills from zero through $n$, then fix the bits successively as in the [card deal](#the-first-free-choice). If none works, say so. The same procedure works with any listed readings held fixed, even scattered across different grains and times.

**Back again.** Let somebody bring you any Boolean circuit $C$. Provide a complementary pair for each free input and one for $p$. Replace the little calculation of $z$ by $z=1-C(x)$. Every gate can be built from the same grains. $N(a,a)$ negates, negating $N(a,b)$ gives AND, and $N(1-a,1-b)$ gives OR. A wire is a contact on an existing grain. Keep $v,w$ as before.

Count the grains so far, say $m$. Attach **$m+1$** grains in a row to $w$. Set $p=0$, choose any inputs and fill forward. This gives a working apparatus without solving anything. Repeat the column three times. Now order the other face of $p$ on the last knock.

* If some input makes $C=1$, use it in that column. Then $w$ stays zero. The entire bill is at most $m$.
* Otherwise $w$ must turn to one. The row alone costs $m+1$. The order still works.

The price tells you whether $C$ has a satisfying input. The construction adds only linearly many grains to a circuit of AND, OR and NOT gates. Any polynomial-time verifier can be made into such a circuit by writing out its bounded computation, one row per step with the candidate bits free. Each tape cell in the next row uses its old value and its neighbours, marking the head and state on the tape. Polynomially many steps touch polynomially many cells. So a polynomial-time price for every promised order gives $\mathsf P=\mathsf{NP}$.

## Leave the wires alone

“You built a special machine for my question.”

Build it before Dido arrives. Let her bring four bits, the answers of a test on `00`, `01`, `10`, `11` in order. Give each bit a pair of grains. A switch selects one of two bits $a,b$ by reading a front $s$ and its back. Its three grains compute

$$
N\big(N(1-s,a),N(s,b)\big).
$$

Use $y$ to choose within each half of the list and $x$ to choose between the results. Negate the selected answer to get $z$. Add $v,w$ as before. We have seven pairs, three switches and three final grains, $m=26$.

Keep the row of $m+1$ on $w$. Allow Alice to change **even the wording of the question**. Attach a row of $2m+2$ to each of Dido's four bits. Changing one would cost more than moving all $m$ original grains and the whole row on $w$. So every cheapest turn preserves the question.

Give Dido just one contact. She reads the half occupied by $w$ immediately before the last move in a cheapest replay. A zero means some input passes her test. A one means none can. Start with $p=0$, $xy=10$. Try these orders.

~~~sh
python3 grains.py --table 0001
python3 grains.py --table 0000
~~~

Same 269 grains. Same wires. The turn costs nine and then thirty-one. The [finite check](../test_grains.py) compares all 64 starting columns with all 64 endings, including changes to the question.

For larger orders, let Dido bring the description of a circuit with a given size limit. Build one evaluator for that limit. Number the gates in forward order. At each gate a bank of switches can select either input from the preceding wires by address. Use NAND throughout and pad the lists to powers of two by repeating a wire. Each selection uses a binary tree of linear size in the list length. A final selector names the output. This costs polynomially many grains. Protect each description bit with the same long row, using the new $m$. **One piece of material per size suffices.** Dido poses her question entirely by how she sets it down.

## What else is made of it?

Go round the room. For each grain on each knock ask for the cheapest way it could have shown the other face. Keep a separate answer to each question, marking impossible requests. There are $nT$ questions. **The whole book still takes polynomial time to write.** Open it at the grain in the star. Open it at the grain in the instrument that pronounced the star stable. Open it at the grain that remembers what the instrument said.

Start anywhere, even with a heap of grains that falls apart at the first knock. Use the heap as the reference for the bill. Cover any part of a working film. Hold the rest fixed and ask for the cheapest way to fill the hole. Cut right across the boundary between the apparatus and its maker. The procedure never asked which was which.

Change the material. The same argument works whenever a proposed history has polynomial length and the rules, the bill and the required readings can be checked in polynomial time. Include any required assembly steps in the history and pay for writing them out.

Give Dido her hand back. Ask for **one** preparation that survives **every** allowed sequence of pushes in the round. For a proposed preparation a defeating sequence is a short witness, assuming we can check the pushes and their consequences as above. Under the equality Alice can decide in polynomial time whether one exists. That makes safety a polynomial-time test too. Use it to search for a safe preparation. For the single grain and the two endings `010` and `011`, the correct answer is still no.

Now make the extra physical bet. Give each grain zero energy at its original mark and one unit anywhere else. Allow only settings where each grain and its two contacts obey the rule in every binary place. Hold the penny to the requested face. Suppose every such sample with a legal setting settles into a lowest-energy allowed preparation in polynomial time.

Go back to the fixed sample. Dido need only set down the question, turn the penny and read one grain. **The material does the search.** We gave it the settling rule. The mathematical equality supplies an algorithm for computing the preparation. How to get there and how long a polynomial takes on her clock are still questions for the builder.

**Dido has finished the book. Can she throw away the penny?** [Give the next reader a turn.](keep.md)

## A builder in the room

Give her Martingale's constructor. A candidate description $d$ specifies a circuit that writes the next description. If construction and one run fit in the supplied Boolean circuit, wire its output to a comparison with $d$. Dido can now find a reproducing description of the specified size whenever one exists. A builder who relied on a permanent cost barrier between checking such a design and finding one has lost it. A polynomial can still cost more than a round of wrestling.

### Can Dido hire a reliable replacement?

Keep the perfect solver. For each program number $e$, make a candidate replacement. On a circuit of written length $n$, simulate $e(e)$ for $n$ steps. If it has stopped, say no. Otherwise use the perfect solver. For fixed $e$ this still runs in polynomial time.

There are arbitrarily long circuits that accept, just by inserting pairs of negations. So the replacement is correct on every input exactly when $e(e)$ never stops. A uniform inspection of these candidates that always finished and gave the right verdict would [decide halting](machines.md). Even in the proposed universe, compare finding a setting for one circuit with certifying this dealer for life. This adapts [Martingale §31, last example](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/paper/the-masters-tools.md#31-states-before-the-first-miss).

### How far does “everywhere” go?

Let a daughter universe add a socket. A question at the socket costs one query. At length $n$ it answers whether an $n$-bit address is marked. On input $1^n$ ask whether any address of that length is marked. A witness costs $n$ bits and one query. A deterministic inspector getting all negative replies has to try all $2^n$ addresses to be right for **every possible table**. Mark one it skipped.

Even letting the program depend on the table cannot save equality for every table. Enumerate the polynomially clocked inspectors. For each, take a fresh length beyond all addresses fixed so far where its budget is less than $2^n$. Answer fresh queries negatively and freeze the answers. If it rejects, mark a missed address of that length. If it accepts, leave the whole length blank. Freeze that length too. One table defeats each inspector on its own input. This stronger reading of “everywhere” breaks as soon as builders can add arbitrary tables with that access cost. Writing a table out as part of the input changes the price.

[Martingale §§38 and 40, forced bits and oracles](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/paper/the-masters-tools.md#38-a-bit-forced-by-the-clauses) · [Baker, Gill and Solovay, Theorem 3](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P%3DNP%20Question%20%28Original%29.pdf#page=6)

[Back to the questions](README.md#four-counterfactuals)
