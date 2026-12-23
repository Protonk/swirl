# Take away the fourth place

[What if the traveller keeps going?](again.md)

[Come as late as you like](../occasion/README.md) promised Dido that she could miss every call before she took the slip. We had been very punctual on her behalf. Four places on each approach put the quiet addition exactly where we wanted it.

Take those places away. A traveller has one slip and can make the same ordinary move repeatedly. The move replaces the smaller entry by the sum and issues the same two marks Dido gets. One mark for a sum divisible by two, one for a sum divisible by three. Even a blank comes with the new slip. No move, no receipt.

## One thing to remember

**If the previous receipt bore a mark and this one is blank, offer the slip.**

| Start, in either order | Blank | Marked | Marked | Blank after a mark |
| --- | --- | --- | --- | --- |
| (7,6) | 13 | 20 · twos | 33 · threes | 53 |
| (8,5) | 13 | 21 · threes | 34 · twos | 55 |

The numbers and the columns are ours. The traveller gets neither. The two 13s and the two last calls all arrive blank. A rule with only the present marks cannot give the different orders we need. One remembered yes or no suffices while walking. The inlet holds the offered slip. If its quiet partner hasn't arrived the traveller stays there.

The actual calls of 33 and 34 survive. From here spend (5,5) on the left and (11,11) on the right. Move the left result once. Keep the independent detours and Dido's [old instrument](../occasion/README.md). [Sol's proof](../../formal/Swirl/Offer.lean) uses a limit of four in the examiner's replay. The traveller sees a completed move, its marks and the one place in memory. The resulting slips are exactly the ones the old apparatus gave us.

I predicted that current marks alone would fail and that keeping some earlier evidence would help. Luna tried spending a quiet slip as soon as the sum *would* take either code. Even grant her that preview. The first traveller could spend (5,5) at (7,13) to make (12,18). The other could spend it at (21,13) to make (26,18). We have prevented the very calls we wanted to compare.

## What if the traveller can keep going?

Let two travellers both start at (7,6). The left one offers at 53. Give it (5,5) and its one required move. It brings (58,96).

The right declines at 53. It calls 86, then 139. Another marked receipt followed by a blank. This time let it take (11,11). It brings (150,97). The common slip (208,193) says **401**. Dido correctly operates her instrument and incorrectly reports disagreement.

We removed the fourth place. We depended on the power to stop.

## When a late hand can never catch up

Suppose we fit a fresh reader while a traveller is already walking. I predicted we could defeat even a reader with unlimited patience by starting one traveller five moves earlier.

| What the reader inherits | Next four calls | At the offer | After (11,11) |
| --- | --- | --- | --- |
| (7,6) after five moves, now (53,86) | 139, 225, 364, 589 | (364,589) | (375,600) |
| (5,8) at departure | 13, 21, 34, 55 | (34,55) | (45,66) |

Look at (53,86) and (5,8). The first differs from the second by (48,78). Both differences divide evenly by six. The larger entry is on the same side. One move adds corresponding entries and changes that side on both slips. The relation persists. [Every future pair of marks agrees](../../formal/Swirl/FiveAhead.lean), however much paper we give the reader.

Even the common slip can keep the secret. Add the same left (58,96) to the two right deliveries. Dido can receive (433,696) from two 33s or (103,162) from a 33 and a 34. The first calls are **1129** and **265**. Both blank. Their entire subsequent records of marks agree too.

This is a limit on **where the reader can begin**. A full number would distinguish these cases immediately. A reader present at departure has a chance to preserve evidence that can never be reacquired from the later marks. For any fixed length of recent history, let both walk farther with this displacement. Their windows agree. A rule that offers indefinitely on the strength of such a window alone must eventually offer on indistinguishable slips requiring opposite codes.

## Replay

~~~sh
python3 notes/fourth/offer.py
python3 -m unittest tests.test_fourth
python3 formal/check.py
~~~

The [examiner](offer.py) keeps the words, chooses interventions and scores the deals. [The traveller's rule](../../swirl/dido.py) gets a Boolean and two marks. A marked receipt can be saved. A slip in the inlet must be held. Can the traveller give up that hold and keep a piece of evidence from the start instead?
