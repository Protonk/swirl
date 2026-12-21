# Come at eight

> What can a succession of meetings accomplish that no participant in those meetings ever accomplishes?

[**Play together**](../figures/meetings.html) · [The two slips](AFTER-YOU.md) · [Fable’s visit](../reports/fable-06/README.md) · [Who went round?](../growth/LAP.md)

You have three copies of `(3,5)` and one of `(5,3)`. Call them **R** and **L** according to which entry is larger. I put `(8,8)` on the table. I can make it by joining two more openings.

Move any free slip. Replace its smaller entry by the sum and say the number you write. **When you say the number on a table, sit down.** At the second arrival join both guests and the table, adding the three left entries and the three right entries. Spend all three slips. An equal result serves as a new table. An unequal result is free to move.

This is [Fable’s rule](../reports/fable-06/README.md#a-table-for-two). We supply contact by number, a seat that holds the first arrival, and one table at most at each address. We assume a free slip eventually gets another move. You can make me wait as long as you like. We use no dates or turns of a clock.

**I put a second table at 456 and send one guest to it. You decide who gets to eight first.** I can hear exactly one number, the first replacement made by the slip leaving my table. Can I tell whether your first pair were alike?

## Who made the road?

Everyone starts by saying eight. Try both orders.

~~~text
R R       (8,5) + (8,5) + (8,8) = (24,18)     says 42
R L       (8,5) + (5,8) + (8,8) = (21,21)     waits
~~~

In the second game nobody says 21 at the meeting. Yet we have a table there.

The two seats went to the first two travellers to say eight. Neither of the others has said it yet. Both will say 8, 13 and 21.

~~~text
R R       (21,13) + (21,13) + (21,21) = (63,47)     says 110
~~~

A [guest for 113](../reports/fable-06/README.md#too-early) could come too early. Here the guests have to pass through the number where the table is made. The race for the two seats ensures the losing travellers are still upstream.

## What survives a meeting?

Give us a larger stock of openings. The tables can go on

~~~text
8  →  21  →  55  →  144  →  377  →  …
~~~

Take $F_0=0$ and $F_1=1$. At table $e=F_n$, with $n=6,8,10,\ldots$, put $y=F_{n-1}$. A bare opening writes successive Fibonacci numbers and exchanges its larger side at every move. R arrives as $(e,y)$, L as $(y,e)$. An opposite pair puts $2e+y=F_{n+2}$ in each column. Again every remaining traveller has yet to say $e$, so none can miss the next table. Induct from eight.

An alike pair releases $(3e,e+2y)$ or its reflection. We will call this the **exit**. Its first replacement is $2F_{n+2}$, strictly between $F_{n+3}$ and $F_{n+4}$. The unspent travellers continue saying Fibonacci numbers. An investigator who hears the first departure from their sequence can count every previous meeting. The traveller responsible for the sound attended just the last one.

**Can I tell who sat down first?** At eight, reverse RL to LR. The slip held in the first seat changes. After the second arrival the complete table and all remaining slips agree. The words agree too. Let the two arrivals take their trips one at a time and reverse either pair at will. With $d$ opposite pairs there are $2^d$ possible records of which side sat first, all giving the same spoken numbers and the same final state. No experiment begun on that state can recover the choices. We have allowed no separate receipt or name on the seat. This is one lost binary choice per opposite pair, with no probability law on the orders.

There can also be a last table with no answer. Take two R and two L. RL followed by LR leaves `(55,55)` with nobody coming. One extra traveller could sit there forever. The referee can count the free slips. A listener cannot use a long pause as that count.

## What I hear at 456

Let the two possible exits of the four-traveller game work alone.

~~~text
(24,18)    42    66   108   174   282   456
(63,47)               110   173   283   456
~~~

I can make my guest by rehearsing the first exit with spare openings. Take five further steps from `(24,18)` and stop at `(174,282)`. Two more copies of the rehearsal, one reflected, join to make `(456,456)`. All that preparation takes place before you play.

My guest says 456. Either of us can arrive first. Here is the entire reading.

| Your arrival | My arrival | Leaving my table | I hear |
|---|---|---|---:|
| (456,282) | (456,282) | (1368,1020) | **2388** |
| (456,283) | (456,282) | (1368,1021) | **2389** |

I get the number at my own table by keeping contact through the next replacement. I need no record of any other move. Even that listening can be dispensed with. Put a table at each of 2388 and 2389, with helpers `(1193,1195)` and `(1193,1196)` respectively. Only one of the helpers will get up. The one-unit difference has decided which calculation continues.

Try turning my guest around. The first result becomes `(1194,1194)`, the second `(1194,1195)`. This costs exactly the same. In one case I have traded a reading for another table.

## Every two roads meet

Choose any two possible numbers of opposite pairs before the exit. Follow the two exits separately. **They will say exactly one number in common. No three distinct exits have a common number.** Here “distinct” counts different depths. Reflections at a given depth always say the same words.

| Opposite pairs | First word | In common with 0 | With 1 | With 2 |
|---:|---:|---:|---:|---:|
| 0 | 42 | — | 456 | 1194 |
| 1 | 110 | 456 | — | 3129 |
| 2 | 288 | 1194 | 3129 | — |

This is a map of possible journeys. Each play of the game has only one exit. To make two of those calculations actually meet, we must supply the other one, as I did at 456.

<details>
<summary>Why the crossing is unique</summary>

Let $W(n,k)$ be the $k$th replacement after an exit at $F_n$, starting at $k=1$. The first word is twice $F_{n+2}$ and the second adds $3F_n$. Subsequent words add the previous two. Thus

$$
W(n,k)=2F_{n+2}F_k+3F_n F_{k-1}
       =2F_{n+k}+F_n F_{k+2}.
$$

The second expression follows by expanding $F_{n+k}=F_{n+1}F_k+F_n F_{k-1}$. By checking the first two words and adding successive inequalities,

$$
 F_{n+k+2}<W(n,k)<F_{n+k+3}.
$$

Equal words must therefore have the same $n+k$. On that diagonal write the two products as $F_n F_{b+d}$ and $F_{n+d}F_b$ with $d>0$. Their difference is

$$
 F_d (F_n F_{b-1}-F_{n-1}F_b).
$$

The bracket vanishes only for $n=b$. Indeed successive Fibonacci numbers are coprime by repeated subtraction and the pairs here have indices at least three. Equal ratios force equal pairs. So the two indices in the product must exchange places. For exits $n<m$ the crossing is

$$
 W(n,m-2)=W(m,n-2)=2F_{n+m-2}+F_n F_m .
$$

There are just those two places. The entries carried alongside the common number differ by $F_{m-n}$. Subtract the preceding words and use $F_m F_{n-1}-F_n F_{m-1}=F_{m-n}$ for even $n$, obtained by stepping both indices down together, reversing the sign at each step.

</details>

## Give me one number

With six travellers the table at 456 alone will miss the exit that says 288. I want to keep just one listening place. For four R and two L, try this arrangement. Give each of the four tables its own helper before the start. Its first move says the table number.

| Table | Send this helper | What arrives from the road | Next word after the join |
|---:|---|---|---:|
| 738 | (329,409) | (456,738) or its reflection | 3817 |
| 739 | (334,405) | (456,739) or its reflection | 3817 |
| 741 | (341,400) | (453,741) or its reflection | 3817 |
| **3817** | **(1907,1910)** | **One of the three results, after its move** | **My reading** |

At 3817 I get 19110 for an immediate RR, 19392 for LL, 19112 for one opposite pair then RR, and 19113 for two opposite pairs then RR. Try to get LL after one opposite pair with this stock.

A listener who knows a bound $D$ on the number of opposite pairs can do this for **every** exit through that bound. The price in this construction is $D+1$ tables on the way and one at the listener, a helper at each, and integers that grow with the bound. The helpers face a known way, so I can also identify the side of the alike pair. [Construction and costs](MEETINGS-READER.md)

## Can the road turn back?

On our map a turn from the road indexed by $n$ to the road indexed by $m$ would take place at their crossing. To take a later turn to $p$ we would need $p>n$, since the crossings along $m$ occur in order of the other index. Every second index would have to increase. Even granting us those turns, no trip could go round indefinitely.

In play there is a shorter obstruction. Begin with $s$ slips, counting a table and its seated guest separately. Each completed meeting spends three and returns one. There are at most $\lfloor(s-1)/2\rfloor$ meetings for $s>0$. Each move also increases the sum of all the entries by the larger old entry. Joins preserve this sum. Supplying more and more paper could keep us meeting. A finite closed game cannot return to its opening after even one move.

### One change of rule

Let me cut up the result of a tie. I want every unit in each column accounted for. At eight, make this cut instead of leaving the new table at 21.

~~~text
(21,21) = (8,8) + (3,2) + (5,3) + (5,8)
~~~

Put the table at eight back. Let the three free slips move as they please.

~~~text
(3,2) → (3,5) → (8,5)    sits
(5,3) → (5,8)            sits
(5,8) → (13,8) → …       goes on
~~~

The first two meet again. The third has gone past eight. Both seats can be filled again in either order. The short trips add five to the left column and eight to the right. That is exactly the new traveller sent out each time.

Here is a local instruction that gives this cut. Keep the arriving numbers through the tie. With guests $(e,y)$ and $(y,e)$, if $0<2y-e<e-y$, restore the table, let $(y,e)$ go, and divide $(e,y)$ into

$$
(e-y,2y-e) \quad\hbox{and}\quad (y,e-y).
$$

Add the pieces to check both columns. The inequality puts the smaller entry on the right of each. The first piece becomes $(e-y,y)$ and then $(e,y)$. The second becomes $(y,e)$. The departing traveller's next word exceeds $e$. The same arithmetic can recur indefinitely if each free slip eventually moves and no outside guest interferes. There is no bound on the outgoing traffic.

We supplied subtraction, a choice of column, the use of the arrivals at the instant of the join, and permission to make several slips out of one. The whole world still never repeats. The table and the two calculations that keep it going do.

## Replay

~~~sh
python3 -m swirl.meetings
python3 -m swirl.meetings RLRLRR
python3 -m swirl.meetings --orders
python3 -m unittest -v tests.test_meetings
~~~

The [table](../swirl/tables.py) implements Fable’s rule and the optional cut. The [experiment](../swirl/meetings.py) chooses arrivals and prepares the receiver. A word such as `RLRLRR` sends one traveller at a time to the current table. After an exit, bare travellers can make no further contact and the replay follows the result. The [reader](../swirl/dido.py) receives the preparation and one replacement.

The [checks](../tests/test_meetings.py) try all openings through twelve travellers, all relevant interleavings with the helpers at four and six, and both sides at every depth through each bound from zero to 32. The [offline game](../figures/meetings.html) offers three opening stocks. Choose arrivals until a pair agrees, pass the screen, then open the arithmetic. **Cut the tie** plays one addition per click and leaves the departures off the board.

**For the next player.** Take the three rows beginning 42, 110 and 288. You have only two tables and may send one helper to each. Can you find out which row I took from one replacement at your second table?
