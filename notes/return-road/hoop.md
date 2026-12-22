# When can ten tell itself from eleven?

[Play the hoop](https://protonk.github.io/swirl/return-road/#hoop) · [How we got here](README.md) · [The arithmetic](../../formal/Swirl/Hoop.lean)

**Change one thing.** Let each place give the same thing twice before it changes what it gives. A traveller who has learned that **odd, even, odd** means ten now has excellent grounds for saying eleven on that very signal.

Give Alice a travelling slip (1,2). At each place she takes the next quiet slip from the local stack, joins it to hers, moves once and goes on. A 1 in a stack means a slip (1,1). A 2 means (2,2). Joining costs both occurrences. A move replaces the smaller entry with the sum and says the sum. Equal additions to the two columns keep them unequal. A successful move on a positive unequal slip also leaves them unequal.

The fitter has connected ten or eleven anonymous places in one directed ring. Each place has just its own stock and a way of handing on. None sees the length, a seat name, a global tick or a lap signal. The same slip goes on. The ring is already wired. Our question is when its size can make a difference to this traveller. We have supplied no mechanism for selecting a circumference or forming a buckle.

## Put different ears on the traveller

**Sol's prediction.** The first ten calls should agree. A different second slip should separate them at the eleventh call. Identical second slips should postpone the test. **My prediction after the full calls.** With only odd and even, the first difference should arrive one call later. I expected two remembered bits to suffice without a count.

At the tenth visit the traveller has spent ten quiet slips in either machine. On the next visit, one traveller takes a second slip. The other takes a first. With stacks 1,2,2 the last two calls were 374 and 607. Now the first traveller hears **986**, the other **984**. Both are even.

| Identical local stack | First different integers | First different parity | Alice says ten | Alice says eleven |
| --- | --- | --- | --- | --- |
| 1,2,2 | Call 11, 986 or 984 | Call 12 | Odd, even, odd at 12 | Three evens at 13 |
| 1,1,2 | Call 21, 121392 or 121390 | Call 22 | Three evens at 22 | Odd, even, odd at 24 |
| 1,1,1 | None through 30 | None through 30 | Wait | Wait |

The dates are ours. A listener with a counter and a promised start can use the first difference in parity in either direction. Our listener has no counter of visits. She waits for the first of two signals. The first possible distinction and the time this particular listener can sign for it are separate readings.

If there are $d$ identical layers before the first change, the shorter hoop consumes $10d$ old slips and the longer consumes $11d$ before that change. All deliveries agree by induction until the first different addition. It changes the next call by twice the change of stock. With identical material on every visit, the words agree through every common successful prefix. Running out of stock is outside the test.

## Why a change can take an extra move

Write $x,y,z$ for three successive calls. Let the last two visits consume $(b,b)$ and $(c,c)$. After the first move the larger entry is $x$. After the second, the two entries in some order are $y$ and $x+b$. Hence

$$
z=x+y+b+2c.
$$

The [Lean proof](../../formal/Swirl/Hoop.lean) uses only a positive opening and three successful joins and moves. It needs no hoop. In the sum $x+y+z$ the parity of the **previous** addition survives. The latest addition contributes twice and disappears. With complete calls the excess $z-y-x$ is 3 for two unit additions, 5 for the first change and 6 for two twos. A 5 also fits $b=3,c=1$ if the material is unknown.

## Three places in memory

Write 1 for odd and 0 for even. The first two calls are 5 and 10. While the middle stock is 1, three successive bits sum to an odd number. The sequence therefore repeats 100. The first even sum of three bits breaks the repetition. It occurs one contact after the new layer is reached. At indices 12 and 24 the old pattern would have ended in 100. It now gives 101. At 13 and 22 it would have ended in 001 and now gives 000.

Keep the number of consecutive evens since the last odd, up to two. Start ready for the promised first odd. A new odd after one even gives 101. A third consecutive even gives 000. Otherwise update and wait. The promised stack order tells Alice how to read the signal. The display keeps three sounds for us. The [reader](../../swirl/dido.py) needs three waiting states and can discard them at the decision.

**Why two waiting states fail.** One possible ending consists entirely of zeros after its last 1, starting at call 11 or 21. The first of those zeros still agrees with the other hoop. Both answers must therefore remain pending through it. If both states can take a zero without stopping, this ending can never produce a decision. If just one can, that state must loop on zero, since the common opening already includes two consecutive zeros. Again a safe first zero commits the reader to waiting forever. This covers fixed deterministic rules with no clock or other input. The [finite replay](../../tests/test_return_road.py) also tries all 256 tables on two waiting states with two possible final answers.

## A place someone has already used

Give eleven places the usual 1,2,2 stacks. Let a previous visitor spend the top unit at the last place before the start. Leave its two twos. Start a new (1,2) at the first place. Now the travelling slip meets ten ones followed by twos, exactly as on a fresh ten-ring. For 30 visits that last place needs only two twos. Every integer agrees. The listener who trusted the fresh-start promise says ten.

Luna tried a different instrument. Give each place a standing (1,2) which moves whenever visited. It says 3 the first time and 5 the next. A standing slip already advanced to (3,2) says 5 on the first encounter with this traveller. Recognizing a changed place still leaves open **who changed it**.

## Replay

From the root run `python3 notes/return-road/hoop.py`, `python3 -m unittest tests.test_return_road` and `node figures/return-road/hoop.cjs`. The last compares all 180 calls across both machines and all three policies. The experiment stops after at most 30 calls in either world. The listener receives no information from that stop.

[Why try a hoop?](reading.md) · **For the next player.** If the stacks need not be fresh, can the traveller arrange to leave something that only her own return can use?
