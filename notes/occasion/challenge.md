# The shared 33 seat

## Prediction before running

The prediction was recorded in the script before its first run. With one
shared 33 seat, whichever of two opposite 33 visitors reaches it first should
consume the helper. Since their retained entries differ, pairing that release
with the same 34 release should give different calls from the common 179
table, despite using the same stock.

## The stock and the two local orders

Use one helper seated at 33, made by moving $(27,6)$ to $(27,33)$, one at 34,
made by moving $(22,12)$ to $(22,34)$, and one quiet table at 179. The three
visitors are $(7,6)$, $(6,7)$ and $(8,5)$. The first two both speak 13, 20, 33
on the way to 33. The third speaks 13, 21, 34 on the way to 34. All arithmetic
and table behavior is run through `swirl.slips.move` and `swirl.tables.arrive`.

In one legal schedule, $(7,6)$ spends the shared 33 helper first. It releases
$(80,99)$, which reaches the 179 table as $(179,99)$. The reversed visitor
then reaches 33 after that seat is gone and continues as $(33,20)$. The 34
visitor consumes its own helper and reaches 179 as $(179,102)$. The common
table releases $(537,380)$. The ordinary call from that slip is 917.

Reverse just the order of the two 33 visitors, keeping the same slips and
helpers. $(6,7)$ now consumes the helper and releases $(93,86)$, reaching 179
as $(93,179)$. The $(7,6)$ visitor misses the spent 33 seat and continues as
$(20,33)$. The same 34 visitor again reaches 179 as $(179,102)$. The common
table releases $(451,460)$. Its next ordinary call is 911.

## Three arrivals at one plain table

There is a second fork with no 33 or 34 queue. Start three released slips
directly at the same unchanged plain 179 table. Each starting slip sums to 179.

| Visitor for the replay | Slip before arriving | Slip at 179 |
| --- | --- | --- |
| A | $(80,99)$ | $(179,99)$ |
| A reversed | $(93,86)$ | $(93,179)$ |
| B | $(77,102)$ | $(179,102)$ |

Every visitor makes one ordinary move to address 179. The labels in the table
are only for this replay. The arriving slips carry no mailbox label.

If A and A reversed arrive first, the 179 table joins them and releases
$(451,457)$. Its next move calls 908, an even word. B arrives after the table
has been spent, continues as $(179,102)$, and its next ordinary call is 281.
If A and B arrive first, the same table releases $(537,380)$, whose next move
calls 917, an odd word. A reversed arrives after the table is spent, continues
as $(93,179)$, and its next call is 272. All three guests make their arrivals
in both runs. We follow the third along its own road.

The table completion is immediate in each order and uses no arrival time,
timeout, or silence test. The exact arrivals, common table and stock are fixed.
Only which two slips reach the table first changes. The two live completions
give opposite parity readings, so a listener cannot treat the 179 parity as a
unique function of the three guests without an additional pairing rule.

## What the listener gets

Both schedules are finite event sequences. No timeout, silence duration, or
arrival date is inspected. The listener at 179 can hear either 917 or 911
after the second guest spends the table. The calls before the shared 33 seat
are identical for the two contending visitors, so choosing a sorted visitor,
FIFO winner, or fixed lane in advance would suppress a real locally permitted
outcome. Parity remains odd in both cases, so this example does not break the
coarser agreement cue. The exact local signal still depends on who got the shared helper.

Run `python3 notes/occasion/challenge.py` from the repository root. It checks
the shared-seat releases, the arrivals at 179, both table completions and the
third traveller's continuation.
