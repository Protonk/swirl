# Turn a Penny for Five Cents

**Abstract.** A working arrangement of grains is given. Change one reading and keep the arrangement working at the least possible cost. A polynomial-time procedure for pricing this order, even for three knocks with both readings guaranteed possible, exists exactly when $\mathsf P=\mathsf{NP}$. A single wiring per size suffices. We also ask what a piece of matter would have to do to deliver the answer itself.

> How much of the room has to change to turn over the penny in Dido’s hand?

Set each grain on one of eight marks, numbered 0 through 7. Read 0 on the lower four and 1 on the upper four. Each grain has two contacts on grains of Alice’s choice. Read them all before anything moves. Two readings $a,b$ give a push $d=N(a,b)=1-ab$. Move the grain from $k$ to $2k-8d$. Falling off loses.

Play three knocks. A grain stays on at a knock just when its leading binary digit equals its push. The move consumes that digit. Thus a working preparation is three columns of bits, each satisfying the same contact equations. Changing a starting mark costs one penny, however many digits change.

## Two rooms

Two grains reading each other twice can show either complementary pair. Use three pairs with fronts $p,x,y$ and backs $1-p,1-x,1-y$. Add three grains.

$$
z=N(x,y)=1-xy,\qquad v=N(p,z),\qquad w=N(v,v)=pz.
$$

That makes nine. Attach ten more in a row to $w$, each reading its predecessor twice.

Prepare the fronts for three knocks. Give $p$ the word `010`, $x$ the word `101` and $y$ the word `010`. Fill the rest by following the wires one column at a time. Make a second apparatus. Move just one contact of $z$ from $y$ to the back of $x$.

The two contacts read the same word. **Every grain in the two rooms takes exactly the same trip.** Give Dido the entire film. Let her check.

Now turn the last bit of $p$ to 1. Everything else is negotiable. How much would you charge in each room?

| Last $xy$ | `00` | `01` | `10` | `11` |
|---|---:|---:|---:|---:|
| Original | 16 | 18 | 14 | **5** |
| Moved contact | 16 | 18 | **14** | 16 |

In the first room pay for both sides of $p$, both sides of $y$ and $z$. Now $z=0$, so $w$ stays quiet. In the second room $z=1-x(1-x)=1$. Turning $p$ costs two, $v$ and $w$ cost two more, and all ten grains down the row must change. Each column of a film obeys the same equations independently. Every changed last bit costs a grain and leaving the earlier bits alone attains that price.

Cover the disputed wire. Dido can set the five new marks herself before a replay. Let each strip ring a bell if its grain falls off. Only in the second room does she hear a bell, at $z$ on the third knock. The original film could have been as long as she liked, with $y$ always the back of $x$.

<!-- page break -->

## Every arrangement

**One way.** For $T$ knocks use $2^T$ marks and replace 8 by $2^T$. Write out the wiring, all knocks and any readings to keep. A proposed start has $nT$ bits for $n$ grains. Play the round and count changed marks. Thus a bill of at most $k$ pennies is an NP question. Under $\mathsf P=\mathsf{NP}$, try bounds from zero to $n$. At the first feasible price fix each bit to zero if this preserves a completion, otherwise to one. Each test is again in NP. If no price works, say so.

**Back again.** Let somebody bring you any Boolean circuit $C$. Provide a complementary pair for each free input and one for $p$. Replace the little calculation of $z$ by $z=1-C(x)$. Every gate can be built from the same grains. $N(a,a)$ negates, negating $N(a,b)$ gives AND, and $N(1-a,1-b)$ gives OR. A wire is a contact on an existing grain. Keep $v,w$ as before.

Count the grains so far, say $m$. Attach **$m+1$** grains in a row to $w$. Set $p=0$, choose any inputs and fill forward. This gives a working apparatus without solving anything. Repeat the column three times. Now order the other face of $p$ on the last knock.

* If some input makes $C=1$, use it in that column. Then $w$ stays zero. The entire bill is at most $m$.
* Otherwise $w$ must turn to one. The row alone costs $m+1$. The order still works.

The price tells you whether $C$ has a satisfying input. The construction adds only linearly many grains to a circuit of AND, OR and NOT gates. Any polynomial-time verifier can be made into such a circuit by writing out its bounded computation, one row per step with the candidate bits free. Each tape cell in the next row uses its old value and its neighbours, marking the head and state on the tape. Polynomially many steps touch polynomially many cells. So a polynomial-time price for every promised order gives $\mathsf P=\mathsf{NP}$.

## Leave the wires alone

“You built a special machine for my question.” Build it before Dido arrives. Let her bring four bits, the answers of a test on `00`, `01`, `10`, `11` in order. Give each bit a pair of grains. A switch reads front $s$ and its back to choose $a$ or $b$. Use three grains.

$$
N\big(N(1-s,a),N(s,b)\big).
$$

Use $y$ to choose within each half of the list and $x$ to choose between the results. Negate the selected answer to get $z$. Add $v,w$ as before. We have seven pairs, three switches and three final grains, $m=26$.

Keep the row of $m+1$ on $w$. Allow Alice to change **even the wording of the question**. Attach a row of $2m+2$ to each of Dido's four bits. Changing one would cost more than moving all $m$ original grains and the whole row on $w$. So every cheapest turn preserves the question.

Read $w$ just before the last move in a cheapest replay. Zero means some input passes, one means none can. Start at $p=0$, $xy=10$.

~~~text
python3 -m swirl.grains --table 0001
python3 -m swirl.grains --table 0000
~~~

Same 269 grains. Same wires. The turn costs nine and then thirty-one. The [finite check](https://github.com/Protonk/swirl/blob/88ea8c25e718c9436658816e2f97a76601b6387a/test_grains.py#L72-L96) compares all 64 starting columns with all 64 endings, including changes to the question.

For larger orders use a circuit description with a given size limit. At each NAND gate two trees of switches select earlier wires by address. Pad lists to powers of two by repeating a wire. Each tree has linear size in its list length. Select the output similarly. This costs polynomially many grains. Protect each description bit with a long row as above. **One piece of material per size suffices.** Dido poses her question entirely by how she sets it down.

## What else is made of it?

Grant Alice $\mathsf P=\mathsf{NP}$ and the solver again. Go round the room. For each grain on each knock ask for the cheapest way it could have shown the other face. Keep a separate answer to each question, marking impossible requests. There are $nT$ questions. **The whole book still takes polynomial time to write.** Open it at the grain in the star. Open it at the grain in the instrument that pronounced the star stable. Open it at the grain that remembers what the instrument said.

Start anywhere, even with a heap of grains that falls apart at the first knock. Use the heap as the reference for the bill. Cover any part of a working film. Hold the rest fixed and ask for the cheapest way to fill the hole. Cut right across the boundary between the apparatus and its maker. The procedure never asked which was which.

Change the material. Let both a history and its price in whole pennies fit in polynomially many bits. Suppose the rules, the bill and the required readings can be checked in polynomial time. Even if the bill runs to $b$ bits, halving the range of prices takes just $b$ questions once we know a history exists. Include any required assembly steps in the history and pay for writing them out.

Give Dido her hand back. Ask for **one** preparation that survives **every** allowed sequence of pushes in the round. For a proposed preparation a defeating sequence is a short witness, assuming we can check the pushes and their consequences as above. Under the equality Alice can decide in polynomial time whether one exists. That makes safety a polynomial-time test too. Use it to search for a safe preparation. For a single grain driven directly by Dido, `010` requires mark 2 and `011` requires mark 3. She can spoil either preparation.

Now make the extra physical bet. Give each grain zero energy at its original mark and one unit anywhere else. Allow only settings where each grain and its two contacts obey the rule in every binary place. Hold the penny to the requested face. Suppose every such sample with a legal setting settles into a lowest-energy allowed preparation in polynomial time.

Go back to the fixed sample. Dido need only set down the question, turn the penny and read one grain. From $\mathsf P=\mathsf{NP}$ we got an algorithm for finding a preparation. We gave the material a settling rule. **Now the material does the search.**

## Sources

[Swirl, the grain experiment](https://github.com/Protonk/swirl/blob/88ea8c25e718c9436658816e2f97a76601b6387a/grains.py) and [tests](https://github.com/Protonk/swirl/blob/88ea8c25e718c9436658816e2f97a76601b6387a/test_grains.py) exhaust $2^{19}$ one-knock settings in each room. For a related construction using rulers, see [Martingale, §2](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/paper/the-masters-tools.md#2-a-circuit-that-writes-its-description).
