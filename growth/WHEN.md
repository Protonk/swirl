# How old was the street?

Dido lives at corner 240. Two callers are due every fourth knock. On the fifth occasion when fewer come, she wakes up.

**How many knocks had the post already spent?**

Start her clock at zero. She can tell one caller from two. She knows the street completely except for the starting positions of four switches. Nobody saved her the dates of the first four shortages.

~~~sh
python3 -m growth.chronology
~~~

## Two films

A visiting mathematician made [this street](street.py) to grow a double star. Take a diagonal chain of 340 squares in the [open post](ROOM.md). Square 30 joins corners 30 and 31. The chain runs from −10 to 330. Each square has a four-step road. Put a letter on each, at the even corner, and take two away, at 0 and 6. Set some of the starting exits across. Release the letters.

At every junction exactly two callers exchange exits **after** leaving, for whoever comes next. A lone caller takes the exit as it stands. The two absences travel.

Try the visitor’s road 20261216. Change just the switch at 100. Film every occupied entrance with the seals covered.

| Film | First road | Second road |
| --- | ---: | ---: |
| From opening | 0–516 | 0–516 |
| Ending at Dido’s waking | 700–1,416 | 708–1,424 |

The two early films agree frame for frame. So do the two late films. At waking, the effective exits differ at just one corner. It’s **96**.

Keep the interval between the films and the discrepancy is easy to find. The visitor had given us a messenger who reached Dido’s house at 656 on both roads. Someone who counted from that delivery could tell 760 from 768. Dido slept through it.

## What comes back

Let the switches at 98, 99, 100 and 101 start either way. All sixteen openings are public possibilities. Call an appointment short when fewer than two arrive. Count the waking call as Dido’s first short one.

For the first 3,875 knocks her whole record is the same in every case. By 16,412 she can tell the date on every street. Consider two settings in increasing corner order, with a 1 for crossed exits.

| Setting | Age at waking | Eleventh short call | Forty-seventh short call |
| --- | ---: | ---: | ---: |
| 1000 | 1,424 | +3,876 | +16,412 |
| 1001 | 1,432 | +3,876 | +16,428 |

These records first differ at +16,412. On the second street **two people come**. She can answer then.

## Give her a three-position hand

Dispense with the clock that counts knocks. Every appointment up to the forty-seventh short call has at least one caller, on all sixteen streets. She hears them arrive together or alone.

Start the hand on zero at waking. Advance it once for each subsequent appointment, round and round through zero, one, two. Count lone visits separately. Copy the hand at the eleventh and forty-seventh lone visits. She can now use this table.

| First copy ↓ / second copy → | 0 | 1 | 2 |
| --- | ---: | ---: | ---: |
| 0 | 1,432 | 1,416 | 1,424 |
| 1 | 1,424 | 1,432 | 1,440 |
| 2 | 1,440 | 1,448 | 1,432 |

Here is the [finite check](../tests/test_chronology.py) behind [her arithmetic](../swirl/dido.py). Start at 1100. Let $e$ count the even switches changed and $o$ the odd ones. Each ranges from zero to two. On this deal the three dates are

$$
\begin{aligned}
\text{waking} &= 1416 + 8(e+o),\\
\text{eleventh since waking} &= 3876 + 16e,\\
\text{forty-seventh since waking} &= 16396 + 16(o-e).
\end{aligned}
$$

Divide the last two by four to count appointments from zero. The first hand reading gives $e$ outright. Add it to the second reading, subtract one and take the remainder modulo three to get $o$. A two-position hand read on those same visits shows one both times on every street. The small hand trades a little waiting for a simpler clock. The last street has to wait until +16,428.

## Let the street go on

Leave the launch and the first 340 squares alone. From corner 330 onward, set two successive switches crossed, two straight, two crossed, two straight, continuing forever. Give each new square its ordinary letter.

On every street the two absences reach 330 at +464 and +500. Both go straight on up the street. Here is why.

Number the visits to the diagonal from zero, one visit every two knocks. While the street is full, the active corners at visit $n$ have each had $\lfloor n/2\rfloor$ opportunities to exchange exits. The leader reaches 330 on a multiple of four visits. It needs a crossed exit there. Farther on, the parity of the number of earlier opportunities changes every two corners. Choose the starting switches to keep the exit crossed on arrival. The second absence is eighteen visits behind. That gives each corner nine extra opportunities. The leader cost it one. The exit is crossed again.

Dido hears lone callers at 0, 8, 12, 16 and 24. From then on she hears two at every appointment. All five ages give her the same lifetime of calls.

This last deal grants an infinite supply of occupied squares. For any specified finite watch, enough extra squares put the new end out of reach for that watch.

[Anna can still get through](CALENDARS.md). She has to keep the right letter.

## Check the street

[The short run](chronology.py) follows the missing places. A full street has one seat per square at every diagonal visit. Two arrivals swap the future exits and still fill both next seats. Either kind of shortage skips exactly one swap. At a terminal corner there is one road and no swap. Between diagonal visits each square has a side corner to itself.

~~~sh
python3 -m unittest -v tests.test_chronology
python3 -m growth.chronology --check
~~~

The longer run plays the [ordinary post](room.py) and compares every occupied entrance at every knock through 18,000 on all sixteen streets. It checks both films, then the first part of each extension through +504 with an end at 360. The argument above takes over from there.
