# Can We Spend Fifty-Five Twice?

**Abstract.** Four slips of paper give us enough material to make a pair of fifty-fives once. We can use the pair in a calculation or go round it and leave the same account of our work. With two more slips we can use such a pair twice. Every possible count, from none to two, agrees with one account. Yet a later addition can establish that two earlier additions took place.

> If I give you every number we said and every slip we have left, can you tell how many times we used a pair of fifty-fives?

## The first visitor

Alice and I have stopped writing at the same two numbers. She has 21 on the left and 34 on the right. I have them the other way round. If we add our slips together, left to left and right to right, we get

$$
(21,34)+(34,21)=(55,55).
$$

We put the new slip on the desk and surrender the two we used.[^fit] I can show you two fifty-fives. I can no longer give you my thirty-four and twenty-one.

Our ordinary addition on a single slip is different. We say the sum and write it in place of the smaller number. On the pair we have made there is no smaller number. What can we do with it?

We can offer it to someone else. We call a pair of equal numbers a *table* and the matching number its *address*. A visitor has brought us $(55,30)$. We can join that slip to the table and carry on.

$$
(55,55)+(55,30)=(110,85)\longrightarrow(110,195).
$$

The join is silent. The arrow is the addition. We say 195.

We have **made** a table in the first line and **used** it in the second. The table went into the join on the same terms as the visitor's slip. Both are gone. To repeat this performance for another visitor we would have to find another table.

There is one more slip on the desk, $(30,55)$. It would have done as well as the visitor's. Can we provide for both visitors out of the four slips we started with?

<!-- page break -->

## One delivery, two histories

Here is the full list of what we had. I shall give the slips short names to keep track of who contributed what.

$$
A=(21,34),\quad P=(34,21),\quad E=(30,55),\quad Q=(55,30).
$$

We agree to stop adding on a slip when the smaller number is divisible by three. All four are stopped. Any two stopped slips can join. A stopped slip can also join a table when its larger entry matches the address and its smaller entry lies strictly between half the address and the address. Both $E$ and $Q$ qualify at 55, since $27.5<30<55$.

Give me a chance to meet the visitor before I meet Alice. I join my $P$ to the visitor's $Q$. We get

$$
(34,21)+(55,30)=(89,51).
$$

We must stop on 51. That entitles us to join Alice.

$$
(21,34)+(89,51)=(110,85)\longrightarrow(110,195).
$$

I have said 195 and written it on the right. I can hand you our slip and the unused $E$. That is everything. It is also everything I would have handed you if Alice and I had made the table and offered it to the visitor.[^hidden_use]

| First meeting | Next meeting | Said | Left on the desk |
|---|---|---|---|
| $A+P$ | $(55,55)+Q$ | 195 | $(110,195)$ and $E$ |
| $P+Q$ | $A+(89,51)$ | 195 | $(110,195)$ and $E$ |

A person who saw the first meeting could tell the histories apart. The reason the accounts agree is that each column of $(110,85)$ adds up the same three entries in either order.

Change the agreement so that two stopped slips may join only if they make a table. The first line still works. The second loses its opening move. We needed permission to make a pair as lopsided as $(89,51)$.

<!-- page break -->

## Two tables need two supplies

Why can't we go on to make another table for $E$? Look at the **total** on each slip. The opening totals were 55, 55, 85 and 85. A join adds totals. An ordinary addition increases the total by the larger entry and leaves two unequal numbers. All entries are positive.

A new table at 55 must come from a join. Its total is 110. Since no slip can have a total below 55, the two inputs must each total 55. Only $A$ and $P$ do. Once either is gone, no operation here can restore it.

Give us two more originals, another $A$ and another $P$. We can now make two tables. Use one on $Q$ as before. For the other we have

$$
(55,55)+(30,55)=(85,110)\longrightarrow(195,110).
$$

The second 195 goes on the left. We can also get there by joining $A$ to $E$. The result $(51,89)$ is stopped on 51 and can join $P$.

$$
(51,89)+(34,21)=(85,110)\longrightarrow(195,110).
$$

We have a choice for each visitor. Here are three accounts of the first meeting in each group. In each case we join the third slip to the result and make the addition before going on to the next group.[^double_delivery]

| First pair for $Q$ | First pair for $E$ | Tables used |
|---|---|---:|
| $P+Q$ | $A+E$ | 0 |
| $A+P$ | $A+E$ | 1 |
| $A+P$ | $A+P$ | 2 |

Every line says 195 twice. Every line leaves $(110,195)$ and $(195,110)$. There were four slips of total 55. A third use would have required six. **Every count still possible on the evidence of the opening stock is still possible after we have heard and received the work.**

<!-- page break -->

## What the count leaves out

We can do the accounting at any positive address $e$. Start with positive entries and require each slip to total at least $e$. We may have tables to start with. Give one credit to each slip totalling $e$ and two to each table $(e,e)$. Give everything else zero.

Making the table transfers two credits to one slip. Joining that table to anything else gives a total greater than $2e$. It spends at least two credits. No other join can increase the credit on the desk. An ordinary move leaves no credit on the slip it changes.

If we began with $c$ credits, have used a table at this address $n$ times and have $r$ credits left, then

$$
2n+r\le c.
$$

For our four slips $c=2$. For the six slips $c=4$. The calculation works even if we let every unequal slip move and any two slips join. It uses the fact that the inputs go away and that nothing else comes in.

There is a reason to keep the two entries on a slip. Give Alice's slip to both of us in place of our original pair. Put $E$ and $Q$ back on the desk. We still have two credits. Try to put them together.

$$
(21,34)+(21,34)=(42,68).
$$

We have lost the only opportunity to make a table at 55. In fact we had lost it before we started. Those were the only slips of total 55 and their left entries added to 42.

I did this count looking at the opening stock. I have given nobody in the room a counter. Suppose I owe you two separate additions and you cannot see my desk. I send you two reports of 195.

If every new report had to cost me a separate use of the table, you could put a limit on how many I could send.[^opening_credit] We have seen that I can say 195 twice without going near the table. And once you have a report of 195, the figures on it cannot tell you whether the next report is a copy.

Can we arrange for the thing that reaches your hand on the first addition to be something I must give up to make the second?

The [five histories](https://github.com/Protonk/swirl/blob/main/notes/fifty-five/README.md) give the operations in order and the stock after each operation.

<!-- page break -->

## What it costs to come back

Suppose Alice has heard two people say 195. She would like to know whether she can count on their having made two additions. She has a way to ask them for more than their word. She can ask them to send her the slips so that she can go on with the work.

Start those two people with $(110,85)$ and $(85,110)$. Give them nothing else. Here is what each can do before the slips meet. The arrows may come in any order that respects the order on each line.

$$
(110,85)\longrightarrow(110,195)\longrightarrow(305,195)
$$

$$
(85,110)\longrightarrow(195,110)\longrightarrow(195,305)
$$

They can send Alice the slips after saying 195 and let her do the next additions. Whoever does the work, neither slip can join until it stops on 195 after saying 305. If Alice gets as far as a single slip, both lines must have been worked through. A second account of the first addition would have furnished her with nothing to add to the first slip.

$$
(305,195)+(195,305)=(500,500).
$$

Admit a visitor carrying $(500,300)$. The visitor fits at 500, since $250<300<500$.

$$
(500,500)+(500,300)=(1000,800)\longrightarrow(1000,1800).
$$

I have been keeping the visitor away until Alice was ready. What happens if I give up that privilege? The visitor can meet the first stopped slip. Their sum stops on 495 and can meet the other one.[^return_post]

$$
(305,195)+(500,300)=(805,495)
$$

$$
(805,495)+(195,305)=(1000,800)\longrightarrow(1000,1800).
$$

We have lost the table again. We can even keep the order of the spoken words. Both times we can say 195, 305, 195, 305, 1800. This time I want to know whether we have lost the second 195.

<!-- page break -->

## What 1800 can tell Alice

**If Alice herself makes the addition that says 1800, at least two additions of 195 have already taken place.** She need never have heard them.

We can start with any number of $(110,85)$, $(85,110)$ and $(500,300)$. The visitors can be in the room from the beginning. Alice needs to know which kinds of slip can be there, that each operation replaces what it uses and that nothing else enters. She needs no list of the people or their arrivals.

Follow the work that went into her slip. We can stop following any slip whose total has gone past 1800. Nothing we can do to it will bring its total down.

Without saying 195 we can put two visitors together. They make $(1000,600)$, stopped on 600. A third visitor would take their total past 1800. Each of the two other kinds of slip has to say 195 before it can do anything else.

Allow one 195. The slip that paid for it has one more addition, 305, before it can meet anybody. Its total is then 500. Two visitors would put it over our limit. With one visitor there are two possibilities.

$$
(305,195)+(500,300)=(805,495)
$$

$$
(195,305)+(500,300)=(695,605)
$$

The first is stopped. The second can say 1300, leaving $(695,1300)$, whose total is 1995. Taking another visitor would cost 800 more, already too much. Neither way reaches a total of 1800. We have exhausted what can go into Alice's addition at the cost of at most one 195.

Those two earlier additions must have used different originals. A move raises the total. A join of even the two lightest slips starts at 390. Once a slip of total 195 has been spent, there is no way here to make another.

Let me put $(1000,800)$ on the desk to start with. Alice can say 1800. Nobody need ever have said 195.[^supplied]

Alice has learned something about two earlier additions without learning whether there was a table between them and her own. She has also acquired a reason to ask where the paper came from.

[Replay the meetings](https://github.com/Protonk/swirl/blob/main/notes/return-post/README.md) with the visitor on either side of the first join.

<!-- page break -->

## Another table

In *The Conditions of a Calculation* we left three slips $X=(6,7)$, $Y=(4,3)$ and $Z=(6,10)$ on a desk. Join $X$ and $Z$ to get $(12,17)$, then join $Y$. We can say 36 and 56 in succession and stop on $(36,56)$.

Give a new visitor two stopped slips of her own, $(21,35)$ and $(35,21)$. She can join them before coming to the desk. Our slip fits the table she brings.

$$
(56,56)+(36,56)=(92,112)\longrightarrow(204,112)
$$

Now let her bring the two slips separately. She can join the first to ours and get $(57,91)$, stopped on 57. Join the second and we have $(92,112)$ again. We have used all five slips and said 36, 56 and 204 without making a table at 56. Whoever takes the result can say 316 and stop on $(204,316)$.

This is our difficulty at 55 all over again. Even the numbers we said and the paper we handed over leave open whether we spent the table.

But let the visitor meet $X$ before we get to either 36 or 56. She joins her first slip to $X$ and then uses her other one.

$$
(6,7)+(21,35)=(27,42)
$$

$$
(27,42)+(35,21)=(62,63)\longrightarrow(125,63)
$$

She has said 125. She can now join $Z$ and say 204.

$$
(125,63)+(6,10)=(131,73)\longrightarrow(131,204)
$$

Nobody has used $Y$. If I collect the actual result of 204 and make the next addition on it, this time I say 335 and stop on $(335,204)$. Then $Y$ can join it. On the earlier routes my next call was 316.[^another_table]

I can do something with $(204,316)$ that I did with $(36,56)$. Give the next visitor $(3,313)$ and $(313,3)$. She can make a table at 316.

$$
(204,316)+(316,316)=(520,632)
\longrightarrow(1152,632)\longrightarrow(1152,1784)
$$

We have made another guest. We can keep this up for as many visits as we please if I provide a pair of slips for each visitor to join before she arrives.

I know which slips to give them because I have done their additions in advance. How could one traveller equip the next?

[Leave the next traveller some work](https://github.com/Protonk/swirl/blob/main/notes/without-box/README.md) gives the replays and the cost of continuing.

<!-- comparisons -->

[^fit]: Two slips totalling 55 apiece make the table precisely when their left entries add to 55. Alice's slip fits its reverse and fails with another like itself. [Conditions §1](https://github.com/Protonk/swirl/blob/main/papers/the-conditions-of-a-calculation/the-conditions-of-a-calculation.md#a-reason-to-find-something-out) · [Third Zero §3](https://github.com/Protonk/swirl/blob/main/papers/the-third-zero/the-third-zero.md#where-the-payment-goes) · [Rocq](https://github.com/Protonk/swirl/blob/main/formal/Connections.v#L132) · [Lean](https://github.com/Protonk/swirl/blob/main/formal/Swirl/Spend.lean#L144)

[^hidden_use]: Even a receipt giving 195 on the right, both entries after the call and the unused slip fails to decide whether a table was spent. [Conditions §5](https://github.com/Protonk/swirl/blob/main/papers/the-conditions-of-a-calculation/the-conditions-of-a-calculation.md#moving-the-spare) · [Third Zero §2](https://github.com/Protonk/swirl/blob/main/papers/the-third-zero/the-third-zero.md#the-move-already-made) · [Rocq](https://github.com/Protonk/swirl/blob/main/formal/Connections.v#L117) · [Lean](https://github.com/Protonk/swirl/blob/main/formal/Swirl/Spend.lean#L180)

[^double_delivery]: The two 195s can be separate additions. Replacing either route through a table by its alternative leaves both deliveries unchanged. [Conditions §4](https://github.com/Protonk/swirl/blob/main/papers/the-conditions-of-a-calculation/the-conditions-of-a-calculation.md#a-record-of-the-place) · [Third Zero §4](https://github.com/Protonk/swirl/blob/main/papers/the-third-zero/the-third-zero.md#a-number-can-return-twice) · [Rocq](https://github.com/Protonk/swirl/blob/main/formal/Connections.v#L127) · [Lean](https://github.com/Protonk/swirl/blob/main/formal/Swirl/Spend.lean#L175)

[^opening_credit]: If each fresh report costs a separate table use and each use costs two credits, four credits cannot pay for three fresh reports. [Conditions §1](https://github.com/Protonk/swirl/blob/main/papers/the-conditions-of-a-calculation/the-conditions-of-a-calculation.md#a-reason-to-find-something-out) · [Third Zero §1](https://github.com/Protonk/swirl/blob/main/papers/the-third-zero/the-third-zero.md#two-hands-three-zeros) · [Rocq](https://github.com/Protonk/swirl/blob/main/formal/Connections.v#L109) · [Lean](https://github.com/Protonk/swirl/blob/main/formal/Swirl/Listening.lean#L57)

[^return_post]: The visitor brings both pairs to a call of 1800. When it meets the right return first, the same (1000,800) is possible without a table at 500. [Conditions §6](https://github.com/Protonk/swirl/blob/main/papers/the-conditions-of-a-calculation/the-conditions-of-a-calculation.md#in-alices-hand) · [Third Zero §5](https://github.com/Protonk/swirl/blob/main/papers/the-third-zero/the-third-zero.md#one-more-zero) · [Rocq](https://github.com/Protonk/swirl/blob/main/formal/Connections.v#L164) · [Lean](https://github.com/Protonk/swirl/blob/main/formal/Swirl/Before.lean#L154)

[^supplied]: Supply (1000,800) ready-made. Every test of that slip gives the same answer, even the experiment that goes on to earn the third zero at 4608. [Conditions §6](https://github.com/Protonk/swirl/blob/main/papers/the-conditions-of-a-calculation/the-conditions-of-a-calculation.md#in-alices-hand) · [Third Zero §5](https://github.com/Protonk/swirl/blob/main/papers/the-third-zero/the-third-zero.md#one-more-zero) · [Rocq](https://github.com/Protonk/swirl/blob/main/formal/Connections.v#L225) · [Lean](https://github.com/Protonk/swirl/blob/main/formal/Swirl/Before.lean#L115)

[^another_table]: The test after 36 works after 204. An odd next sum identifies the delivery with an original left over. An even sum leaves open whether a table was made. [Conditions §7](https://github.com/Protonk/swirl/blob/main/papers/the-conditions-of-a-calculation/the-conditions-of-a-calculation.md#one-more-addition) · [Third Zero §7](https://github.com/Protonk/swirl/blob/main/papers/the-third-zero/the-third-zero.md#if-the-box-is-already-full) · [Rocq](https://github.com/Protonk/swirl/blob/main/formal/Connections.v#L317) · [Lean](https://github.com/Protonk/swirl/blob/main/formal/Swirl/Delivery.lean#L107)
