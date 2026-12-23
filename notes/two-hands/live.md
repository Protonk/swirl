# The receipt that holds the hand

In the paid game, Dido can identify both arrivals if the first three reports are zeros. She may already be too late to prevent the fourth addition. We predicted this would work if the first receipt held the very slip needed for the next addition. Leaving the slip free while its receipt waits would allow another history to produce the same three zeros. Copying a received mark could defeat even the completed count.

## Keep the actual piece of work

Use the paid hands of [the four-mark game](README.md), with tags $(60,6)$ and $(12,6)$ and a separate copy of $P=(34,21)$ in each hand. Each is promised an E or J arrival. The payer keeps the arrival separate while joining $P$ to the tag. The result is held, so it cannot make an ordinary move. Only this payment meets the arrival. These are two legal held joins. We supplied the separation. Each hand can prepare its payment without waiting for the other. Each hand has two commissioned receipt places. This is finite local equipment, supplied before the deal, with no shared turn counter.

When a hand makes an actual ordinary move, its successor slip and the parity of the spoken sum go into one waiting receipt. The hand has no free slip at this point. On contact the reader consumes the mark and the actual successor returns to that same hand. No copy of the receipt remains. Only the next ordinary move can furnish another mark. After the second contact, the completed hand owns the actual slip and can use it for further work under the standing rules. Such later work is outside this two-receipt order.

The investigator may choose either hand's enabled move or contact, with neither queue priority nor global tick. A contact delivers just a Boolean to Dido. The hand identifier, slip, local receipt places and action sequence remain on the investigator's side. We supply this local custody rule. The parity of a word alone could never hold a slip.

## The receiver

`dido.four_marks` keeps a count of actual contacts, their number of ones, and the first mark. Its answer is the surviving possibilities for the two hands' J verdicts, in installed tag order. It has no access to a mark's author. A first zero rules out JJ under sender order, since both J senders start with one. With at most two fresh marks per hand, the first three contacts include both hands. Local order puts each hand’s first mark among them. Thus `000` establishes EE. Three zeros elsewhere would already fail on `1000`. The first mark also distinguishes prefixes 011 and 101. The former settles EJ and the latter leaves EJ and JJ possible.

At four fresh contacts the total number of ones settles the verdict for these fixed paid preparations. Both positives and negatives are information. For example a first positive already rules out EE, and two positives certify the second hand received J. No fourth contact or timeout is needed for those statements. An early verdict does not stop the actual hand operations. These statements do not extend to arbitrary legal choices of initial joins.

## Worked replay

For EE on the first tag, the starting slip $(124,82)$ makes the call 206 and leaves $(124,206)$ lodged with a zero. The reader takes the zero and returns the actual slip. The second move calls 330, lodging $(330,206)$ with another zero. The reader can receive those two zeros and the second hand's first zero before the second hand has made its last move. She can conclude EE at this point. The remaining hand can still make its actual second move. After both receipts have been consumed on the first hand, its slip $(330,206)$ can continue to $(330,536)$, calling 536. It comes to a hold on 330. The report did not spend the slip or use its last move.

Now let the reader take the first mark on each side, then the second mark on the left. At the instant she receives that third zero, the right hand may still hold $(158,82)$, about to call 240. Or it may have already called 240 and lodged $(158,240)$ before the left hand delivered. In both cases Dido hears `000`. Withholding the fourth contact prevents the later call 398 for as long as the slip stays lodged. It cannot guarantee that 240 remains to be said.

Run `python3 notes/two-hands/live.py`. Across EE, EJ, JE and JJ respectively, the memoized investigator census gave 25, 42, 37 and 29 reachable cuts, and 40, 56, 54 and 42 enabled edges. Each deal has 70 finite maximal runs. Each of those runs delivers four marks. Every prefix report is sound. The early complete verdicts are 000, 011 and 111 respectively for EE, EJ and JJ where these prefixes arise. The tests check that all surviving possibilities from the reader, including those before a verdict is settled, equal the candidates in the finite census for every observed prefix.

The count of 70 is the number of ways to interleave two four-event chains of move, contact, move, contact. Those chains follow from the local custody rule. Nobody must advance merely because an event is possible. A stopped run may retain an unread receipt indefinitely.

## Let either held pair meet first

If the dealer may choose any legal held pair before marks are made, 000 no longer establishes EE. On the left hand, join $J=(51,89)$ to tag $(60,6)$ first, giving $(111,95)$. The ordinary move calls 206 and leaves $(111,206)$, held at 111. Join the remaining $P=(34,21)$ to that held slip and get $(145,227)$. The next move calls 372 and leaves $(372,227)$. On the right hand, the installed E path with $P$ and tag $(12,6)$ calls 158 and 240. The four fresh marks are 0,0,0,0, exactly the EE record. All the stock has been used. The receiver’s parity verdict is false even after the fourth contact.

[Reed’s inspection](../../reports/inspection-01/inspection.md) gives the calls in delivery order. Even the first three numbers, 206, 158 and 240, can agree with EE. The last call is 372 for this JE run and 330 for the EE run. **Both are even.** The two routes leave different slips.

Waiting to start marking until all three pieces have been used also fails. If 206 goes unmarked and the payer then joins $P$, the next calls are 372 and 599. The first of those and the two right-hand calls again give `000`. This time the fourth mark can expose the error. The paid game prevents the first call on the wrong pair by keeping the arrival out of reach until the payment exists.

## Change one slip and leave the choice open

Keep the free choice of pair. With the old tags Dido can still sign for E on the right after `000`. Here are all three possible first joins for that hand, with tag $T=(12,6)$. Each row follows the two ordinary moves, returning the actual successor after each. An arrival is $X$, either E or J.

| First join | What happens next | Calls on E | Calls on J |
| --- | --- | --- | --- |
| $P$ with $T$ | Held at 27. Join $X$. | 158, 240 | 213, 329 |
| $T$ with $X$ | Held at 42 or 63. Join $P$. | 158, 240 | 213, 329 |
| $P$ with $X$ | Move twice. The tag remains unused. | 140, 216 | 195, 305 |

Give the left hand the same tag $(12,6)$. On either side E sends `00` and J sends `11`. Three fresh zeros from the two hands now establish EE **even if the sender’s marks can arrive out of order**. No J can supply a zero. Two places per hand and single use still matter.

The price appears in the mixed deals. Both EJ and JE can send `0011` by delivering E first. Four marks reveal how many hands received J. They need not say which hand, or whether a tag remains unused. The weighted reader for the original game would give the wrong answer here.

## What will the returned hands make?

Restore the paid opening. Allow the dealer to give either original tag to either hand, even twice the same one, without telling Dido. For either tag, J starts with one. The [proof](../../formal/Swirl/Receipt.lean) of EE on `000` still goes through. Now let each E hand finish its two contacts and make its next ordinary move. The tag determines which held slip it reaches, $(330,536)$ or $(398,240)$. Join those held results.

| Tags | Marks | Joined slip | Can it make an ordinary move? |
| --- | --- | --- | --- |
| Both $(60,6)$ | 0000 | $(660,1072)$ | No |
| Both $(12,6)$ | 0000 | $(796,480)$ | No |
| One of each | 0000 | $(728,776)$ | Yes |

Dido can know what arrived before she knows whether the joined result can move. Even completing the record leaves that question open.

## Withdraw the rule

When a successor remains in its hand after producing the first mark, the second ordinary move can take place while the first mark is still waiting. Either unread mark can then be taken. Both moves are still local to that hand.

For JE there are 630 finite maximal runs in this control. A reader still assuming sender order can receive 000 while a one waits, make the false early verdict EE, and receive 0001 in the end. All four marks were genuine. A reader who knows order has been withdrawn retains both EE and JE after 000 and can still settle JE at completion. The test checks exact possibilities for the unordered reader on all four deals as well.

The installed reader cannot audit its own conditions from its final memory. In the ordered game `0001` is impossible, while `0010` is a legal JE delivery. Both leave four contacts, one positive and a first zero. An operator checking for a contradiction as the fourth bit arrives can still see the previous `000` verdict. The final memory has lost that distinction. No such check can expose the free-join `0000` above, which is legal for paid EE.

With freshness withdrawn, take a genuine JE stream 1000 and copy its first 1. After the prefix 1100 the reader will judge EJ while a genuine zero is still due. The interlock by itself prevents a second taking of the *same physical receipt*. It does not prevent an independently granted copying apparatus from sending its description again. Preserving freshness and preserving sender order are distinct circumstances, and either claim needs an observation rule.

The same distinction is present in [the earlier-word experiment](earlier.md). Pairing an actual finished slip with its earlier word requires a custody or appointment rule. Lodging the finished slip with that receipt is a concrete candidate for that handoff, if the receiving worker is the person entitled to hear and use it. Arithmetic equivalence of the finished slips alone cannot supply the missing appointment.

Run `python3 -m unittest -v tests.test_two_hands_live` for the exact prefix checks, the custody and continued-work case, and the controls.
