# Let somebody say nine

**Prediction before the replay.** I expect the original three slips to
be unable to call nine, however long we play. I will give a hand one
extra slip at rest, (1,1), and one of the original travellers. One join
and one move should let nine be said. If the receiver gets only the
resulting slip in a closed hand, I expect the first new word can mislead
them. I predict two consecutive words from that hand will settle which
operation came first even if the traveller was turned over.

## The first thing we couldn't do

In [the three-slip game](../NINE.md), 5 and 4 can make a nine on the
left of a slip. **Nobody can say nine.** Each slip starts with a total
of seven. A move on a seven writes seven and keeps at least four. Its
new total is at least eleven. Two slips joined together have a total
of at least fourteen. Every piece ever in hand therefore totals seven or
at least eleven.

That argument works for any number of positive slips of total seven
and any finite sequence of the two operations. See
[`seven_gap` and `no_call_nine`](../../formal/Swirl/Nine.lean).
There is no interruption, subdivision or table in that argument.

## Give me a slip that can't move

Add (1,1), the smallest possible positive slip by total. I spend it
and **one** of the travellers. The other two stay out of the hand.

| Begin with (4,3) | Join first | Move first |
| --- | --- | --- |
| After the first act | (5,4) | (4,7) |
| After the other act | (5,9) | (5,8) |
| What the maker said | 9 | 7 |
| What a new hand says | 14, then 23 | 13, then 21 |

In the right-hand game we actually do get to ask **5 + 8 = 13**.
The new hand makes that addition and holds (13,8). Nine has never
been called. In the other game the maker has said nine, at the cost
of changing the answer. No stroke visits every number between its ends.

## A second word

The maker chooses any two positive entries totalling seven. Nobody
tells the listener which ones. They know about the seven, the spare,
one join and one move. They operate the delivered slip under cover,
keep the first word, then make one more move on the very same slip.
They get no report of a previous act, the clock or the dealer's choice.

A 14 alone is inconclusive. Try joining first on (4,3) or moving
first on (5,2). Both listeners say 14. One next says **23**, the
other **22**. What does the second word add to the first?

The larger entry survives the listener's first move. If the maker
joined first, the larger entry delivered is the 9 they wrote.
If the maker moved first, they wrote a 7 and the join increased it
to 8. That is exactly the amount added to the first word to obtain
the second. Turning over the traveller makes no difference.
[Lean checks](../../formal/Swirl/Penny.lean) both orders of all six sevens.
The [reader](../../swirl/dido.py) computes a difference from two heard
words. We grant the listener that arithmetic and a memory for the first
word. The slips have no built-in test for nine.

## Where the seven comes from

Change just one entry of the opening. Join first on (5,2), or move
first on (5,3). The makers say 9 and 8 respectively. They hand over
the identical (6,9). The listener hears 15 and 24 in either case and
will continue to agree for every common continuation. The extra one
counterfeits the evidence. Seeing a nine in the second column cannot
settle whether anyone *said* it.

Run `python3 -m swirl.nine` and
`python3 -m unittest -v tests.test_nine_spare` from the root.
The [replay](../../swirl/nine.py) keeps the preparations separate from
the two fresh calls. The listener gets another word only by spending
another move.

Can a supplier make it safe for a stranger to rely on the seven?
Asking the starting slip to say its total spends its first move.
What can the supplier still put into the stranger's hand?
