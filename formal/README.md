# What must happen at a table?

Take the two slips (5,3) and (3,5) to table 13. All three machines call
8, 8, 13, 13. Now [ask for one more call](../notes/MEETING-RULES.md).
The arithmetic determines the stock at the meeting. The way the table
spends it can leave silence, 8 or 13. Changing just the order of the
three departures can give 21.

| Question | What Lean establishes | What the experiment supplies |
| --- | --- | --- |
| [Who can sit?](Swirl/Slip.lean) | A positive move can seat exactly the pairs with high entry equal to the address and low entry strictly between half the address and the address. | The starting paper. A free traveller need never have sat anywhere. |
| [What can the third zero settle?](Swirl/Third.lean) | Two stages of work yield the same three marks. Smaller tags preserve both parities through all three first joins. Even exact sums can be echoed. | [Two hands](../notes/two-hands/live.md), how contacts release slips and whether descriptions can recur. |
| [How many tables can we spend?](Swirl/Spend.lean) | An upper bound in all finite orders and legal histories with identical stock and speech but different counts. | [Four or six original slips](../notes/fifty-five/README.md), replacement without copies, and the choice of held pairs. |
| [What can leave?](Swirl/Meeting.lean) | Balanced arrivals are oppositely oriented with equal retained entries. All three completions conserve both columns **after** the caller moves, including a waiting queue. | The cut, its domain, and who goes first. A move itself increases stock. |
| [Will the first piece come back?](Swirl/Return.lean) | For a legal arrival and a live first Thirteen piece, the gate is exactly the condition for its second word to equal the old address. | Whether it gets a second move and what it meets on the way. |
| [Can the road skip a move?](Swirl/Passage.lean) | The gate persists along the road. All three routes preserve the stated destinations and sides. A same-side exit keeps calling between consecutive Fibonacci numbers. | Tables at even Fibonacci indices, no other encounters on the way, and a clock for each trip. |
| [Which table answers?](Swirl/Paper.lean) | If all tables lie below every queued sum, every prefix of words agrees for any two such table lists with the same queue. Order can matter at a shared reachable address. | Oldest matching table, Glider releases, append a new table last. |
| [What can be remembered?](Swirl/Contact.lean) | An exact midpoint and clock test, and how a single bit changes on a sequence of visits. Missing a visit cannot set the bit. | Which encounters reach the receiver, the ruler, its phase, and the use of the bit. |

From the repository root run `(cd formal && lake build && lake env lean Audit.lean)`.
The pinned Lean toolchain needs only its standard library. The audit
checks the transitive axiom dependencies of definitions and theorems in
the imported `Swirl` namespace. It allows `propext`, `Quot.sound` and
`Classical.choice`. The examples use kernel reduction.

This library begins with the smaller-to-sum games. Other arithmetic in
the repository includes the [one-bit bell](../welcome/one-bit/Bell.lean)
and the [lens](../growth/lens/Focus.lean). Neither follows from a slip move.

## How little can we give the players?

[Did we pass nine?](../notes/NINE.md) starts again with only
[`Swirl.Slip`](Swirl/Slip.lean). Neither of these clients imports
the tables, roads, receivers or paper clock.

* [Nine](Swirl/Nine.lean) indexes a finite plan by the occurrences it
  spends. A successful delivery matches the two starting columns exactly
  if and only if no move occurred. Two sevens can write a nine inside
  a slip, yet no move from any stock of sevens can call nine.
* [Penny](Swirl/Penny.lean) adds the smallest possible positive spare.
  With one original seven, one join and one move, the receiver can
  recover the order from two more words. A single first word is
  insufficient. The same two words can mislead when the opening
  promise is removed. [The price of a call](../notes/nine/penny.md)

The plan and the dealer's preparations are available to the
investigator. Only a slip changes hands. A dealer, transfer, means of
hearing a word and memory for earlier words are separate grants.

## Did we pass the other three?

Two occurrences start with the same ordered entries. Keep one.
Move the other, hear it, send it out, join it on return and hear two
more moves. [TwoWords](Swirl/TwoWords.lean) proves that the three
calls have equal gaps exactly when transport exchanged the two entries.
It proves the exact exception to getting three calls and exhibits the
counterfeit if a starting slip can be turned independently. The earlier
contact test also requires agreement of the two clock residues. This
listener uses only the spacing of three calls she has heard.

[Reflection](Swirl/Reflection.lean) drops the agreement of the opening
slips. Keep one positive join between the first and second calls, with
no other operations between the three moves. Equal spacing now says
that the column kept in the first move received exactly the amount
erased in that move. Six different erased amounts are compatible
with 13, 34, 55. Every resulting slip can say 89. Even with unlimited
storage, reflecting any of these marks about any other, including
marks already constructed, can never write 89. The obstruction to
writing the next sum holds for every such positive receipt.

[Grip](Swirl/Grip.lean) uses the first two actual calls to set an
address. On a dedicated line of ordinary moves, a single contact
there can hand the working slip to a receiver. On an open road the
centre must also touch the other entry of that very successor for
this rule to guarantee the advertised sum. `invitation` recovers the
required settings from the visitor. With two independent positive
callers available to set them, `reachable` proves that the visitor's
entries before moving must differ by at least three, and this suffices.

[BetweenPins](Swirl/BetweenPins.lean) allows arbitrary positive joins
and missed moves on one line. In `Grip.on_one_line` the two contacts
exclude all intervening work after the second setting. Before it
there could have been positive joins or one missed move. A mixture
cannot pass. The experiment supplies physical custody, which moves
reach this fitting and the initial empty state. No theorem grants
progress, a common origin for the callers, or recognition of silence.

[Vacancy](Swirl/Vacancy.lean) puts an actual paper in each of two
places. A transfer moves a vacancy. An arrival occupies one. From
two full places only the join can open a place under these rules.
The proof counts occurrences. It takes the two places, the right
to join and the physical placement of the output as equipment.

[Room](Swirl/Room.lean) fits the two contacts to the marks carried
by those papers. `fire` joins the residents on a match. The resulting
paper must cross to open the entrance. `safe` checks the comparison
that accepts a new resident in either orientation. `return_ready`
proves that the caught paper itself suffices in two or three offers
if it keeps returning alone. `provision` gives a finite supply for
any requested number of rounds. The experimenter supplies it.
[Refill](Swirl/Refill.lean) proves why seating that paper at the first
opportunity cannot give increasing settings twice running.

[Knock](Swirl/Knock.lean) puts the mirror in the worker's hand.
The same move matches either arrangement of the two marks.
[Side](Swirl/Side.lean) admits a new paper on agreement of written
columns and disagreement of words. Among rules that see only those
two answers, `minimal` rules out every further admission for a
universal guarantee. Four successive offers suffice. Seeing every
other move can fail for any finite number of presentations.
[OpenDesk](Swirl/OpenDesk.lean) connects the proofs to actual
visits, crossings, deposits and repeated provision. Its `hidden`
shows why the earlier decision cannot always be recovered.
[TurnDesk](Swirl/TurnDesk.lean) proves that reversing all papers
together preserves the operation, and gives a single reversal that
changes it.

[PreviousMove](Swirl/PreviousMove.lean) asks whether a paper that
can open the desk could itself be the product of one or two prior
ordinary moves. [SmallHand](Swirl/SmallHand.lean) lets the same
(1,2) or (2,1) approach any vacancy after a ready pair crosses.
Within two offers the next appointment admits a paper with a
positive predecessor. The proof supplies a possible history.

[Already under way](../notes/underway/README.md) starts a traveller
before choosing the other papers. [OnRoad](Swirl/OnRoad.lean) puts a
sharp limit on ordinary walking. [Feeder](Swirl/Feeder.lean) takes
both outputs of a first meeting. [Cradle](Swirl/Cradle.lean) lets a
refused paper displace another. [Underway](Swirl/Underway.lean)
connects the two desks, accounts for the papers on a miss and proves
the exact condition on mixed deliveries in this family.

[TwoOnes](Swirl/TwoOnes.lean) and [TwoMirrors](Swirl/TwoMirrors.lean)
let the three upstream inputs vary. With the stated connections, a
successful second meeting and agreement of the two surviving
reflections establish three earlier erasures. [Switch the two
identical papers](../notes/underway/mirrors.md) to test the custody
assumption. [AfterUnderway](Swirl/AfterUnderway.lean) takes the
survivors through an enabled crossing and back into a ready desk
with no new paper. The moving apparatus is [here](../swirl/underway.py).

[Together](Swirl/Together.lean) lets the incoming joint come from
elsewhere. Two successful contacts supply travellers that can walk
five and eleven steps and join safely. Keep one or both final mirror
checks and the walks shorten. The [replay](../notes/together/README.md)
constructs a stopped join for every cheaper pair of fixed lengths.
[Detour](Swirl/Detour.lean) checks longer roads that allow an
[unreported addition](../notes/together/detour.md) on the way.

[Carry](Swirl/Carry.lean) treats any fixed finite tree of moves, joins
and column exchanges. Each original occurrence is spent once. If a
dealer can independently turn those occurrences at the start, there is
a preparation with no later exchanges that reproduces the final slip
and all attempted calls, even recording failed attempts. The witness
uses the whole plan in advance. Copying and splitting are outside this
theorem.

The [road and its two corner fittings](../notes/return-road/README.md)
are experimental apparatus. The proof begins with a delivery that
keeps or exchanges the two places.

[Hoop](Swirl/Hoop.lean) takes three successful visits to quiet slips.
If the last two quiet additions use (b,b) and (c,c), the third call
exceeds the sum of the first two by b + 2c. The parity of the three
calls together therefore tells us the parity of b. The [hoop
experiment](../notes/return-road/hoop.md) supplies the wiring, initial
slip, stacks, observer and order to distinguish ten from eleven.

In [Agnesi](Swirl/Agnesi.lean) the two originals can be any positive
unequal slips. The larger first call earns one extra move. The theorem
`protocol` proves that all five moves succeed and gives Alice a test
for whether the larger entries meet. [The curve, the interpretation
of half height and the lower bound](../notes/return-road/agnesi.md)
are arguments on paper.

[Occasion](Swirl/Occasion.lean) checks the two arrivals at an uncut
table. [Late](Swirl/Late.lean) lets an observer miss any finite number
of calls after the common join. [Quiet](Swirl/Quiet.lean) allows
independent travel before it too. [Interleave](Swirl/Interleave.lean)
proves there will still be two moves available, for every choice of
three finite road lengths. [The experiment](../notes/occasion/README.md)
supplies the inlets, the exclusive handoff and the reader. No theorem
promises a traveller will arrive.

[Offer](Swirl/Offer.lean) replaces four positions with one remembered
mark and a place to wait. [Five ahead](Swirl/FiveAhead.lean) proves
that two travellers can supply identical marks forever to a new reader.
The [replay](../notes/fourth/README.md) makes the same ambiguity reach Dido.

[Renew](Swirl/Renew.lean) gives a traveller the right to keep walking.
`when_offered` derives the occasions and `licensed_offer` gives the
hypotheses of [FreeRoad](Swirl/FreeRoad.lean). [RoadGap](Swirl/RoadGap.lean)
proves the two gaps cannot cancel, even after different missed offers.
The printer also emits the full [card reader](../notes/fourth/receipts.json)
from `Renew.read`. It accepts the four possible receipts and no index.

[Three hands](Swirl/ThreeHands.lean) starts with three free slips. The
same result can come from a visit to a quiet table or a route that
never makes it. [Hand](Swirl/Hand.lean) separates making a call from
taking a seat in the second [appointment experiment](../notes/appointment/README.md).
[Appointment](Swirl/Appointment.lean) checks both possible partners,
the calls that pass between future addresses and the test from two
successive marks after any finite solo delay.

[Discovery](Swirl/Discovery.lean) checks a job with one irrevocable
attachment. Every successful binary reading distinguishes two offers
that give the same next call. Keeping the reading until that call
identifies the offer. [Moving a reserve](../notes/discovery/README.md)
lets the same arithmetic stock be delivered without the initial reading.

[Receipt](Swirl/Receipt.lean) checks when Dido can identify both arrivals
on the prefix `000` from [two hands](../notes/two-hands/README.md).
The payer joins the reserve to the tag on its own, then joins that
held payment to the arrival. `legal_payment` checks those joins.
`Runs` starts with the paid hands. The choice of the first pair has
already been made. An ordinary move marks the parity of the number
written by that move.
A pending first receipt holds the actual successor slip. Spending the
receipt sends its bit and releases that slip for the second move. The
second receipt is also consumed once. For every finite interleaving of
the two hands, `account` gives the count of used occurrences and the
ones in their respective accepted prefixes. The concrete preparations
with held tags (60,6) and (12,6) make two legal moves per hand. The
reader retains its own count, number of ones, and first mark.
`reader_sound` proves that no successful prefix eliminates the true
assignment. If the first three marks are zero, `zero_firsts` proves
that each hand's first mark was zero. Either tag on either hand then
establishes EE by `zero_count_any_tags`. In the original allocation
four fresh marks determine both verdicts without a separate completion
message. Counting three zeros anywhere would already fail on `1000`.

The installation supplies the fixed tag allocation, exclusive custody
of each successor, and a contact that spends its actual receipt once.
These are premises of the operational rules. No schedule, identity,
progress guarantee or completion signal is given to the reader. The
resulting slips are retained for further work outside the two-receipt
commission. In the control without custody, JE legally supplies 0001.
An unauthorized copy of a genuine first one can also counterfeit the
four-mark verdict of EJ before all its genuine marks have arrived.
The [inspection](../reports/inspection-01/README.md) changes the
preparation alone. With free choice of which held pair joins first,
JE can deliver `0000` with all stock spent and custody intact.
`reordered_J` checks that route. With two copies of the tag (12,6),
`small_tags_three_zeros` proves the early verdict assuming two ordered
local prefixes of at most two marks each and first moves on sums of the
opening stock. The [Python test](../tests/test_two_hands_live.py)
also checks both moves under every first pairing. In that finite
experiment each hand's two marks agree, so even delivery out of order
preserves the zero verdict. The two mixed deals can now look alike.

## From a definition to a playable move

From the repository root run `python3 formal/check.py` with Lake, Node
and Python 3. [Emit](Emit.lean) reads the elaborated Lean terms for
`move`, `join`, `admissible`, `thirteenGate`, `thirteenPieces`,
`gliderPieces` and `admits`. It handles a small set of expressions and
fails on an unknown operation. The driver checks the generated
[Python](../swirl/slips.py) and [JavaScript](../site/slips.js) against
the files the games load. Readers can play offline without Lake.
For the [grip](../notes/reflection/README.md) the printer also emits
`image`, `touches` and `beside` in Python. Signed subtraction in the
mirror can give a negative mark. The cuts still use natural subtraction.
The [two occupied places](../notes/room/README.md) add `accepts` to
the Python exports. Its inputs are the two papers before the move.
The alternative uses `matchesPair`, `writtenLeft` and `seats`.
The last sees a column agreement and two words after the move.

To refresh the two bindings and the [receipt rules](../notes/fourth/receipts.json), run these commands from the root.

~~~sh
python3 formal/check.py --write
python3 -m swirl.editions write
~~~

The first command replays all three proposed files together in a temporary copy of the game sources. It writes changed files only after both readers succeed. A failed comparison leaves all three installed files intact. The second command rebuilds the portable players. Run `python3 formal/check.py` without `--write` to check the installed files. For the expected number of rows in each replay family, run `python3 formal/check.py --coverage` with Python alone. The replay checks those counts as well as the individual answers.

[Replay](Replay.lean) supplies independent results from Lean. The
[Python](check.py) and [Node](check.cjs) drivers compare exact slips,
table addresses, seated guests and ordered departures. Coverage includes

* All ordered pairs with entries 1 through 16 and their mirror joins.
* Trials of seven offers to one grip. Python checks the
  setting, holder and successor after each offer. JavaScript checks
  the underlying moves. No browser grip is installed.
* Comparisons for the two places, with visits in either order
  of the columns, a quiet join and failed offers. Python checks
  both available actions and JavaScript checks the moves and joins.
* Comparisons for the visitor's mirror and the new admission
  rule, including an exchange of the two places independent of the
  order of the columns. The same division of checks applies.
* Seven-paper runs comparing all survivors, pairs at the
  reflection test and returns to a full desk. Python exercises the
  stations. JavaScript checks the arithmetic of the supplied routes,
  the enabled crossing and the possibility of moving after a new join.
* Pairs of walks. Six choices for each traveller and five pairs
  of lengths include stopped joins and an extra addition. Compare
  both the joined paper and its next move in all three languages.
* Appointment deliveries. Python checks the complete stock and
  the selected slip. Both readers check 24 successive moves per delivery.
* Discovery offers. Check the active slip, unspent stock, first
  move and both parity readings. Python also uses the guest fitting.
* All prepared local Receipt hands. Compare the Python operations
  and JavaScript arithmetic. All nonempty tapes of lengths one
  through four also compare the Lean candidate rule against the Python
  receiver, including impossible inputs.
* All openings for the traveller passing up meetings. Compare each
  offer and each face of the token for the first 53 completed moves.
* Ordered deals for [Dido](../notes/occasion/README.md). Python
  checks the calls and deliveries for all three installations. The
  browser engine checks the two quiet additions and the listener.
* Return trials on unequal pairs through 16. Both relative starts
  and both returns are tested. The browser replay carries the entries
  on the actual opposite exits through one turn or four.
* Three-slip plans, the twelve orders on one seven with a spare,
  and both orders on a rival slip of total eight. These include false
  promises which give identical deliveries.
* Candidate cuts at addresses 1 through 32, retained entry 0 through
  address plus one. Both orientations are tried by the Freehand reader.
* All ordered pairs of legal guests through address 32, including
  unequal joins. Python exercises all three rules. The browser Glider
  and Thirteen run their own games. The latter explicitly rejects a
  balanced pair outside its cut, where Python falls back to uncut.
* Both openings at 13 through eight calls or silence for each cut.
* Ordered Freehand papers through eight calls or silence. Check
  each queue, table list, match and bit, including two orders of
  duplicated tables, idle tables, and the [meeting at 17](../notes/CONTACT.md).
  The bit is compared against the actual Sky receiver in JavaScript.
* Contact tests around the ruler marks 13 and 21, words 12 through
  22, ticks 0 through 15 and interval indices 1 through 14.

The printer, language runtimes and surrounding games are outside the
proof. Finite comparison can expose disagreement there. The games use
naturals, with exact integers for unbounded slips and bounded safe
numbers for small drawings and clock indices. The investigator can
compare whole states here. A player's record is a separate question.

## Who uses what

Follow a proposed change through these games before drawing a conclusion from it.

| Where to look | What travels with the definition | What stays with the experiment |
| --- | --- | --- |
| [Busy](../figures/busy/paper.js) and [After you](../swirl/after_you.py) | Move and column join. The Python game also supplies them to later table games. | Who gets to wait, interrupt, turn or open a letter. |
| [Thirteen](../site/thirteen/road.js) and [the table](../swirl/tables.py) | Move, join, gate and the ordered pieces. | The sweep and the decision to reject or continue uncut. |
| [In Passing](../site/passage.js) | The short routes for one representative cut and loose travellers. [Why one example suffices here](../notes/PASSAGE-ROUTES.md). | Prepared seats, delays, dispatch order and lanes. |
| [Glider](../site/glider/flight.js) and [Freehand](../site/freehand/field.js) | Move, join, two departures and the admission test for saved seats. | Drawing, touches, and the order among duplicate tables. The ordered model checks what happens between touches. |
| [Sky](../figures/ant-sky/freehand/bottle.js) | Freehand calls and exact admission of a note at a matched table. | Ruler, pace, aperture, projection and the half-mark response. The older film still has its own installation. |
| [Echo](../figures/wells/echo.js) | The relay advances an unequal pair with the same move. | Wiring, choices involving remainders modulo 3, 5 and 7, and the feedback threshold. A blocked relay alone cannot tell us that the arithmetic makes a well. |

For example, keep the opening of Echo and change only which relays
answer. Does the same apparent delay survive? This question is still
open here. It would require comparing the receipts available at the
entrance under both rules.

[What the listener can infer](Swirl/Listening.lean) ties the results to three questions. Can any length of listening recover a required answer? Can the repaired marks arrive out of order? What extra condition would let the receiver use the spending bound? The last proof takes a separate charge for each fresh report as a hypothesis. The slips establish no such arrangement on their own.

[The second spare](Swirl/Complement.lean) checks four legal purchases of a further zero. Even given the first payment, the three parity marks leave open whether Alice can continue alone. A held visitor of least possible sum can use the stopped successor. Giving the visitor earlier access can change the promised parity.

[The early visitor](Swirl/Alone.lean) can say 46 with either waiting slip untouched. [Three first joins](Swirl/Delivery.lean) lead to a common 36, with two different continuations. The deliveries of 204 can leave identical slips with and without a table, or leave one original unused. [The general family](Swirl/Relay.lean) separates exact next words from parity and proves how many fresh pairs suffice for a chain of any finite length. [Replay the cases](../notes/without-box/README.md#a-task-all-three-orders-can-accomplish).

[Begin, again.](../papers/begin-again/begin-again.md) asks what one person can undertake on the strength of another’s promise. [The proofs](Swirl/BeginAgain.lean) rule out a predecessor for the reader’s eight and five, try both handoffs with the two slips kept separate, and follow the work of the reader and Eve to either recipient. The people passing the paper decide who gets it first.

[The inherited box](Swirl/Inherited.lean) checks every arithmetic path from the two released stocks for an equal pair. Neither stock yields one. If arbitrary finite old traffic can arrive before the first operation, a sound reader of that traffic alone can never announce the meeting. A local contact with the actual successor gives a separate ability. [Run the trials](../notes/without-box/README.md).

[Open reach](Swirl/Reach.lean) removes the restriction on the unused spare. The two stocks have seven legal orders up to two more calls, counted once per choice of occurrences. The last bit now decides whether the working slip and the visitor share a descendant. [The independent replay](../notes/complement/reach.py) keeps its labels out of the marks.

[Repeated visits](Swirl/Recovery.lean) supplies a fresh pair at each stop and leaves unused spares aside. For either starting side, any finite number of pairs of visits can buy four additions per pair at a cost of two or three spares. The proof counts additions and payments separately.

[The work before 1800](Swirl/Before.lean) draws on the [cost of a call](Swirl/ReturnPost.lean). With any number of the three stated starting slips, an actual call of 1800 requires two earlier calls of 195 by different original slips. The table at 500 can be bypassed. Importing a ready-made slip defeats the conclusion. [The replay](../notes/return-post/README.md) also tests what the [two returns](Swirl/InHand.lean) let Alice do when she needs [one further even call](Swirl/MoreZero.lean).

## Comparisons between papers

Run `python3 formal/rocq.py` with Rocq and its standard library (tested with 9.3). The [twenty-one comparisons](Connections.v) reconstruct the relevant pairs, sums and reports independently. The [check](rocq.py) compiles them in a temporary directory, inspects the assumptions of the definitions and proofs and runs `rocq check`.

The two proofs have different jobs. For example, the Lean histories exhibit the moves that leave two 195s. The Rocq comparison `double_delivery` lets either of their preparations vary independently and compares the resulting calls and slips. It assumes the inputs to each addition are available. Neither checker translates the other language.
