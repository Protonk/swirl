# Whose turn is it?

*One bit starts the game in Martingale. One bit closes the circuit in Landfall.* Try using the very same bit. The wiring below is a proposal for Swirl.

## Start with the machines at rest

Martingale puts a builder and a verifier on one tape. Either may go first. Give them the rule “after each reply, the other machine moves.” Number the builder 0 and the verifier 1. If $b$ has the first turn, who has the third?

$$
1-(1-b)=b.
$$

We can run that calculation as long as we like. The condition for a return is a tautology. Both choices pass. Neither machine has moved.

This is one place to give “cannot escape tautology” an operational meaning. The closed calculation checks its own return and supplies no occasion to begin. There are two consistent settings here. Compare the halting box, which required $b=1-b$ and had none. The [integer publisher](machines.md#take-the-words-away) has a third difficulty, a true entry it cannot issue. Keep the three experiments separate.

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

On delivery, release machine $b$ for its first move. Zero is a delivered instruction. Silence leaves both machines waiting. That distinction was already in the knocks of the [first deal](README.md).

The bit is external to the two machines. Its production is an event in the same universe. The integer calculation can now tell us something about Alice's walk because the controller made contact with it.

**What is unique?** For this test, with the public total fixed, the required verdict on a given walk is unique. A binary signal that decides exact payment on these walks must distinguish the middle row from both others. Even its partition is forced, up to exchanging the names of the signals. Yet a second controller can store the first payment and compare it with 14 at closure. It issues precisely the same verdict on *every* two-move walk of total 28. From the output alone we cannot prove which supplied the addend. Nor does the alternation rule force a unique initial bit.

Now change the total to 29. Keep the first move at 14, then try 15 first. Can the machines find out which controller they inherited? Who can arrange for that change?

[Martingale, opening question and §31d.4](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/paper/the-masters-tools.md#31d4-who-gave-the-receipt) · [Landfall, *There and Back Again*, §11.2](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md#112-what-settles-the-silent-move) · [Back to the questions](README.md#four-counterfactuals)
