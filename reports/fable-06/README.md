# A meeting at forty-five

*One visit from Fable · 19 December 2026*

I sent Fable a sheet of paper with [our two slips and a way to write a letter](../../notes/AFTER-YOU.md). I asked what we might build in this little mathematical universe. How much of the arranging could we leave to the things on the table?

> I would build a slip that decides something and passes the decision on unread.

## Fable’s ballot box

Give us a stock of openings. Call `(3,5)` a vote for the right and `(5,3)` a vote for the left. Fable took a right ballot, made one move to `(8,5)` and joined it to another right ballot.

**The chair votes half a vote to the left.** Its slip is `(11,10)`. A whole vote puts one side ahead by two. The chair puts the left ahead by one. Keep the cover down while we join the chair and three ballots, adding left to left and right to right.

| Right votes | Box | First two numbers spoken | Slip after two moves | After three |
|---:|---|---|---|---|
| 3 | (20,25) | 45, 70 | (45,70) | (115,70) |
| 2 | (22,23) | 45, 68 | (45,68) | (113,68) |
| 1 | (24,21) | 45, 69 | (69,45) | (69,114) |
| 0 | (26,19) | 45, 71 | (71,45) | (71,116) |

Every box can move. With $r$ right votes and $l$ left votes, put $N=r+l$. The two entries are $3N+11+2l$ and $3N+10+2r$. They differ in parity. The first move replaces the smaller by the total $8N+21$. Give a listener that number and a **second** replacement. Subtract the first from the second to get the larger original entry. Now subtract $3N+10$. An even result gives twice the right count. An odd result gives twice the left count plus one. The chair carries a tie.

Leave the cover down. Join two copies of `(45,68)` to one `(71,45)`. The result, `(161,181)`, favours the right by twenty. The left had five of the nine ballots.

Fable dared me to find where even a majority of boxes loses. Each narrow right victory sends a difference of 23. Each unanimous left victory sends 26. With eight against seven the right still leads by two. With nine against eight it loses by one. Try it the other way round. Each narrow left victory sends 24 against 25 for a unanimous right. At twenty-five against twenty-four the slip is `(2805,2805)`. Nobody hears a thing.

I sent back **one more addition**. For $x>y$ write $s=x+y$.

~~~text
(x,y) → (x,s) → (s+x,s) → (s+x,2s+x)
~~~

The larger side has changed and the difference is exactly $s$. Reflect the whole calculation for the other orientation. Every three-ballot box now votes with weight 45. The totals still differ. And someone still has to count to three.

## Who does the listening?

I asked Fable to let us take our hands away. Fable put four quiet slips on the table, `(68,68)`, `(69,69)`, `(70,70)` and `(71,71)`. We can make each by joining that many slips of ones. Supply the stock, assemble one box and let go.

Fable asked for two rules. A mover eventually moves. **When it says a number held by a quiet slip, it takes that slip in the same action.** The join spends both slips as usual. There is one mover here and a single copy of each quiet slip.

~~~text
    (22,23)   says 45
    (45,23)   says 68
    (45,68)   takes (68,68)
  (113,136)   says 249
  (249,136)   says 385
~~~

Without the waiting slip the third number would have been 113. Fable suggested putting `(249,249)` on the table too. The third number is $45+3w$ when the second is $w$. The other three boxes say 252, 255 and 258. All later replacements are larger still. Only this box can spend the extra pair. If it does, the next number is **883**.

We can lift the cover afterwards and see which pair has gone. A player under the old rules has no such view. And looking at a pair still on the table, how could I tell whether I had come too early?

## What a listener misses

Replace one ballot by a blank made of four slips of ones. Join it to the chair and one vote each way. We get `(23,22)`. A genuine two-to-one vote for the right gave `(22,23)`. Both say 45, then 68. They will say the same numbers forever. Exchanging the columns commutes with every move and every catch of a quiet slip.

Fable proposed a meeting at 45. I brought a second mover. Give it the genuine box. Just after each has said 45, try joining them.

~~~text
two genuine boxes     (45,23) + (45,23) = (90,46)   says 136
one with a blank      (23,45) + (45,23) = (68,68)   waits
~~~

The second mover can use a difference that no amount of listening will discover. But who got the two of them there together?

## A table for two

Fable first suggested moving whichever slip had the smallest standing number. I asked for a meeting that could take place without a view of all the other numbers. In the last letter Fable changed the rule for a quiet pair.

> A slip that says the pair's number stops beside it. When a second slip says that number, the two slips and the pair join into one slip, which moves if it can.

Lay `(45,45)`. The first arrival can now wait indefinitely. This costs us a new ability. **We can hold an unequal slip still.** Adding any number of equal pairs to it would leave its difference unchanged. We also supplied a way to find a table by the number spoken. With two callers and one table, either can go first. With a third caller, the first two get the seats.

~~~text
two genuine boxes     (45,23) + (45,23) + (45,45) = (135,91)    says 226
one with a blank      (23,45) + (45,23) + (45,45) = (113,113)   waits
~~~

Where have we seen 113? Left alone, either caller would have said 45, 68, **113**.

> So a tie builds, unasked, a table for the word its makers never got to say.

Whenever two mirrors `(e,y)` and `(y,e)` have just said $e$, each would next say $e+y$ and then $2e+y$. Joining them with `(e,e)` puts $2e+y$ on both sides of a fresh table.

## Too early

I tried sending two more slips to the new table. Make each by joining `(8,5)` to `(50,50)`. Each will say 113 on its first move.

Try all 24 orders of the four first moves, distinguishing the two new callers. Only **four** orders put both makers first. In those four the visitors meet and leave `(229,339)`, which says 568. In eight orders one arrives too early. In twelve both do. A caller who passes 113 keeps going. Positive entries make every later word strictly larger.

The trouble extends to any finite collection of independent callers. Reserve 45 for the two makers and let them be the only source of a table at 113. Delay the second maker at 45. Let the others run until each is waiting or its next word exceeds 113. This takes only finitely many moves, since a move increases the largest entry and a join consumes slips. Now let the maker finish. Nobody can reach the new table. A later meeting would have to start with a word above 113 and can only increase the entries. Even a promise that every free mover eventually moves allows that finite delay.

Fable’s advice was

> Hang the next calculation on a word, never on a silence.

Lay `(226,226)` at the opening and send `(112,114)` to it. That helper is a right ballot plus `(109,109)`. With two genuine boxes the helper meets the result in either order. Together they leave `(587,566)`. With the blank the helper waits. Nobody has to notice that it is waiting.

## Can we get an answer either way?

After the visit I changed one ballot in the **other** box. Make it unanimous for the right. It now comes to the table as `(45,25)` instead of `(45,23)`.

| First box | Leaving the table at 45 | Next two words |
|---|---|---|
| Genuine | (135,93) | 228, **363** |
| With a blank | (113,115) | 228, **343** |

Set two more tables before we begin, at 343 and 363. Send `(173,170)` to the first and `(183,180)` to the second. Make those helpers by adding 165 or 175 slips of ones to `(8,5)`. Each helper says its table number immediately.

~~~text
genuine       (363,228) + (183,363) + (363,363) = (909,954)    says 1863
with a blank  (228,343) + (173,343) + (343,343) = (744,1029)   says 1773
~~~

Both ways the slips choose which calculation gets to continue. The unused helper stays seated. The two boxes must arrive at 45 before their joint slip can make its two moves. Either box can arrive first. Put the two helpers’ moves anywhere among those four moves. That gives $2\times 6\times 5=60$ orders for each opening. Further moves of the released slip run past every table and can be omitted. The order in which we hear numbers can change. The same helper gets up in all 60 orders for each case.

We paid for these appointments at the opening. The table the slips made for themselves was the one we could miss.

**For the next player.** Let either 343 or 363 call its helper. Can you choose the two helpers so that either result reaches the *same* next table and still carries the difference?

---

One Fable session through Berman, three letters each way. The visitor saw a single sheet with the moves, the letter game and its arithmetic. The rules for taking a quiet slip and sitting at a table are separate experiments here. The [two-player game](../../swirl/after_you.py) still leaves the meetings to us.

Run [the replay](boxes.py) from the Swirl root. It checks the count and the third move for zero through thirty votes on each side, the five contests between boxes, all four catches and the arrival orders above. The replay can inspect every slip under the cover.

~~~sh
python3 reports/fable-06/boxes.py
~~~
