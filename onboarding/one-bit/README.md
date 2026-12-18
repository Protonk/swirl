# Eight ticks and no bell

Alice has three pieces. Each is either `101` or `010`. Its two ends agree. She joins the three pieces, in order, in a single ring. You hear a tick each time any switch changes. One switch also rings a bell when it changes.

Take the first switch of the first piece. You hear eight ticks and no bell. **Did all three pieces have the same ends at the join?** Let one more tick go by in silence. Then try listening at the second switch instead.

A switch whose neighbours disagree copies its predecessor. Count one actual change at a time. Alice may choose any legal order. Dido knows where she sits, when the join was made and that every change has been counted. She gets no settings, names of other switches or elapsed time.

## Try it

With Git and Elan installed, run these commands from the Swirl root. Lake fetches the [finite part of Underhand](https://github.com/Protonk/underhand/tree/759f9e7249f5939256ad402184c5162cc69c0523/Underhand/Finite) at the same revision as the [paper](https://github.com/Protonk/underhand/blob/759f9e7249f5939256ad402184c5162cc69c0523/paper/one-bit-is-all-you-need-and-you-aint-got-it.pdf#page=32).

```sh
cd onboarding/one-bit
lake build
lake env lean Try.lean
```

Change `door` or `ticks` in [Try.lean](Try.lean) and repeat the last command. The first line lists the possible answers. An empty list means the record was impossible. The second line shows the investigator’s surviving triples and the longest each could have kept this bell quiet. The three bits there are **one end per piece**.

<details>
<summary>Open the account</summary>

Write a 1 between unlike switches and a 0 between like ones. Start with the place following the chosen switch. A change elsewhere replaces an adjacent 10 by 01. It spends exactly one inversion, a 1 followed somewhere by a 0. Whenever an inversion remains, some such exchange is possible. So the initial inversion count is exactly the longest silence.

| Switch on the first piece | Longest silence with agreement | Longest without | Silent ticks that settle it |
| --- | ---: | ---: | --- |
| 0 | 12 | 8 | 9 through 12 |
| 1 | 9 | 7 | 8 or 9 |
| 2 | 6 | 6 | None |

At switch 0 the three ends `111` give places `110110110`. The ends `101` give `111111110`. Both can keep the bell quiet for eight ticks. At the ninth quiet tick only the former and its complement survive. Dido can tell that all three ends agreed without knowing a single setting.

[Bell.lean](Bell.lean) uses Underhand’s `quiet_iff` to prove the table for all counts. [Dido](../../swirl/dido.py) gets only a switch number and a count of silent ticks. [The independent check](../../tests/test_bell.py) tries actual switch changes for all eight starts at each of the three doors. Run `python3 -m unittest -v tests.test_bell` from the Swirl root.

</details>

At the third switch, what if the bell **rings** on the next tick?

[Room for a witness](../../growth/CLEARANCE.md#two-answers-at-the-third-switch) takes away the ticks. Let zero decide at the join whether it will ever copy. Can the third switch now settle both cases?
