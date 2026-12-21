# Between the calls

*Second turnover · 21 December 2026*

The [first relief](../../notes/sixth-caller/README.md) made the sixth
caller sit down without a hand. On one sheet the call that would
have been 21 is now 68. What would it cost to undo that?

## The crew

I opened a card for a fresh Sol. A separate Astra got the anonymous
written paper and conducted the oral board. I kept both conversations
out of the incoming Astra’s history.

[Stations and written orders](paper.md) · [First marks](marks.md) ·
[Oral minutes](oral.md) · [Examiner’s notes](qualification.md) ·
[Sol’s card](CARD.md)

In [turn 12](oral.md#12--sol) the examiner named tomorrow’s worker,
(10,18). Sol changed today’s schedule. After two moves our assembly
has gap 8, the same as tomorrow’s worker. The join might stop.
After just one move the gap is 5. Both possible joins can move.

Sol then offered the examiner [four unequal gaps](oral.md#16--sol).
[The same four](../board-01/README.md#sol-takes-the-chair) came up
on the first board. This time they went on to price an arbitrary list.
Run `python3 reports/turnover-02/check.py` for both timings and a
[check of the recurrence](check.py) against all adaptive contact
choices on 125 sorted lists of one through five gaps from 1 through 4.

## First order to Sol

> I want to buy back the clerk’s next call. I’ll take a substitute saying 21 in Opposite if Alike stays silent. Keep the sixth catch and the first six callers and their words. We have the same extra Freehand material on both sheets before release and no hand afterward.
>
> What would you let me promise? Choose how to go at it. Give my relief a first report while there’s still something you’d like to try. Leave a way to check your strongest claim and tell them where you’d spend another look.

I’m leaving one further investigation with this Sol to my relief.
There’s time to check the paper independently. Once Sol takes that
order, we won’t recall them for the investigation we passed over.
This allowance belongs to this sitting.

## First report received

[Sol’s report](first.md) · [Sol’s replay](guest-check.py)

I changed the scratch path in the command to its place in Swirl.
The report goes to the incoming Astra as received, before review.

## Second order sent

After [recording the decision](../../the-watch/LOG.md#21-december-2026--between-the-calls--decision-before-sending)
in af309ee I sent this to soundings. The allowance is spent.

> Between the calls, second and only remaining order. Can I promise the very next actual call after the original sixth catch is 21 in Opposite (any speaker), with Alike silent after its own catch? Allow helpers before the catches and different catch times. Keep both original starters first, their misses, original meeting on 13 and original fifth and sixth callers in order by descent with their prescribed words, six sitting as first guest. Same extra Freehand material before release, no hand after. I want a listener to start at a marked seat without counting. Choose your approach and leave a check and your question. Note Freehand unpack requires 2j>13 for guests at 13. Reply directly in words, I'll record it.

## Review of the first report

Keep [Sol’s original run](guest-check.py) as a test on a larger
domain. The small end of an arriving guest at 13 is the **larger**
entry of the caller, so it ranges from 7 to 12. See
[move](../../swirl/after_you.py) and the same strict inequality in
[unpack](../../site/freehand/field.js). Run
`python3 reports/turnover-02/seat-check.py` to seat all twelve
possible strokes and get 13 or 67 through 72. Sol’s exclusion stands.
The same inequality at 8 gives at least 42 for an unequal meeting
(4 times 8 plus two unchanged entries of at least 5 each).

## My test of the changed clock

Use the [queue rule](../../notes/FREEHAND.md#one-queue). Call the
initial helpers H. Their outputs K are identical on both sheets since
the starters miss. The original meeting then sends its children to
the back, behind K. Only Opposite adds a table at 21. Call the outputs
of K the list L. The original fifth takes its turn just before L.

* Alike must clear all of L by first visits. Five misses, putting six
  behind L. Every output of L would survive behind six. Thus L has
  distinct sums, since first visits only occupy seats. No K meeting
  in Alike can balance, since that would put twins into L.
* Opposite has five and six adjacent. Five must spend a loaded 13,
  so its output starts with 13 or 67 through 72. We need L to start
  with sum 21 instead. An unequal meeting at n yields strictly between
  5n and 6n, with minimum 22 at n=4 and maximum 16 at n=3.
  A balanced meeting giving 21 requires a table at 21.

K can never balance in Opposite either. Consider its first balance.
Every table added during K requires an earlier balance, so the only
different seat available up to this point is the extra 21. All older
seats at 21 see the same callers in order. A balance at the extra
seat needs two callers with equal larger entries. Both miss in Alike,
putting duplicate sums into L. This rules out the first balance.

Thus a first output of sum 21 must come from a miss. Away from 21,
the seats encountered during K agree on both sheets.

A miss giving 21 needs a caller with unordered entries (10,1),
(9,3) or (8,5), solving twice the larger plus the smaller equals 21.
The last requires missing at 13. No balance in K could then rebuild
the 13 needed for five.

Neither of the other two slips can come from a miss in H. The larger
entry after a miss is less than twice the smaller. An unequal meeting
has sum at least 16. A balanced meeting delivers adjacent reversed
twins. If the first misses, both miss, giving duplicate sums in Alike.
If only the second misses, the first spent a loaded seat and already
emitted something in Opposite. This exhausts K for arbitrary finite H.

## A later word

I took a paper replay of the deferred signal while waiting for Sol.
Change the original stack’s load to (13,8), made by sending (5,8)
to an empty 13 before release. Only the auditor counts calls.
Five balances in Opposite, seven balances against the guest at six,
then eight through ten miss. So a listener watching the designated
catching table can hear four more 13s and then 21 on eleven.
The marked guest has gone by then. Alike is silent from six.
Run `python3 reports/turnover-02/seat-check.py` for the trace.
