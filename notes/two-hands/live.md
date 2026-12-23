# The receipt that holds the hand

Three zeros let Dido act before the fourth report arrives. We predicted this would work if the first receipt held the very slip needed for the next addition. Leaving the slip free while its receipt waits would allow another history to produce the same three zeros. Copying a received mark could defeat even the completed count.

## Keep the actual piece of work

Use the paid hands of [the four-mark game](README.md), with tags $(60,6)$ and $(12,6)$ and a separate copy of $P=(34,21)$ in each hand. Each is promised an E or J arrival. The original joins are legal held joins. Each hand has two commissioned receipt places. This is finite local equipment, supplied before the deal, with no shared turn counter.

When a hand makes an actual ordinary move, its successor slip and the parity of the spoken sum go into one waiting receipt. The hand has no free slip at this point. On contact the reader consumes the mark and the actual successor returns to that same hand. No copy of the receipt remains. Only the next ordinary move can furnish another mark. After the second contact, the completed hand owns the actual slip and can use it for further work under the standing rules. Such later work is outside this two-receipt order.

The investigator may choose either hand's enabled move or contact, with neither queue priority nor global tick. A contact delivers just a Boolean to Dido. The hand identifier, slip, local receipt places and action sequence remain on the investigator's side. We supply this local custody rule. The parity of a word alone could never hold a slip.

## The receiver

`dido.four_marks` keeps a count of actual contacts, their number of ones, and the first mark. Its answer is the surviving possibilities for the two hands' J verdicts, in installed tag order. It has no access to a mark's author. A first zero rules out JJ under sender order, since both J senders start with one. With three zeros, two fresh contacts from the first-hand J would have had to include its earlier one, while the second-hand J supplies only ones. Thus 000 establishes EE. The first mark also distinguishes prefixes 011 and 101. The former settles EJ and the latter leaves EJ and JJ possible.

At four fresh contacts the total number of ones settles the verdict. Both positives and negatives are information. For example a first positive already rules out EE, and two positives certify the second hand received J. No fourth contact or timeout is needed for those statements. An early verdict does not stop the actual hand operations.

## Worked replay

For EE on the first tag, the starting slip $(124,82)$ makes the call 206 and leaves $(124,206)$ lodged with a zero. The reader takes the zero and returns the actual slip. The second move calls 330, lodging $(330,206)$ with another zero. The reader can receive those two zeros and the second hand's first zero before the second hand has made its last move. She can conclude EE at this point. The remaining hand can still make its actual second move. After both receipts have been consumed on the first hand, its slip $(330,206)$ can continue to $(330,536)$, calling 536. It comes to a hold on 330. The report did not spend the slip or use its last move.

Run `python3 notes/two-hands/live.py`. Across EE, EJ, JE and JJ respectively, the memoized investigator census gave 25, 42, 37 and 29 reachable cuts, and 40, 56, 54 and 42 enabled edges. Each deal has 70 finite maximal runs and all four contacts remain available. Every prefix report is sound. The early complete verdicts are 000, 011 and 111 respectively for EE, EJ and JJ where these prefixes arise. The tests check that all surviving possibilities from the reader, including those before a verdict is settled, equal the candidates in the finite census for every observed prefix.

The count of 70 is the number of ways to interleave two four-event chains of move, contact, move, contact. Those chains follow from the local custody rule. Nobody must advance merely because an event is possible. A stopped run may retain an unread receipt indefinitely.

## Withdraw the rule

When a successor remains in its hand after producing the first mark, the second ordinary move can take place while the first mark is still waiting. Either unread mark can then be taken. Both moves are still local to that hand.

For JE there are 630 finite maximal runs in this control. A reader still assuming sender order can receive 000 while a one waits, make the false early verdict EE, and receive 0001 in the end. All four marks were genuine. A reader who knows order has been withdrawn retains both EE and JE after 000 and can still settle JE at completion. The test checks exact possibilities for the unordered reader on all four deals as well.

With freshness withdrawn, take a genuine JE stream 1000 and copy its first 1. After the prefix 1100 the reader will judge EJ while a genuine zero is still due. The interlock by itself prevents a second taking of the *same physical receipt*. It does not prevent an independently granted copying apparatus from sending its description again. Preserving freshness and preserving sender order are distinct circumstances, and either claim needs an observation rule.

The same distinction is present in [the earlier-word experiment](earlier.md). Pairing an actual finished slip with its earlier word requires a custody or appointment rule. Lodging the finished slip with that receipt is a concrete candidate for that handoff, if the receiving worker is the person entitled to hear and use it. Arithmetic equivalence of the finished slips alone cannot supply the missing appointment.

Run `python3 -m unittest -v tests.test_two_hands_live` for the exact prefix checks, the custody and continued-work case, and the controls.
