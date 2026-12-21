# Who sits after thirteen?

[Opposite](../../site/freehand/index.html#1/13.500,13.200.8.13,13.700,107.800/5.3.400,3.5.600/8,1)
· [Alike](../../site/freehand/index.html#1/13.500,13.200.8.13,13.700,107.800/5.3.400,5.3.600/8,1)

Can you do the [clerk's job](../../the-watch/LOG.md#what-we-have)
without touching either sheet after release? Cover the queue. Watch the
three tables at 13, oldest first. Which one gets the sixth call?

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
