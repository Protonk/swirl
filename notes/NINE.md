# Did we pass nine?

[Play the paper](https://protonk.github.io/swirl/nine/) · [Make your own hand](https://protonk.github.io/swirl/nine/#hand) · [Take a blind deal](https://protonk.github.io/swirl/nine/#listen)

Take 5 + 8. We know what to write at the end. Did we pass nine on the way?

Put the numbers 5, 4 and 4 down the left sides of three slips. Join
5 and 4 first and you write nine. Join 4 and 4 first and you write
eight. Either way the last addition gives thirteen. What can we
leave for somebody who missed the first one?

**Try one change.** Let the first pair move once before the last join.
Both ways say fourteen. A listener making one fresh move at the end
now hears thirty or twenty-nine. There is a price. The right entry we
promised to deliver has changed.

## What the hands can do

Each slip has two positive entries. **Move** replaces the smaller by
the sum and says that sum. Equal entries rest. **Join** spends two
slips already in the same hand, adding left to left and right to right.
It says nothing. In particular, the two fours here are entries on
different slips. A single slip (4,4) could never make the move to eight.

The dealer supplies the material, which hands meet and when to pass
a slip. The question is whether the result can carry a distinction
to a new hand. The dealer's list of instructions stays behind. There
is no common clock, automatic appointment at a matching number, or
way to inspect a neighbour. A listener can operate the slip under
cover and hear only the words of their own moves. We supply that
local hearing and any stated capacity to remember it.

Writing a nine, saying nine, and meeting someone who could receive
it are three different achievements. A smaller entry can be replaced
by thirteen in one move. No smaller steps along a ruler are supplied.

**Prediction before checking.** Joining all three opening slips without
an intervening move should always make (13,8). I expect a move after the
first join to distinguish the two sorts of first pair by the final
call, at the cost of changing the delivered slip. I expect a second
independently paid trio can keep the original product exact and supply
a witness if a shared controller actually chooses the same first pair
on both trios. Without that controller, its witness should tell us
only what happened to the second trio.

## The fixed stock

Give the constructor three separate slips A=(5,2), B=(4,3), C=(4,3).
Pick two, join them, optionally make one legal move on the joined slip,
then join the remaining slip. A join consumes both inputs. A move changes
its input. Hand the resulting single slip to the receiver, who makes
one fresh move and keeps only its word as the receipt.

The investigator watches all three possible first-pair choices.

| First pair | Intermediate | Optional word | After optional move | Handed over | Fresh word | Receiver's new slip |
| --- | --- | --- | --- | --- | ---: | --- |
| A,B | (9,5) | none | (9,5) | (13,8) | 21 | (13,21) |
| A,C | (9,5) | none | (9,5) | (13,8) | 21 | (13,21) |
| B,C | (8,6) | none | (8,6) | (13,8) | 21 | (13,21) |
| A,B | (9,5) | 14 | (9,14) | (13,17) | 30 | (30,17) |
| A,C | (9,5) | 14 | (9,14) | (13,17) | 30 | (30,17) |
| B,C | (8,6) | 14 | (8,14) | (13,16) | 29 | (29,16) |

All first joins have sum 14. If the constructor moves, the left entry
is retained and added to the right column. The difference between the
fresh word and the promised starting total 21 gives 9 or 8. This is
a witness of the first pair's larger entry, given the stated construction
rule. It cannot distinguish B from C. The interim word 14 is identical
in both cases and the receiver does not hear it.

Making (13,8) exactly requires omitting the intermediate move, since
all additions increase one positive column and the fixed stock already
sums to (13,8). Every such history hands over exactly the same slip.
No sequence of further moves on that slip alone can distinguish the
first-pair choices. This rules out the single-stock exact-product
and witness construction using the stated joins, optional move and
single handed-over slip. Even the first fresh call changes the exact
product, so keeping it untouched also rules out sounding it directly.

## What could fool us?

[The listener's objection](nine/README.md) gives the stranger [a thirty](https://protonk.github.io/swirl/nine/#rival/early)
without ever having written a nine. The same three slips suffice if
the two travellers move separately before the first join.

## Pay for another trio

Prepare a second physical A,B,C stock, costing three more slips with
columns (13,8). A controller chooses the first two inputs in each trio.
Give the first trio two joins and no intervening move, preserving the
exact product. Give the second trio the same two joins but make one
intervening move, and hand the witness to the receiver for its own
fresh move. The total price is six initial slips, four joins, one
intermediate addition, one fresh addition, and two handoffs. The
product stays (13,8). The consumed witness becomes (30,17) or
(29,16). No slip is copied during the construction.

With the additional grant that the controller uses the identical
first-pair instruction on both stocks, a witness word 30 distinguishes
a product formed by A with B or C first from word 29, where B and C
were joined first. The witness has measured a consequence of the
common routing decision. The exact product itself carries no evidence
of that decision.

Let the two routing choices be independent and the grant fails.
Join A,B first in the product and A,B first in the witness, or B,C
first in the product and A,B first in the witness. Both hand over
(13,8) and return 30. Thus the extra physical stock alone cannot
certify the exact product's first join. The controller's two prior
routing instructions must be accounted for.

Next, try to build a physical coupling that forces those instructions
to agree without keeping a hidden copy of the order.

Replay with `python3 -m swirl.nine` and check with
`python3 -m unittest -v tests.test_nine`. The investigator's report
retains intermediate slips, the interim word and the preparation.
The receiver operates the slip under cover. Only the fresh word enters the record.

## What the rules buy us

The [small Lean account](../formal/Swirl/Nine.lean) imports only the
slip definitions. Each leaf spends a separate occurrence. A join uses
the two lists of materials together. A successful move strictly increases
one column. For every such successful plan the original two column totals
survive exactly if it uses no moves. A fixed continuation given the
same slip or the same failure has no other input with which to tell
the runs apart.

[Let somebody say nine](nine/penny.md). With any number of the original
sevens, no move can ever say nine. What could a single slip at rest
possibly do about that?

Try [both orders on the same traveller](https://protonk.github.io/swirl/nine/#spare/same).
Then [change one traveller](https://protonk.github.io/swirl/nine/#spare/twice)
and hear fourteen on both hands. What would you have to promise
before somebody could trust the second word?

The [workbench](https://protonk.github.io/swirl/nine/#hand/s) holds up to
24 actions. Its links include the choices the maker made. A blind deal
has no record of the preparation in its address.
The optional help tries both orders on all six sevens and keeps those
consistent with the words received so far. That calculation and the
written record are supplied to the player. A blind hand stays with this
page when its dialog closes, including after the second word or reveal.
**Fresh deal** replaces it. Reloading the page or opening a shared
listening address in a new tab starts a new hand.
