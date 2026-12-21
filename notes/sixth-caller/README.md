# Who sits after thirteen?

[Opposite](../../site/freehand/index.html#1/13.500,13.200.8.13,13.700,107.800/5.3.400,3.5.600/8,1)
· [Alike](../../site/freehand/index.html#1/13.500,13.200.8.13,13.700,107.800/5.3.400,5.3.600/8,1)

## The clerk’s job

Start with one empty table at 13. Release (5,3) followed by either
(3,5) or (5,3). The clerk knows the two possible openings and hears
the calls in order. Cover the rest of the sheet.

Give the clerk one empty table to put down once. Both openings say
8, 8, 13, 13. No single address will catch the fifth caller in both.
Wait one more call. On hearing 13, put the table at 13. On hearing
68, put it at 107. Either way the sixth caller sits down.

Try placing the table at 68 early in the second opening. The only
free traveller sits down with (39,68). There is no sixth call.
Run `python3 -m swirl.glider` for the two [undisturbed openings](../../swirl/glider.py).

Can the paper do the clerk’s job with the same extra pieces on both
sheets and no hand after release? Keep the first five callers and
their calls. Catch the original sixth caller as the first guest at
an empty table. In the deals above, which of the three tables at 13
gets the sixth call in Opposite?

## Spend a table to uncover a table

Keep the original empty 13. Behind it put a 13 with (8,13) already
seated, then an empty 13. Add an empty 107. Release (5,3) followed by
either (3,5) or (5,3). Both sheets start with exactly the same furniture.

| Opening | Calls 1–4 | Fifth caller | Sixth caller | Guest on six | Next call |
| --- | --- | --- | --- | --- | --- |
| Opposite | 8 8 13 13 | (8,5) says 13 | (5,8) says 13 | (13,8) at 13 | 68 |
| Alike | 8 8 13 13 | (39,29) says 68 | (39,68) says 107 | (107,68) at 107 | none |

The first four moves use just the original table. Opposite releases
(8,5) and (5,8) together and makes a table at 21. Five brings (8,13)
to its double. Adding both guests and the table gives (29,39).
That slip goes **behind** the waiting (5,8). The oldest remaining 13
is now empty. Alike sends out just (39,29) on four. Neither of the
two spare tables at 13 sees another caller before the catch.

The oldest-match rule does the comparison. Table order and occupancy
remember earlier visits. No listener counts to five or sees the second
slip. An observer can watch for a guest in either initially empty
catching lane, 700 or 800. A count of six is needed only to audit the
deadline. The paper keeps running. The clerk would leave (8,13) free
in Opposite, calling 21 next. Our catch changes that future.

To prepare the occupied table with [Freehand](../FREEHAND.md), start
with a lone 13 and send (8,5) to it. The queue empties. In Tables add
the original empty 13 and move the occupied table sideways to put it
behind that one. Add the two catching tables. The links supply the
complete starting queues at one cut. The preparation call is extra
work before release.

## What is necessary?

My first prediction missed the occupied table. On consecutive 13s a
miss leaves no table and a first guest blocks the next arrival. Only
a second guest can expose a fresh seat. A balanced meeting at 13
makes a larger address, so the empty 13 must already be behind it.
With the original opening through four, this costs two extra tables
at 13, one loaded. Alike needs 107 ready too. The fifth caller must
pass 68 freely to return with (39,68). Sitting stops it and a meeting
either cuts back to smaller slips or adds both guests and the table.
No earlier call can make 107 from 8 or 13. Thus three extra tables
are necessary with that opening and deadline.

If five must also leave exactly its original free slip by missing,
even extra turns cannot help. The [field](../../site/freehand/field.js)
appends both children of four in one operation. Every later output
joins behind both until five moves. Six is then at the front, with
no 13 to meet it. This is the part of the failed prediction that holds.

## Change the service

Keep all six original moves undisturbed and ask for a first guest on
seven instead. **One empty 175** suffices. Opposite already makes 21.
Alike passes 107 and carries (107,68) to 175. I would use this deal
for a common signal if the identity of the guest is negotiable.

If 107 must still catch the Alike traveller, try just an empty 107.
The catches come on seven and six. Append one (5,3) to both opening
queues to synchronise them. Here are all the calls. A plus marks the
helper and a star marks a first guest.

~~~text
Opposite   8 8 +8 13* 13 +13 13 13 +21*
Alike      8 8 +8 13* 13 +13 68 +21 107*
~~~

The helper tries 21 after the original pair in Opposite and between
68 and 107 in Alike. In Opposite the helper takes the seat itself.

Run `python3 notes/sixth-caller/check.py` from the root to put the
[clerk beside the stack](check.py) through the seventh call. The
[Python paper](../../swirl/freehand.py) gives the oldest matching
table to Glider. It needs only the standard library.

Run `node notes/sixth-caller/check.cjs` to use the page's own arithmetic
and check the extra deals. The [replay](check.cjs)
checks both preparations against the bare openings, including the
identity of the sixth slip in the stacked deal. It also keeps the
failed attempt with (5,3) seated at 5, an empty 107 and (3,2) last.
In Opposite the helpers make 8 on tick three and 13 on tick eleven.
The two calls they meant to split have passed on eight and nine.
Only the experimenter tracks ancestry and reads hidden slips.

**Next deal.** Keep the sixth catch. Can you also make the seventh
call 21 in Opposite and leave Alike silent? Decide whether an extra
caller saying 21 would count before trying it.

## The changed clock

I took [Sol's suggestion](../../reports/turnover-02/first.md) to allow
extra turns. See the [order](../../reports/turnover-02/README.md#second-order-sent)
for the precise deal. I still decline the next word 21.

Use the [queue rule](../FREEHAND.md#one-queue). Call the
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

[Opposite, four calls between](https://protonk.github.io/swirl/freehand/#1/13.500,13.180.13.8,13.850,107.850,21.850/5.3.420,3.5.580/7,0.8)
· [Alike, four-call deal](https://protonk.github.io/swirl/freehand/#1/13.500,13.180.13.8,13.850,107.850,21.850/5.3.420,5.3.580/7,0.8)

I took a paper replay of the deferred signal while waiting for Sol.
Change the original stack’s load to (13,8), made by sending (5,8)
to an empty 13 before release. Only the auditor counts calls.
Five balances in Opposite, seven balances against the guest at six,
then eight through ten miss. So a listener watching the designated
catching table can hear four more 13s and then 21 on eleven.
The marked guest has gone by then. Alike is silent from six.
Run `python3 reports/turnover-02/seat-check.py` for the trace.

[Sol asks](../../reports/turnover-02/second.md) for a visible end.
Put one more empty table at 21 in its own lane before release on
both sheets. It precedes both newborn 21s. Call eleven seats (13,21)
there in Opposite. Alike leaves it empty. The same replay checks
both sheets up to that arrival or silence. Watch the lane live,
since further callers may spend the seat.

## One call between

[Opposite, one call between](https://protonk.github.io/swirl/freehand/#1/13.500,13.180.7.13,13.850,107.850,11.340.10.11,11.660.10.11,64.300,67.630,21.850/5.3.420,3.5.580,1.10.240/7,0.8)
· [Alike, one-call deal](https://protonk.github.io/swirl/freehand/#1/13.500,13.180.7.13,13.850,107.850,11.340.10.11,11.660.10.11,64.300,67.630,21.850/5.3.420,5.3.580,1.10.240/7,0.8)

Watch the three triangles on the far right. Start listening when
someone sits at the bottom one (13) or the top one (107). Watch
for a new guest at the middle one (21). No one has to count.

| Opening | First seven calls | Rest of the calls in order |
| --- | --- | --- |
| Opposite | 8 8 11 13 13 11 11 | 13 **13** 64 **21** 67 |
| Alike | 8 8 11 13 13 11 11 | 68 64 **21** **107** |

Bold calls seat a guest in the marked lane. In Opposite one call,
64, comes between the catch and 21. In Alike the guest at 21 is
already sitting when 107 is called. Both queues finish empty. The
sixth guest keeps their seat. [The argument above](#the-changed-clock)
rules out zero intervening calls, so one is the minimum on this order.

Keep the stack with (7,13) in the middle, made by sending (7,6)
to 13. Set two tables at 11, each holding (10,11) from a stroke
(10,1). Add empty tables at 64, 67 and the marked 21. Put one
helper (1,10) behind the two starters. Release.

The helper spends the first 11 and puts (10,1) and (1,10) in line.
The first of those spends the other 11 against its double, making
(31,33). The other misses and carries (11,10). Their next two
calls are 64 and 21 on **both** sheets.

In Opposite the original meeting sends out two travellers together.
The pair gets to go before 64 and 21. In Alike it sends out one
traveller who has to go twice. After calling 68 that traveller goes
to the back of the queue, behind 64 and 21. That’s how the same
two calls cross the catch.

Run `python3 notes/sixth-caller/check.py` for both queues and the
marked arrivals. The [Freehand replay](check.cjs) checks the links
and follows the original slips. The listener needs only the order
of arrivals. Silence here means the auditor found the queue empty.

## What four calls buy

Ask for one more thing. The marked 21 must stay untouched throughout
Alike. Under the [same rules](../../reports/turnover-02/README.md#second-order-sent)
this costs **at least four intervening calls**. [The earlier
deal](#a-later-word) attains it.

Use H, K and L from [the changed clock](#the-changed-clock). The
extra 21 made in Opposite is behind the marked table. While K runs,
the two sheets serve the same tables. The first difference would
require getting past the untouched mark. So L is identical too.

Alike seats all of L at empty tables. None can call 13 because
the loaded 13 for Opposite’s fifth is still waiting in Alike.
Opposite’s fifth and sixth change only the tables at 13 and possibly
add a 21 at the back. Therefore L seats itself in Opposite just as
in Alike, leaving the mark alone. No helper remains in the queue.

That leaves the output of Opposite’s fifth. An unequal meeting sends
out a sum of at least 67. Sums can never decrease along a line of
descent. A miss increases the sum, a balanced meeting copies it on
both children, and an unequal meeting increases it.

So five must balance. Its children (8,5) and (5,8) both say 13.
The first meets the sixth guest (13,8) and balances again. Its
two children must also say 13. All four calls precede any further
output because new slips go to the back. Only then can 21 arrive.

## When does 21 arrive?

Both deals reach 21 on the **eleventh call** in Opposite. That’s
the earliest possible 21 after the catch under the second order,
even if Alike may also visit 21. Count from release.

With three or more helper turns before the catch, the catch comes
on call nine or later. At least one call must intervene.

With fewer than three, K contains at most one slip. Each slip in K
gets a turn before the catch and it takes at least one turn from H
to make any of them. A lone K caller can encounter different tables
only by sitting at the extra 21 in Opposite, leaving no output there.
Otherwise it leaves the same L on both sheets, at most one slip
because a balance would spoil Alike’s silence.

That slip cannot say 21 immediately. It sits at an empty table in
Alike and therefore in Opposite too, by the same argument about 13
above. Again we need the four calls from the fifth traveller’s line.
Six original calls, four more and then 21 make at least eleven.

The helper moved three calls to the other side of the catch.
