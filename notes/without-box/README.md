# What can I leave you to do?

I want to learn whether the visitor and Alice's working slip have come together. In [the previous experiment](../complement/README.md#give-up-the-order-of-delivery) I put an empty box at the exit of the holder. A single zero in that box settled the question. Who emptied it? What became of the earlier reports still on the way?

## An inherited box

Sandpiper predicted that even a perfect drain would fail. Grant the drain. It discards everything in the box in one operation. Now an old zero arrives.

Assume any finite sequence of old parity marks can still arrive, and new reports can be delayed. For every finite record that might prompt me to announce a meeting, there is a preparation in which I receive that record before the travellers have done anything. In the two-left preparation they can also join their stopped slips silently. Delay their new reports. I can receive the same record after the meeting. The argument covers any finite record, even one I chose to stop reading in response to what I saw. It gives no upper bound on delay and assumes no known limit on the old traffic.

**What can I rescue from the box?** I can reuse its space if I have a physical contact at the holder. An actual addition lodges the new slip with its mark. Taking that mark releases that very slip. I cannot take it twice. Reports in the incoming mail cannot operate this contact. This last distinction is supplied equipment. An empty slot by itself buys no such distinction.

Keep the two released stocks from the earlier trial. The working slip, visitor and possible spare are all within reach. Only their new additions can operate the contact. Now a zero taken at the holder establishes a meeting by [the earlier calculation](../../formal/Swirl/Reach.lean). It leaves me different opportunities.

| Word that made the zero | Slip returned | What can follow on that slip alone |
|---|---|---|
| 12026 | $(7414,12026)$ | 19440 |
| 11780 | $(11780,7251)$ | Already stopped |

Could those very slips make a receptacle of their own by joining to an equal pair? No such table occurs anywhere on either stock. This rules out one construction. It leaves open other ways of making an earlier report harmless.

From the repository root run `python3 -m notes.without-box.inherit`. The [replay](inherit.py) checks 29 prefixes of operations in the first preparation and four in the second, including the two empty prefixes. The [tests](../../tests/test_inherit.py) try every old string through five bits. [Lean](../../formal/Swirl/Inherited.lean) proves the obstruction for arbitrary finite strings and checks the arithmetic through all dead ends. Its search fails if a possible step remains at the depth limit.

## Give away the holder

Dunlin removed the contact and kept the result of the addition. There is a cost even to an honest local reading. Which earlier operations were allowed?

Give the visitor $(3,4)$ access to both spares **before** the first payment. Leave Alice's waiting slip $(2800,1800)$ untouched. The visitor joins $(5,3)$, obtaining $(8,7)$. The words 15 and 23 leave $(23,15)$ stopped. Now the unspent $(3,5)$ gives $(26,20)$, so the visitor says 46 and holds $(26,46)$. All three words were genuine. That even word cannot testify to a meeting with Alice.

A third person can use the actual $(26,46)$. Give them the slip and no reports. They can say 72 and then 118, stopping on $(72,118)$. They cannot recover the visitor's history from that work. Change the supply to $(6,11)$ and $(20,9)$. Their join gives $(26,20)$. The word 46, the slip and all its further additions agree.

Restore the original order. Pay Alice with $(3,5)$ and let her make 4608 first. Now the visitors can still say 15 and 23 but they have no $(3,5)$ left. No continuation of the released stock can say 46. The [replay](alone.py) checks the actual occurrences and explores the remaining operations. [Lean](../../formal/Swirl/Alone.lean) checks the early route with any untouched stock alongside, the later exclusion and the two handoffs.

## A task all three orders can accomplish

Start again with three stopped slips. No marks, reports or clocks.

| Slip | Entries |
|---|---|
| X | $(6,7)$ |
| Y | $(4,3)$ |
| Z | $(6,10)$ |

We predicted that all three first joins would allow someone to say 36. The question for the next traveller is what they can do with the actual slip that said it. In the following table each row runs to the first 36, then makes one more addition on the same slip.

| First join | Work up to 36 | Slip after 36 | Next word | Original still unused |
|---|---|---|---|---|
| X with Y | Table at 10, join Z, say 36 | $(36,20)$ | 56 | None |
| X with Z | $(12,17)$, join Y, say 36 | $(36,20)$ | 56 | None |
| Y with Z | $(10,13)$, say 23 and 36 | $(23,36)$ | 59 | X |

The joins are silent. The table shows the investigator's reconstruction. In the first two rows a second join is the only available step. In the last, Y and Z can keep going until 59. There is no need to authorize a particular first contact for the 36 or the opportunity for one more addition. There is also no guarantee that a legal operation will ever be taken. Stopping the replay at 36 gives nobody a signal to change hands. An actual handoff would have to be arranged.

The [closed Lean census](../../formal/Swirl/Delivery.lean) covers all three orders. A reader of 36 alone cannot tell whether X has been used. Making the next addition on the slip distinguishes that question here. Even the full continuation of the identical first two results cannot distinguish their first joins.

## Make a place for the next addition

Give the next traveller $(21,35)$ and $(35,21)$ within their own reach. Both are stopped. Their join makes $(56,56)$. This table cannot walk or accept arbitrary words. Leave it available to all three originals from the outset. It can join a stopped guest whose larger entry is 56 and whose smaller entry is strictly between 28 and 56. This operation consumes both pieces.

In the first two rows the guest $(36,56)$ arrives. Spending the table makes $(92,112)$, and the traveller can say 204 and 316. On the third route the table remains unused even when X joins after 59 and the resulting slip says 108 and 173. Silence gives the owner no way to tell which situation they are in. A number written in a mailbox cannot spend the table. An old physical $(36,56)$ can. The fit decides what can work here, regardless of its age.

**What did keeping the two pieces together buy us?** We predicted that making them independently available would let the work bypass the table. Sandpiper checked every legal order starting all five slips together, through the first 204 or a dead end. Of 1,087 such histories, 13 reach 204. These counts distinguish choices of actual occurrences and carry no probability law.

* Ten used the table at 56.
* Two joined $(21,35)$ to $(36,56)$, giving $(57,91)$, still stopped. Then $(35,21)$ gave $(92,112)$. The words 36, 56, 204 and the result $(204,112)$ all agree with a table route. No subsequent use of that result can reveal the table.
* One left Y untouched. X joined $(21,35)$, then $(35,21)$, producing $(62,63)$. Calling 125 left $(125,63)$, which could join Z. The result $(131,73)$ said 204. Take the slip and you can say 335. The other deliveries allow 316. Further work can tell these slips apart.

We can build an opportunity for a particular kind of work. We have yet to build a general test for freshness. Even a complete stream of calls can fail to show whether the opportunity was built.

## Can the next traveller do it again?

For the [family in Lean](../../formal/Swirl/Relay.lean), choose $d$ divisible by three and $3d < e < 4d$ with $e$ not divisible by three. Use

$$
X=(2d,e-d),\qquad Y=(e-2d,d),\qquad Z=(2d,e).
$$

The common word is $n=3e+2d$. Joining X to either of the others first leads to $(e+2d,2e)$ after both joins. The next two calls are $n$ and $b=n+2e$. Joining Y to Z gives $(e,e+d)$. The calls are $2e+d$, then $n$, then $b+d$. The exact next words always differ. Their parities agree precisely when $d$ is even. Try $d=6,e=19$ for 69 followed by 107 or 113.

After the first two routes the traveller has $(n,b)$. More generally suppose a stopped guest $(a,b)$ has $0<a<b<2a$, $b>6$ and $b$ is not divisible by three. Give the next traveller two stopped slips which make a table at $b$. The join and the two additions give

$$
(a,b)+(b,b)=(a+b,2b)\longrightarrow(a+3b,2b)\longrightarrow(a+3b,a+5b).
$$

The last slip meets the same requirements. For instance $(36,56)$ gives $(204,316)$. A new table at 316 gives $(1152,1784)$. At every stage $(3,b-3)$ and its reverse are a possible pair of real inputs. The theorem provides a list of supplies for any finite number of stages. The list belongs to whoever provisions the experiment. It does not arrive in the travellers' hands by arithmetic.

### Put them all on the desk

We predicted that the travellers could dispense with the instruction to bring one table at a time. We made tables at 56, 316 and 1784 and gave them all to the same guest $(36,56)$. In [all six arrangements](../../tests/test_without_box_delivery.py) only one operation at a time is possible. The calls are 204, 316, 1152, 1784, 6504 and 10072. Remove the table at 316. The table at 1784 stays on the desk while the traveller stops on $(204,316)$.

The reason extends to any finite list of the required tables with distinct addresses. Tables cannot join one another. They cannot join a moving slip. At a stop only a matching address fits this guest. The next required address $a+5b$ exceeds $b$. See `address`, `walking` and `tables_wait` in [the proof](../../formal/Swirl/Relay.lean). This accounts for the order of use, conditional on continuing to take available operations. The supplier has already chosen the addresses and secured the pieces for each table.

## Replay

Run the three replays and tests from the root.

~~~sh
python3 -m notes.without-box.inherit
python3 -m notes.without-box.alone
python3 -m notes.without-box.delivery
python3 -m unittest tests.test_inherit tests.test_alone tests.test_without_box_delivery -v
~~~

[Python](delivery.py) enumerates the five-slip histories. Lean checks the three original and three preassembled orders, the stated bypass witnesses and the general family. The two Python enumerations use [the same move and join checks](stock.py). Labels stay with the investigator.

**What can the travellers build when nobody supplies the address of the next table?** Try giving the next traveller the work of another calculation in place of the two pieces chosen for them.
