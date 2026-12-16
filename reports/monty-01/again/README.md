# Two wrong clocks and a penny

[Flight](../README.md) · [Order at the bench](../cards.md#bench) · [Return cards](../return.md) · [Run the tables](../bench.py)

Six builders each submitted three finite clocks. The first two orders came in opposite sequences. After all the first visits, each builder came back to find that Dido's die had disappeared. The fourth order was a challenge to the third submission. Nobody had seen another builder's table or received a score.

| Builder | First order | Second order | Without the die | Two customers |
| --- | --- | --- | --- | --- |
| 03 | [Replay](../replies/03.md#exact) | [Law](../replies/03.md#law) | [Five symbols](replies/03.md#missing) | [Never both late](replies/03.md#pair) |
| 05 | [Law](../replies/05.md#law) | [Replay](../replies/05.md#exact) | [Five symbols](replies/05.md#missing) | [Twice](replies/05.md#pair) |
| 08 | [Replay](../replies/08.md#exact) | [Law](../replies/08.md#law) | [Five symbols](replies/08.md#missing) | [Never both late](replies/08.md#pair) |
| 10 | [Law](../replies/10.md#law) | [Replay](../replies/10.md#exact) | [Five symbols](replies/10.md#missing) | [Twice](replies/10.md#pair) |
| 13 | [Law](../replies/13.md#law) | [Replay](../replies/13.md#exact) | [Five symbols](replies/13.md#missing) | [Never both late](replies/13.md#pair) |
| 16 | [Replay](../replies/16.md#exact) | [Law](../replies/16.md#law) | [Five symbols](replies/16.md#missing) | [Never both late](replies/16.md#pair) |

## What actually ran

The first line of each submission is a table. Read `send` in the order of the 18 possible draws of prize, probe and ticket. Alice sends its digit **before** she learns which studio the customer wants. Dido sees that symbol and the door to open. At the requested studio the corresponding entry gives how many faces of an independent fair die cause a delay. Without the die only 0 and 6 are allowed.

[The interpreter](../../../swirl/monty.py) reads the tables as data. [Dido](../../../swirl/dido.py) gets the decoder only. For each studio we compare counts through the offer, counts including the prize, and knock by knock against the sealed draws. We run every draw on every die face, even for deterministic rules. All six builders gave the following results, in either issue order.

| Order | Symbols | Correct door and knock law | Correct law including prize | Different knocks out of 108 in One, Two, Three |
| --- | ---: | --- | --- | --- |
| One studio named later, fresh die | 2 | All | All | 36, 48, 0 |
| Sealed replay, fresh die | 6 | All | All | 0, 0, 0 |
| One studio named later, die missing | 5 | All | All | 0, 24, 0 |

Read “different” as a comparison to the original hidden draw. A law customer has no access to that comparison. All 18 tables passed their own orders at the least possible alphabet size. [The paper](../../../papers/what-time-is-the-goat/what-time-is-the-goat.md) derives the bounds.

## Why the five-symbol machines divided into two camps

Order Studios One and Two on the same draw. Fix the opened door at B and the prize at C. There are six possible histories. One must wait on three of them. Two must wait on two. If they both wait on x histories, the entire row is forced.

| Clock | Both late | One alone late | Two alone late | Neither late |
| --- | ---: | ---: | ---: | ---: |
| Any that passes the single orders | x | 3 − x | 2 − x | 1 + x |
| Alice | 1 | 2 | 1 | 2 |
| 03, 08, 13, 16 | 0 | 3 | 2 | 1 |
| 05, 10 | 2 | 1 | 0 | 3 |

At fixed B, Studio Three forces the symbols used for a prize at A to be disjoint from these. Two of the five must go to A because Studio Two can give either knock there. Only three remain. Determinism permits at most three occupied columns in the row. The overlap x is an integer between zero and two. **The one forbidden answer is Alice's.** Either endpoint works. Apply the same argument with B and C exchanged. The machines happened to choose the same endpoint at both doors.

Every builder diagnosed the failure. All pairs involving Three still work because the prize fixes its knock. To keep all pairs, allow six symbols. The sealed replay code suffices. Even the law of all three clocks together permits exchanging the messages for two equally likely histories with the same prize and door. [03](replies/03.md#pair) exchanges BB0 with BB1, changing Two on both sealed draws.

## One more move by the facilitator

Choose two of the six submitted machines. Give Alice and Dido the same fresh independent fair penny before each play. Heads selects the first machine at **both** ends of the wire and tails the second. The customer cannot inspect the penny. Keep the draw and selected machine fixed through all the requests for this play.

Pair opposite rows. Their average gives Alice's row. At A there was no discrepancy to begin with. Since Three is fixed by the prize, **the entire joint law of prize, door and all three knocks is restored**. Eight of the fifteen pairs work, exactly the four times two choices across camps. Choose uniformly among all six machines instead and the expected number of joint delays per six histories is only two thirds.

Now let the customer see the penny. Supply an independent fair penny on Alice's original show too. Conditional on each face the old show still has one joint wait in six. The replacement has either zero or two. None of the fifteen pairings works for this customer. This also explains why posting the machine choice on a public alternating schedule would cost us the guarantee.

### Can we save another symbol?

Give the penny to Dido alone. Send two flags, whether A holds the prize and whether the ticket is zero. The first flag supplies Three, the second Two. For One open early on an A prize, otherwise wait on heads. Off A, once the prize and door are fixed the original probe still hits with probability one half independently of the ticket. Thus four symbols suffice for the joint law.

Even a **shared** fair penny cannot get the alphabet down to three. Fix a door. Three messages and two faces give only six combinations at Dido. Each combination fixes the three answers. Off A we need four combinations to exhibit all four pairs for One and Two. On A we need at least three more. With only two combinations on A we would have exactly one per face. Two could then wait with probability zero, one half or one, never one third. Three's answer keeps the groups disjoint. Seven required combinations cannot fit in six.

Run `python3 reports/monty-01/bench.py` for the tables and all fifteen pairings. Run `python3 -m unittest -v tests.test_monty` for the counts at both doors and the private penny. These last experiments use the public submissions after the builders finished.

What if the penny is shared once for the season and the customer can keep two consecutive shows?
