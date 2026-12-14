# Whose Turn Is It?

**Abstract.** One bit closes a circuit in Landfall and starts a game in Martingale. With the total fixed, the verdict on every possible walk forces the partition of the inputs made by a working bit. Two different controllers realize that partition. One extra notch in the total lets a listener distinguish them.

> What has to happen outside two machines before either one can take its first turn?

## Start with the machines at rest

Martingale puts a builder and a verifier on one tape. Either may go first. Give them the rule “after each reply, the other machine moves.” Number the builder 0 and the verifier 1. If $b$ has the first turn, who has the third?

$$
1-(1-b)=b.
$$

We can run that calculation as long as we like. The condition for a return is a tautology. Both choices pass. Neither machine has moved.

This is one place to give “cannot escape tautology” an operational meaning. The closed calculation checks its own return and supplies no occasion to begin. There are two consistent settings here. A switch demanding $b=1-b$ would leave us without a legal position. Here either position is legal. We are waiting for an event.

## Close the contact

In Landfall, put Alice at 4 on a 24-notch hoop. She makes two forward moves ending at 8, wrapping once. Dido kept a first piece of 14. She receives a total of 28. Did Alice pay two copies?

Give a controller a peg, a latch and a signal at the end of each move. Arm the peg 14 ahead. At arrival, include a strike exactly at the endpoint. Keep the marker still while the controller records the strike and sets the next peg from the **held position**. At the second arrival it sends a pulse carrying 1 if both pegs were reached and 0 otherwise.

| Payments | Middle | Second peg on the lift | Finish | Bit |
|---|---:|---:|---:|---:|
| 13, 15 | 17 | 31 | 32 | 0 |
| 14, 14 | 18 | 32 | 32 | 1 |
| 15, 13 | 19 | 33 | 32 | 0 |

Each strike certifies at least 14. With the total fixed at 28, two strikes force equality. Rearm at the first *strike* in the last row and the second peg goes to 32. The controller would pass a wrong pair. A single bit at the output can cost a whole apparatus at the input.

## Give the closing pulse to the starter

On delivery, release machine $b$ for its first move. Zero is a delivered instruction. Silence leaves both machines waiting. A listener who hears nothing needs a clock to know that a pulse was due.

The bit is external to the two machines. Its production is an event in the same universe. The integer calculation can now tell us something about Alice's walk because the controller made contact with it.

**What is unique?** For this test, with the public total fixed, the required verdict on a given walk is unique. A binary signal that decides exact payment on these walks must distinguish the middle row from both others. Even its partition is forced, up to exchanging the names of the signals. Yet a second controller can store the first payment and compare it with 14 at closure. It issues precisely the same verdict on *every* two-move walk of total 28. From the output alone we cannot prove which supplied the addend. Nor does the alternation rule force a unique initial bit.

## Spend one more notch

Now put the finish at 9. The lifted total is 29. Keep the first move at 14, then try 15 first. Give Dido a way to see which machine starts.

| Payments | Two strikes | First payment equals 14 |
|---|---:|---:|
| 14, 15 | 1 | 1 |
| 15, 14 | 1 | 0 |

The second walk starts the verifier with the peg controller and the builder with the comparison controller. Both payments reach the peg. Only the first one is compared with the saved piece by the other controller.

Dido can learn which mechanism she inherited by watching a single departure. Who can move the finish for her?

## Sources

[Martingale, opening question and §31d.4](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/paper/the-masters-tools.md#31d4-who-gave-the-receipt) · [Landfall, *There and Back Again*, §11.2](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md#112-what-settles-the-silent-move)

This connection between the two games is a proposal for Swirl. [The finite check](https://github.com/Protonk/swirl/blob/88ea8c25e718c9436658816e2f97a76601b6387a/test_counterfactuals.py#L119-L133) tries every positive integer split of 28 and 29.
