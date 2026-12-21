# Three clocks at one desk

> What if the clock that paid for the last meeting could send for the next one?

Dido gets a ticket when two clocks separate. An extra trip punches a hole. She calls a hole 1 and a plain ticket 0. The first five come through her door.

~~~text
0   0   1   0   1
~~~

She knows the road is fixed short, fixed long, or changes length whenever somebody pays. She has never seen it. Which arrangements can she rule out? What will she learn when the sixth ticket comes?

[Play at the waiting door](../figures/three-clocks/index.html?raw=1). Open the saved HTML file in a browser. You can take the next ticket, call the road or lift the cover. The first deal uses the two openings below. **Deal again** draws from all eight settings, both starting roads and both positions of the lock.

## Three coins

Put A and B on the table, in that order. Keep C in your hand. Give each any face you please.

1. If the two on the table differ, the first pays on a short road and the second on a long one. Turn the payer over. Punch the ticket. If the road is free to move, change it now.
2. The coins on the table agree. Turn both over. Give Dido the ticket.
3. Leave the payer on the table. When neither paid, leave the second one. Bring the waiting coin in on the right. Take the remaining coin into your hand.

Give A and B heads, C tails. Start short. Play five times with the road locked, then five from the same start with the road free. Write down who was at the table as well as the tickets. **Cover both columns of names before deciding what Dido can tell.**

<details>
<summary>Turn over the sixth ticket</summary>

| Opening in ABC order | Road | First five | Sixth | First six meetings |
| --- | --- | --- | --- | --- |
| `++-` | Fixed short | `00101` | 0 | AB, BC, CA, CB, BA, BC |
| `++-` | Moving from short | `00101` | 1 | AB, BC, CA, CB, BA, AC |

The names first differ at meeting six. The change in the road already mattered at meeting five. Each post needed an extra trip. The two posts charged different clocks.

</details>

## Open the cover

The coins let us rehearse the rule. Now give the clocks something to do.

A clock has three switches in a circle. Put a letter between unlike digits. A switch with a letter coming in and a vacancy going out copies its predecessor. The letter goes forward one place, the vacancy back one. Number the switches 0, 1, 2 in the direction of travel. The cut lies between 2 and 0.

~~~text
                   2       1       0
first opening    101  →  100  →  110  →  010
other opening    010  →  011  →  001  →  101
~~~

The columns of letters agree throughout. We write `+` for the held setting `101` and `−` for `010`. Each trip of the vacancy turns a coin over.

Join two clocks by exchanging the links across their cuts. With unlike openings the new circle reads `101010` or `010101`. There are six letters and nowhere to go. With like openings there are four letters and two vacancies. This is [Underhand, §§12–15, in particular Table 13][underhand]. We use the very same [copy operation](../growth/callers.py) as [Four letters home](../growth/CALLERS.md).

### How does the desk know when to separate them?

Give switch 2 on each participating clock a permission it can spend once. Put a return wire at each switch 0. Its own change sends a receipt. The other changes need no wire. Begin each release with the corresponding receipt latches clear.

On one clock the three changes above are forced. Its receipt holds the answer until the desk uses it. On a joined pair of equal clocks the following dependencies suffice.

* Either 2 can begin. Each 1 needs its own 2 to move first.
* Each 0 needs its own 1 and the other clock’s 2. That other 2 supplies the letter across the cut.
* A second change at a 1 would need a second change at its 2 to clear the way. A second change at a 0 would need another delivery from the far 2. Both permissions have been spent by the time both 0s report.

Every permitted order therefore ends with the two receipts and all six switches reversed. Both cuts are vacant. The desk uncrosses them. [The finite check](../tests/test_universe.py) follows every legal move until none remains, independently of the receipts. There are 18 orders for either common opening.

On a disagreement release just the payer first. Its **separate return** stamps the waiting ticket and operates two switches. One can change the road. The other keeps the payer at the desk for the next meeting. The latter switch begins each meeting pointing to the second seat. Both crossed returns together release the ticket, finish the exchange of seats and start the next post. A plain ticket certifies a completed meeting. Waiting a long time can never issue one.

### Who gets the bill?

Give the desk two receiving doors on a triangle of sides 3, 4 and 6. A turnout chooses which neighbour sends the letters. The straight route has length $d$, either 3 or 4. The other takes $13-d$. Launch both together. Send the first straight arrival directly back for one immediate resend. Give all the letters equal speed and free passage.

| $d$ | First arrival | Second arrival | Third arrival | Extra release if needed |
| --- | --- | --- | --- | --- |
| 3 | Straight at 3 | Straight at 9 | Detour at 10 | First clock |
| 4 | Straight at 4 | Detour at 9 | Straight at 12 | Second clock |

The middle appointment is $\min(3d,13-d)$. It falls at 9 in both plays. The desk knows which door opened. Nobody has to send it a 9. This is the order comparison in [Widdershins, *When, Again?*, sheets 8–9][when]. For the difference between a tick and completion see [*Back Where?*, sheets 1–3][back].

The first arrival operates both contacts of the receiver. The second takes the reading. Put the third letter away before opening a gate. The road used for this meeting has finished its work before a payment can change it.

### An instrument nobody empties

Could we just stretch a lamp across the two cuts? Yes. That gives the coin game a particularly cheap implementation. Here we want a detector whose past can get into today's reading.

Use one heat shear on the periodic box, $u=(0,A\cos x,0)$, in the convention of [Toromi, §4, the heat shear][toromi]. The nonlinear term vanishes since the velocity points along $y$ and the field is independent of $y$. The Laplacian negates this mode. Give a road unit $\log(2)/3$ units of flow time, so the amplitude after $t$ road units is $2^{-t/3}A$.

At the first arrival, each held end adds one unit of this mode with its own sign. Both contacts use the same spatial phase and polarity. The receiver measures only speed at $x=0$ at the second arrival. It lights above $2/7$. A light authorizes the direct join. Darkness calls for the extra release. The desk has neither a signed reading nor access to the two ends as a pair.

Here is the allowance for everything still moving.

1. Start cold. Between successive first arrivals at least nine road units elapse, even if the switches are arbitrarily fast. The earliest next launch must wait for the third arrival and then the next straight leg. The old amplitude shrinks by at least a factor of eight.
2. If the magnitude just before a contact is at most $2/7$, after both contributions it is at most $2+2/7$. At the next contact it is again at most $(2+2/7)/8=2/7$.
3. The exposure comes five or six units after preparation. The factor left lies between $1/4$ and $1/2$. Opposite contributions cancel, leaving speed at most $1/7$. Like contributions give speed at least $(2-2/7)/4=3/7$.

Any absolute meter error strictly below $1/7$ preserves the decision, however long the game runs. The [integer receiver](../swirl/universe/shear.py) keeps an outward enclosure in billionths. For $t=3k+r$ it divides by $2^k$ and brackets $2^{-r/3}$ by cubing the endpoints. A straddling interval earns no decision. The [player](../figures/three-clocks/index.html) shows the lower bound and uses the verdict made before display rounding.

We supplied the couplings, common phase, one-mode evolution and relative speed of heat and mail. Each new contact is an input to the flow. We have borrowed Toromi’s practice of carrying the remainder across a join. Its lifetime observable is a different measurement. Here all the unforced stretches are elementary global solutions.

**Try slower mail.** Start with `++-`, cold, on the short road. Take three units to travel each unit of length. The same doors open in the same order. The exposure now comes 18 units after contact. The speed is $2/64=1/32$. The desk calls for a payment between clocks that already agreed. It joins `010` to `101`. Dido gets no ticket. The investigator can see why.

## A meeting appoints a meeting

Hold the road fixed and first supply the order AB, BC, CA. Start at `+-+`. If A pays, the separated pair is `++`. If B pays, it is `−−`. Every disagreement lamp on the two clocks can give the same answer. Put B with C, which has kept its original face. Only the second post needs another payment.

Now give the appointment to the return wire. Put the payer first next time, with the waiting clock second. If there was no payment, the old second goes first. Unlock the road. Play `+-+` with the short road first.

| Pair | ABC before | Direct | Who paid | Copies | ABC after | Next |
| --- | --- | ---: | --- | ---: | --- | --- |
| AB | `+-+` | 3 | A | 9 | `+++` | AC |
| AC | `+++` | 4 | — | 6 | `-+-` | CB |
| CB | `-+-` | 4 | B | 9 | `-++` | BA |
| BA | `-++` | 3 | B | 9 | `+++` | BC |
| BC | `+++` | 4 | — | 6 | `+--` | CA |
| CA | `+--` | 4 | A | 9 | `+-+` | AB |

Each ordered pair met once. We spent 48 switch copies. The count excludes the couriers, contacts, latches and turnout. We supplied the first pair, a distinction between the two seats and a place for the spare. The [post](../swirl/universe/post.py) has no table of future meetings.

### Six for the clocks, three for the tickets

After any split, the new first and the new waiting clock agree. They just came apart. The new second kept its old setting. From now on a plain ticket forces a payment at the following meeting. On a payment both clocks finish showing the payer’s **old** face. A payment by the first therefore gives a plain ticket next. A payment by the second gives another payment.

Write $S$ or $L$ for the road at departure, followed by the ticket issued. The moving road now has just these transitions.

~~~text
S0 → S1 → L0 → L1
      ↑_________|
~~~

After at most two opening tickets the cycle is in force. Over its three meetings the seat order changes by one transposition and two cyclic shifts. Together they exchange two names. Write any three different names over A, B, C in the table and start at the corresponding phase. Six meetings visit all six ordered pairs. Reversing all faces changes no decision.

**Has the world come home?** In the printed replay each copy takes one unit. From the displayed opening the first three meetings take $19+18+21=58$ units. Only the second puts a nonzero sum into the receiver, at time $19+4=23$. The same contributions recur every three meetings. Write $q=2^{-1/3}$. At successive three-meeting boundaries the actual signed amplitude obeys

$$
A_{j+1}=q^{58} A_j + 2q^{35}.
$$

From zero it increases strictly toward $2q^{35}/(1-q^{58})$. At every mechanical homecoming the heat is different. The stored bounds have finite precision. The strict inequality comes from the recurrence.

## What reaches the waiting door?

Give [Dido](../swirl/dido.py) only the ordered punches on completed tickets. No letter dates, door names, identities, switch digits or view of the receiver. Her loss is one for naming the wrong installation and zero for naming it correctly. Require success on every opening.

Throw away the first two tickets. The next four settle it.

| Last four | Road |
| --- | --- |
| `0101` or `1010` | Fixed short |
| `1111` | Fixed long |
| `1011`, `0110` or `1101` | Moving |

The two fixed roads follow by keeping the same payer rule in the preceding argument. The two histories at the beginning rule out five. The answer survives disconnecting the return wire from the seats and always using AB, BC, CA. Thus the tickets can establish that the road changed while leaving the appointment mechanism open.

## The fifteenth ticket

Give Dido a box that closes after $n$ tickets from launch. She can count the punches only once. We tell her the capacity. No order survives.

With fifteen places she can always name the road. Give her a sixteenth place and she may lose the answer.

~~~text
Fixed short, +--      110101010101010 | 1
Moving from 3, ++-    001011011011011 | 0
~~~

Eight against nine at fifteen. Nine apiece at sixteen. If she could keep the first count and then add a ticket, she could keep the old verdict too.

For $n\ge2$ the possible totals are every integer in the respective intervals.

| Installation | Least | Greatest |
| --- | ---: | ---: |
| Fixed short | $\lfloor(n-1)/2\rfloor$ | $\lfloor n/2\rfloor+1$ |
| Fixed long | $n-2$ | $n$ |
| Moving | $\lfloor 2n/3\rfloor-1$ | $\lfloor 2n/3\rfloor+1$ |

Check lengths 2 through 7 across the eight faces, two starting roads and two lock positions. From the third ticket on, every six consecutive tickets add exactly 3, 6 or 4 respectively. This proves the table by translation. The [finite check](../tests/test_universe.py) also compares every possible count through 30 tickets. The first separation is at 15. All lengths from 17 on work, since 17 through 22 separate and both gaps increase on adding six.

This gives the old [endpoint question](NOTEBOOK.md) a new count. For example, writing $P_n$ for the number of punches on the moving road, $P_n-2n/3$ stays bounded. A single box can hide the order of every payment.

## Replay

From the root with Python and the standard library, try

~~~sh
python3 -m swirl.universe
python3 -m swirl.universe --opening=++- --trace --turns 3
python3 -m swirl.universe --direct 4 --locked --cycle
python3 -m swirl.universe --opening=++- --pace 3
python3 -m swirl.universe --tally
python3 -m unittest -v tests.test_universe
~~~

In the [single-file player](../figures/three-clocks/index.html) choose **Under the cover**, then **Try all six pairs**. Select a meeting or step one event at a time. The sleep between browser frames is for the reader. The program takes the least eligible switch in the written row. Rebuild with `python3 -m swirl.universe.press`. The [printer](../swirl/universe/press.py) plays twelve meetings for each of 64 settings, including both ways of handing on the appointment. The observer receives only the tickets. The investigator can [change the order of copies](../swirl/universe/rings.py) or let the post run longer.

**For the next player.** Take the six tickets out of the box. Let a letter carry one mark each time it comes back to a particular clock. Can the owner of that clock alone tell whether the road is moving? Decide first which of the two returns the letter rides.

[underhand]: https://github.com/Protonk/underhand/blob/c69eaa2eb7c180082600a93f8e328518caab34f1/paper/one-bit-is-all-you-need-and-you-aint-got-it.md
[when]: https://github.com/Protonk/widdershins/blob/82939e6ed4f86fb5c4df3985f94eec694b41100f/papers/when-again/when-again.md
[back]: https://github.com/Protonk/widdershins/blob/82939e6ed4f86fb5c4df3985f94eec694b41100f/papers/back-where/back-where.pdf
[toromi]: https://github.com/Protonk/toromi/blob/21497d2c5f175259ac7baea1776362e619e45592/paper/lifetime-observable.rst
