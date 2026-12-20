# How far apart must the cards be?

At the end of the [transfer game](protocol.md#3-transfer), [R2](answers.md#r2-transfer), [R4](answers.md#r4-transfer) and [R5](answers.md#r5-transfer) asked for two consecutive child cards. [R1](answers.md#r1-transfer) and [R3](answers.md#r3-transfer) left a card between them. We put both requests to all five. Here is a consequence of their constructions.

**Dido can hide every other card from Alice, all the way to infinity. She cannot hide even one neighbouring pair.**

## The contract

Alice deals independent fair colours or independently oriented red-black pairs, with a fair starting slot. She keeps the deal secret. At knock $i$ she reports just the change $F_i$ from card $i-1$ to card $i$. Dido has memory and one new private fair toss per knock. She issues $C_1$ on knock 4, then one card per knock, using only evidence received so far. Her whole deck must have Alice’s law in each deal separately.

Pick a fixed set of child indices. By *hide* we mean that the cards at these indices, taken together, are independent of Alice’s **entire lamp tape** within each deal. One rule works for every set containing no consecutive indices, each set tested separately. In particular the odd cards qualify and the even cards qualify. Pool the two records and the promise fails.

## Two neighbours

Suppose the sample includes $C_i,C_{i+1}$. By knock $i+4$ both are out. Take the parent prefix with every lamp lit through that knock. It has positive probability in both deals. Dido uses the same instructions on that prefix and her tosses have the same law. So the chance of a child change given that prefix must be the same.

Independence would make it $1/2$ under fair cards and $3/4$ under pairs. Half the paired comparisons are forced changes and the rest are fair. This rules out every causal dealer under the contract.

## One card between

Write $G_i$ for the change from $C_i$ to $C_{i+1}$. A first colour and the changes specify the whole deck. Under fair cards the changes are independent fair bits. Under pairs one parity of changes always lights, and the boundary changes are independent fair bits. In either case there are exactly two complementary histories for each possible change word at fixed slot, determined by the first colour. In the paired game the histories are choices of successive pair orientations.

Use the [R2](answers.md#r2-pairs), [R4](answers.md#r4-pairs) and [R5](answers.md#r5-pairs) rule. Toss 1 chooses a parity of child changes to test. Use an independent toss for the first colour, say toss 4. For the other parity use the current toss at each change. Flip the current colour on every 1.

For the $k$th tested change, starting at $k=1$, look at the first $2k+2$ parent lamps. The earliest this change is due is knock $2k+3$. Pass if any of the following holds.

* Every odd lamp in the prefix is lit.
* Every even lamp in the prefix is lit.
* **Every lamp in the prefix is dark.**

Give a 1 for each pass. On the first failure give a 0 and use fresh tosses for all subsequent tested changes.

Pairs pass forever. Under fair cards, each of the first two conditions allows $2^{k+1}$ prefixes. They overlap on the all-lit word. The all-dark word puts the missing count back. Passing at $k$ implies every earlier pass, so

$$
\Pr(\text{first }k\text{ tests pass}) =
\frac{2\cdot 2^{k+1}-1+1}{2^{2k+2}}=2^{-k}.
$$

That is the waiting law for the first zero in independent fair bits. After the zero, fresh tosses complete that law. The other parity has its own independent tosses. The uniform choice of parity and independent first colour now give exactly the two required deck laws.

## Take as many as you like

Fix the parent tape, the chosen parity and all the tested changes. The first colour and all the untested changes are still independent fair bits. Take any finite list of indices in increasing order with gaps of at least two.

The first sampled colour is fair. Between successive sampled indices the change is the sum modulo two of a block of $G$’s containing at least one untested toss. Those blocks are disjoint and come after the first sampled card. So the first sampled colour and all successive changes are independent fair bits. Every word of $s$ sampled colours has conditional probability $2^{-s}$. This proves the claim for finite lists and therefore for a fixed infinite list by its finite prefixes.

## Which dealer did you get?

[R1](answers.md#r1-pairs) replaces the all-dark exception with $2k$ ones followed by two zeros. This prefix also misses both lit parities and passes the preceding test on its first $2k$ ones. [R3](answers.md#r3-pairs) fills the missing place in lexical order. With 0 first, the all-dark word survives by induction and is always first in line. After failure R3 takes the last parent lamp of each later test window. In the fair deal those lamps are fresh. In the paired deal failure never comes.

The child deck alone has the same law with all three dealers. Give the investigator the parent lamps as well. Play the fair deal repeatedly and sort the runs by prefix.

| Dealer | Chance $G_1$ lights given parent 0000 | Chance $G_3$ lights given parent 000100 |
| --- | ---: | ---: |
| R1 | 1/4 | 1/2 |
| R2, R4, R5 | 3/4 | 1/2 |
| R3 | 3/4 | 1/4 |

On 0000 the first test fails for R1 alone. On 000100 everyone fails on the first four lamps. If odd changes are tested, R3 then uses lamp 6 for $G_3$, a zero. The others toss. If even changes are tested, both queried changes use private tosses for everyone. Average the two slots. These are different predictions about the joint record even though no child-only test could tell the dealers apart.

**Finite check.** For the first seven child cards we tried each of these three rules on all 1,024 ten-lamp words and all 256 assignments of the slot, first colour and six private change bits, ignoring unused bits. On each lamp word all 33 nonempty selections without neighbours were uniform. Weighting the words by [Alice’s two deals](https://github.com/Protonk/swirl/blob/900f1c55e66ee5471efabf4513851a2dadd4e712/swirl/cards.py#L8-L26) recovered both seven-card laws and the six conditional probabilities above.
