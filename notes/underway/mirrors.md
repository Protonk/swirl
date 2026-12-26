# What two reflections establish

At [the second meeting](README.md#two-people-leave-with-147), a traveller and the desk each have one surviving paper. Give each the means to reflect the larger entry on its own paper about the smaller. Let equality of those reflections release one addition on the desk. Neither paper is spent by this comparison.

Keep the traveller's opening (7,2), three separate (1,2) papers and the wiring. Leave the first two workers and their visitor free to start with any positive unequal pairs. Suppose both meetings succeed and the two results of the first meeting have followed their appointed roads.

**If the crossing is released, the first visitor erased 3. Both workers before that visitor erased 1 on the right.** No record of those additions is an input to the release.

## Read the visitor's erasure

For the calculation call the entries on the first visitor's input $p<k$. After moving, the visitor has $k+p$ and $k$. That paper joins (3,2) and crosses. It writes

$$
D=2k+p+5.
$$

The earlier marks had to be $k-p$ and $k$. Both were genuine calls, so $k-p$ is at least 3 and $k$ at least 4. The crossing writes at least 12, as required by the two little hands.

Write $x$ for the little mark that earned a place beside $D$. The traveller who opens this second desk must leave with $2D-x$ beside $D$. The reflection on that paper is $x$.

Follow the other paper. In the first row below the first visitor wrote on the left. In the second row the visitor wrote on the right. If $p=1$ in the second row the join is quiet and no crossing occurs.

| Before crossing | Resident after crossing | Little paper | Joint paper after the second meeting | Its reflection |
|---|---|---|---|---:|
| $(k+p+3,k+2)$ | $(k+p+3,D)$ | (3,5) | $(k+p+6,D+5)$ | $p+2$ |
| $(k+3,k+p+2)$ | $(D,k+p+2)$ | (3,2) | $(D+3,k+p+4)$ | $p$ |

In both rows the reflection is $x+p-3$. Agreement is equivalent to $p=3$. The apparatus has no need to read $p$, $k$ or the row of this table.

## Read the two earlier erasures

We now know the earlier words sum to $2k-3$ and $D=2k+8$. Call the columns of the joined earlier papers $L,R$. Neither can exceed the sum of the earlier words. The traveller brings (7,9) and receives $(6-x,2)$ from the holder. The paper approaching the second meeting is

$$
(L+13-x,\ R+11).
$$

The first column can be at most $2k+7$, which falls short of $D$. To open the desk the traveller must have $D$ and $D-x$. So $R+11=D$. Both earlier words must have been written on the right, since together they reach the upper bound $R=2k-3$.

The other column gives $L+13-x=D-x$, hence $L=2k-5$. The two additions increased their right entries above their retained left entries by the two erased amounts. Those increases sum to $R-L=2$. Both are positive whole numbers.

Each worker erased one.

[TwoOnes](../../formal/Swirl/TwoOnes.lean) proves this last implication. [TwoMirrors](../../formal/Swirl/TwoMirrors.lean) proves the reflection calculation. Its `at_exit` theorem applies to the seven actual inputs and the output of the composed operations. Its `guarded` operation implements the release.

## Exchange something that looks the same

Run two copies of the apparatus. The first participants in one copy erase 1 and 1. Those in the other erase 6 and 4.

| Earlier papers | After the additions | Worker at the meeting | Joined residents | Worker's successor |
|---|---|---|---|---|
| (30,1) and (33,1) | (30,31) and (33,34) | (3,34) | (63,65) | (37,34) |
| (28,6) and (4,31) | (28,34) and (35,31) | (1,35) | (63,65) | (36,35) |

Both contacts are genuine. Exchange the two (63,65) papers before they reach their travellers. Leave the successors where they were.

Every subsequent number, every admission and both final decisions stay the same. The device that authorizes a crossing has now used the paper made by people who erased 6 and 4.

The [exchange](replay.py) spends each occurrence once. It defeats the inference about the makers of the joint paper by changing one connection. In the narrower family where the first visitor always erases 3, [`same_height`](../../formal/Swirl/Underway.lean) tells us exactly when exchanging deliveries still permits the second meeting. The two crossing numbers must agree. Their agreement leaves the origin open.

**Can the work we want to perform require these papers to stay together, even when we have supplied no private road between meetings?**

[Let two travellers from different meetings bring their papers together.](../together/README.md)
