# Two strangers and the Witch of Agnesi

[Play the five calls](https://protonk.github.io/swirl/return-road/#agnesi) · [Return to the junction](README.md) · [Lean proof](../../formal/Swirl/Agnesi.lean)

Give Alice two covered slips. Each holds two different positive whole numbers. The dealer owes her no agreement between the two originals.

**Can Alice tell whether two points are on the same side of half height at the moment they meet?** She can. Ask which side either one was on and she can be defeated on every deal.

## The curve we brought aboard

Take [Landfall's change of direction](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/LANDFALL-LEAN-PLAN.md#turn-the-preferred-end-from-infinity-to-zero). Apply it to the horizontal line one unit up.

$$
g(t+i)=-\frac{1}{t+i}=\frac{-t+i}{1+t^2}.
$$

Plot the two new coordinates together and you trace a circle of diameter one, apart from the point of tangency at zero. **Keep the old horizontal coordinate** and pair it with the new height. Now you trace [the Witch of Agnesi](https://mathworld.wolfram.com/WitchofAgnesi.html), $h(t)=1/(1+t^2)$.

The drawing in the game mirrors the circle horizontally. The line from the origin to $(2,1)$ meets it again at $(2/5,1/5)$. The Witch gets the 2 from the tangent and the fifth from the circle. The geometer has agreed which two readings belong together.

Does that require saving two looks? Give someone the exact turned mark $(u,v)$ in this frame. The old $t$ is already recoverable as $-u/v$, as in [Landfall's turned marks](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/formal/Arithmetic/TurnedMarks.lean#L14-L35). One look of that kind suffices. Give them only a move call of 5 and the two openings (1,4) and (2,3) already leave the heights $16/17$ and $9/13$ open.

For a slip $(p,q)$ put $t=p/q$. Its height is $q^2/(p^2+q^2)$. Turning the slip over complements the height. It lies above half precisely when $q>p$. A successful move replaces the smaller entry with the sum, so every move changes sides. Nothing in that statement makes the traveller visit the halfway point.

The curve and the convention for reading a slip are ours. Alice receives no coordinate, square, division or picture. On positive arguments $1/(1+t)$ would give the same verdict on every deal. At 2 it gives a third where the Witch gives a fifth. We have yet to make that difference matter to Alice.

## Where the extra move goes

My first prediction was that two moves on each slip would let Alice compare the two latest calls with the jump after joining. That works when the join speaks. Two copies of a slip in opposite orders can still balance after two moves apiece. I next predicted that moving just one slip a second time, chosen by the first calls, would guarantee an answer. Sol proved it and Luna checked the silent case.

Take (1,2) and (2,1). A move apiece gives (3,2) and (2,3). Joining now would give (5,5). Nothing more would be said. Alice has no bell to tell her how long to wait.

Instead, **give the slip with the larger first call another move**. Choose the first slip on a tie. Then join and move twice.

| Opening A | Opening B | First calls | Extra call | At the join | Joined slip | Last calls |
| --- | --- | --- | --- | --- | --- | --- |
| (1,2) | (2,1) | 3, 3 | 5 | (3,5) and (2,3) | (5,8) | 13, 21 |
| (1,2) | (1,2) | 3, 3 | 5 | (3,5) and (3,2) | (6,7) | 13, 20 |

The middle of the table is for checking. Alice can use just the calls.

* The last calls of the separate slips were 5 and 3. Together they make 8.
* In the first trial, 13 plus 8 makes 21. The two larger entries met. Both points were on the same side of halfway.
* In the second, the fifth call is 20. Each larger entry met the other slip's smaller one. The points were on opposite sides.

Turn both openings over. Every word stays the same, including the fifth. Both points have changed sides. A single person can register an agreement between two strangers without being able to say which side either took.

## Why it works

Write the larger or tied first call as $s$, the other as $t$. A slip with entries $a<b$ in either order has gap $a$ after one move and gap $b$ after two. The twice-moved slip therefore has gap greater than $s/2$. The other has gap less than $t/2$. Since $s\ge t$, these gaps cannot cancel. Their join has unequal entries, so both moves after it will speak.

Write $r$ for the extra call. The larger entries at contact are $r$ and $t$. Let $u,v$ be the calls after joining. The first is the sum on the joined slip. The second adds the larger joined entry to that sum. That entry is $r+t$ exactly when the larger entries met. Thus Alice need only test

$$
u+r+t=v.
$$

The [proof in Lean](../../formal/Swirl/Agnesi.lean) covers successful moves and this criterion for all positive unequal openings. Alice must distinguish the two slips, keep and compare calls, direct another move to one slip and bring the two to a common join. The join gives them a local way to pair their entries. Reversing both slips together commutes with every operation and leaves the choice of extra move unchanged. Reversing just one changes which entries actually meet.

Three moves preceded the join. So if both slips kept their orientation between moves, agreement at contact implies opposite sides at the start, and conversely. Allow an unreported turn on the way and that inference is lost. Even when the comparison succeeds, both originals have been spent. We cannot send the same two onwards as certified copies.

## Can she do it in four?

For this lower bound Alice has exactly two positive unequal originals, ordinary moves and a single quiet join. She can choose which slip to move based on earlier calls. She gets no report on a failed move, no timeout, other slip, peek or copy. She must give the right answer on every opening.

Until the join, turning one original over preserves every call and reverses the answer. The first call after joining, if audible, is the total and is also unchanged. A silent join would leave one of the two runs waiting indefinitely. A guaranteed test therefore needs two calls after the join, leaving at most two moves before it on a budget of four.

* If either slip has never moved, choose that unheard slip with the same gap as the other one at contact and the opposite orientation. For a gap $d$, the entries 1 and $1+d$ suffice. Nothing heard so far changes. The join falls silent.
* Otherwise she must move each once. Answer both first moves with 3. The opposite openings in the first trial give a silent join. Choosing at that point to spend a third move before joining leaves room for only one call afterwards.

This proves the lower bound on paper for the stated equipment. Five suffice. The number may change if we pay for another instrument.

## Replay

Run `python3 -m unittest tests.test_agnesi` and `node figures/return-road/agnesi.cjs` from the root. The [finite check](../../tests/test_agnesi.py) includes every ordered pair of slips whose unequal entries are between 1 and 8. [Alice](../../swirl/dido.py) gets just the five words of the [replay](agnesi.py).

**For the next player.** Keep every answer about halfway fixed. Which additional question could make Alice care about the difference between the Witch and another curve that crosses halfway at the same place?
