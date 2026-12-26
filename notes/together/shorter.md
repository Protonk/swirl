# Could we walk less?

We fix two nonnegative lengths before seeing the papers. Only ordinary additions are allowed on the way to a single join. The aim is a paper that can move. The [upper bounds](README.md) work for any two arrivals allowed on those roads.

Here is how to defeat a shorter proposal. Pick the two heights and small marks to make the final gaps equal. We can choose the starting columns independently, and every addition switches the high side. Arrange for the final high entries to be on opposite sides. The join stops.

We owe actual travellers with those heights, marks and columns.

## Make one delivery

For any $D$ at least 35 pick $p=3$ for even $D$ and $p=2$ for odd $D$. Set $k=(D-p-5)/2$. Use the two starting papers $(k-p-1,1)$ and $(k-1,1)$. Their words are $k-p$ and $k$. The first visitor can enter with $(k,p)$ to leave a small mark of 3 downstream, or $(p,k)$ to leave a 5. In both cases the large mark will be $D$. Only the even case passes the final check.

Exchange joints with a second first meeting. If that meeting supplies $(L,R)$, the traveller approaches with $(L+13-x,R+11)$. We need these columns in the donor’s joint.

| Desired side of the traveller’s final word at departure | $L$ | $R$ |
| --- | --- | --- |
| Left | $D-13$ | $D-11$ |
| Right | $D-13+x$ | $D-11-x$ |

Split the larger column into two nearly equal but **distinct** words $u<v$. For an even sum take one below and one above half. For an odd sum use the two nearest integers.

* In the first row, make each word $w$ from $(w-1,1)$. Each worker writes on the right.
* In the second row use $(x-1,w-x+1)$. Each writes on the left. Even at $D=35$ the smaller word exceeds $2(x-1)$.

A visitor with $(v-u,v)$ opens that first desk. Its two papers join to the requested columns. The first joint coming the other way continues to its own desk. That desk may miss. Use separate preparations for our two travellers. No other success is promised.

[The builder](replay.py) runs the actual stations for this exchange. The check of the optional mirror is a separate trial on the bench.

## Defeat a proposed pair

Write the gap after $i$ moves as $aD-bx$. The coefficient pairs start at (1,1) and (1,0). Add consecutive pairs to get the next. Suppose the other walk gives $cE-dy$.

Try both choices of each small mark. Solve

$$
aD=cE-dy+bx.
$$

Write $g$ for the greatest common divisor of $a$ and $c$. A solution needs $g$ to divide $dy-bx$. This also suffices. Divide by $g$ and solve for $E$ modulo $a/g$. The coefficient $c/g$ is coprime to that modulus. For modulus one any integer works. Adding $a/g$ to $E$ raises $D$ by $c/g$, so both heights can reach 35 together.

For each witness, [the replay](replay.py) goes back to the starting slips, makes both deliveries and runs both walks all the way to the stopped join.

* **Two checks.** The only cheaper lengths are (0,0). [Two actual 147s](README.md#how-the-two-147s-got-here) stop.
* **One check.** The checked entrance matters. [Six preparations](one_check.py) stop the six ordered pairs with total below three. All use $x=y=3$ and even $D$ on the checked road. An unchecked road takes any hit, including one that would have passed.
* **Neither check.** Interchanging the roads changes nothing about the promise. For totals from 0 through 15 the numbers of unordered pairs are 1,1,2,2 through 8,8. Each of the 72 pairs has an actual witness.

The positive case for five and eleven uses the [gap calculation](README.md#take-away-both-checks) for all heights. The same divisibility test lets us try [one extra addition](detour.md) on a much longer road.

## Someone checked one of them

The three-addition order needs a checked traveller **on the one-step road**. Suppose a supplier guarantees that at least one of the two passed, then lets them take either road.

Take any of the collisions above. If either height is even, that traveller can already pass the final check. If both heights are odd, raise them together once by $c/g$ and $a/g$. Those increments are coprime, so at least one is odd. We now have an even height and the same equality of gaps. Make those two deliveries instead.

Every shorter order can still fail. The anonymous assurance saves no steps.

From the repository root, inspect a particular trial by changing the two lengths in this command. Give the shorter length first.

```sh
python3 -c 'from notes.together.replay import collision; print(collision(4, 11))'
```

The first two records are the outputs from the second meetings. The last pair is the dead paper.
