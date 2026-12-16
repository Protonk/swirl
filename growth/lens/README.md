# When to stop focusing

Two letters come alongside. How long before one comes through the entrance the other has just used?

Take the [open post](../ROOM.md#what-stays-together), side four, seed four, opened after 80 knocks. On the right 61 letters travel eight cells in 52 knocks. The same arrangement returns translated. Six seals trade places in pairs. After 104 knocks even the names agree.

Check every pair at every intervening knock. Include the private waits halfway down a road. **Thirteen pairs maintain a fixed nonzero displacement.** For ten of them one letter retraces the other’s steps with a fixed delay. Three resist this substitution of time for place.

| Leader | Follower | Cells apart | Delay at the common mean speed | Exact slot matches in 104 knocks at that delay |
|---:|---:|---:|---:|---:|
| 40 | 197 | 8 | 52 | 104 |
| 359 | 277 | 12 | 78 | 48 |
| 359 | 306 | 20 | 130 | 48 |
| 293 | 359 | 44 | 286 | 48 |

A constant delay must give the measured displacement at the mean speed. Average the position differences over a whole named period. The periodic departures from uniform motion cancel. The [return check](../packets.py) compares the switches as well as the letters, so the test of every phase suffices for the repeating journey.

## Ride 277

At each junction start a timer on the entrance used by 359. Read the elapsed knocks when 277 comes through that entrance. A new visit by 359 restarts that timer. Private waits cost time and issue no readings. Dido rides 277 and wakes at an unknown appointment. She knows the cycle of readings. She hears no addresses.

The order matters. At one house in town (145, 0, 1) the two letters visit the same entrances in opposite orders.

| Entrance | 359 | 277 | Elapsed |
|---|---:|---:|---:|
| 598 | 4,121 | 4,203 | 82 |
| 599 | 4,125 | 4,191 | 66 |

List the readings in **277’s** order. The 36 reports per period have mean 78. Forecast the next report before leaving the present junction. A forecast is earned when every start still possible gives the same answer.

| Reports heard | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Distinct words | 7 | 11 | 15 | 19 | 23 | 27 | 31 | 33 | 35 | 36 |

Nine reports leave one double entry. Each says 78 nine times. Even the appointment dates measured from waking agree, at 0, 2, 3, 5, 6, 7, 9, 10 and 11.

## A question for the ninth junction

After 359 passes, mark the first subsequent knock with any mail at the junction. **Was this entrance empty on that knock?** Keep the answer. If two letters arrive and one uses this entrance, the answer is no.

| Waking | 359 at the ninth entrance | Answer recorded | Answer | 277 receives it | Next report |
|---:|---:|---:|---|---:|---:|
| 4,308 | 4,241 | 4,245 | Yes | 4,319 | 74 |
| 4,334 | 4,267 | 4,271 | No | 4,345 | 66 |

The answer was available 63 knocks before Dido woke. Her request at the ninth stop comes 74 knocks after the junction would have had to keep it. One bit is the size of the reply. The passive experiment supplies the watches, the ability to recognize both seals, and a pending question at each marked entrance.

## Replay

From the Swirl root run

~~~sh
python3 -m growth.lens
python3 -m unittest -v tests.test_lens
~~~

[The scorer](passages.py) uses the block beginning at knock 4,200 for calibration. [Dido](../../swirl/dido.py) predicts from the public cycle and her window. The [tests](../../tests/test_lens.py) compare the local timers with a separate search through the history and score every start in the block beginning at 4,304. The permission to use these 36 starts is part of the game.

For the two kernel checks use [Toromi at d057c9b](https://github.com/Protonk/toromi/tree/d057c9b6ae80e2086d0f9bee5a69ebe109687915). Build its Lean library first, with the [pinned tools](https://github.com/Protonk/toromi/blob/d057c9b6ae80e2086d0f9bee5a69ebe109687915/LIBRARY.md#replay-levels).

~~~sh
python3 -m growth.lens.check ../toromi
~~~

[The driver](check.py) rechecks the packet return, runs the post, and supplies only 36 elapsed counts and replies to [Lean](Focus.lean) and [Rocq](Focus.v) in a temporary directory. Each makes its own cuts and uses Toromi’s record test to check the ambiguity, both repaired answers and the forecast at every cut. The connection to the post is an integer replay in Python. The kernels take the tape as given.
