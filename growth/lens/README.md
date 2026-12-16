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

## Send someone to find out

First give Dido permission to look down her own road before she leaves. Does she go straight to another house, or must she wait on the way? In the two disputed cases, straight means yes. Try the nine readings alone and use the road only to break a tie. This works at all 36 starts on the untouched post.

There is a catch. Call the passage of 359 at entrance 668 time zero. The roads **already differed at zero**. They still differed at four when the disputed visit took place. In both towns the two entrances traded exits at sixteen. By the time Dido arrived at 78 the sign was right. Someone who knew which entrance would matter could have made the forecast at zero by reading the sign backwards. Dido was asleep.

Now [introduce one letter](gates.py) at time one, before the visit. The referee books the junction, supplies seal 385 and puts it one town ahead on entrance 211 or 577. Each choice takes three knocks to get there. All subsequent motion and switching obey the ordinary post. Run each choice from the same checkpoint in each town. The appointment costs us advance knowledge of where to send someone.

At four the visitor arrives through 665 or 648. Its input has the same setting in both towns. There is one other arrival. The two trade exits after leaving. From here on the other mail can use and change the switch. At 78 read the visitor’s input just before departure. On either route a **wait** means yes. The visitor itself has moved on.

| Wake | What Dido hears through nine | Answer on either spare input | Old forecast | Following calls via 665 | Following calls via 648 |
|---:|---|---|---:|---|---|
| 4,308 | Nine 78s | Yes | 74 | 74 | — — — — 82 |
| 4,334 | Nine 78s | No | 66 | 66 | — — — — 82 |

Each dash is a visit to an entrance where the watch has yet to see 359 since installation at 4,096. Private waits are still omitted.

Compare the positions of all 384 original letters after each knock through 91. Both interventions first move someone off course at eleven. With 665 the two travellers themselves keep their old paths through the tenth report. The first deviation of either comes at 91 or 81 respectively. With 648 it comes at 79 in both towns.

**The visitor can bring back the right answer and spoil the forecast.** Even the four silences and the 82 agree. Keep Dido’s clock running and the 82 comes six knocks after her ninth report in the first town, five in the second.

### Where was the answer at eleven?

For each run subtract the untouched post **in that town**. Compare every switch and every occupied slot. Leave the names off the letters.

At five both routes have written the answer in the same way. The visiting input now leads to 284. Its old road has moved to 669 in the first town, 668 in the second. **Which input got the road** tells us where the other letter arrived at four.

At eleven the experiment through 648 still shows both changes. Through 665 the entire junction agrees with the untouched post. Here is the complete difference for that route, the same in both towns.

* One extra place is occupied, the wait at 1592. Every previously occupied place is still occupied.
* One town ahead, 211 leads to 107 and 215 to 1593.

Put the names back. The first displaced letter is 237 in one town, 142 in the other. The switches never consult those names.

So the two interventions that preserve the forecast leave identical changes at eleven. The two underlying posts remain different. At 78 the visitor’s input tells the truth in each. It would be quite a leap to say the visitor carried the answer for 74 knocks.

## Two turns on one flow

Can two observers finish sooner by taking turns, even when neither can change the journey?

Launch [Toromi’s doubled shear](https://github.com/Protonk/toromi/blob/d057c9b6ae80e2086d0f9bee5a69ebe109687915/experiments/next-observable/README.md) once. A cosine reading rings the opening bell. From then on watch a sine reading. Take a copy of its value and let the copy fade at the rate it would have under heat alone. Call the excess of the live reading over the copy the gain.

Alice waits for one mark of gain. At that instant Dido takes a copy of the **current** reading and waits for one mark herself. Eve keeps her copy from the opening bell and waits for two marks.

**Dido finishes before Eve.** By then Alice’s mark has aged for exactly Dido’s turn. In Eve’s account the two receipts come to

$$
A e^{-17k}+A,
$$

where $A$ is one mark and $k$ is the duration of Dido’s turn. Give Eve the exact total and she can recover $k$. Give her only the two individual receipts and each just says $A$.

Here is what the [Lean check](Flow.lean) has to earn beyond that addition. The cosine at $(2,2,2)$ first reaches $2^{-72}$ at some date $b$ between $2^{-18}$ and $2^{-16}$. Use the sine at $(3,2,2)$ and set $A=2^{-94}$. All three stops exist within $2^{-18}$ of the bell. Eve is short when Dido finishes. She has also been short **at every earlier instant**. This needs checking even with the shortfall in hand.

The certificate at the bell includes a bound on the entire state and two sides of a signed comparison. The first observer passes on the results of [Toromi’s continuation rule](https://github.com/Protonk/toromi/blob/d057c9b6ae80e2086d0f9bee5a69ebe109687915/formal/Toromi/NextHandoff.lean). The mass ceilings go from 16 to 32 to 64. Restarting from each attained state gives the original unforced trajectory throughout each paid interval. Only the comparison copy is reset. The shortfall exceeds $2^{-122}$ in the units of the sine reading. Even an interval of that width enclosing Eve’s gain at Dido’s stop settles which side of two marks she is on.

The stops here grant continuous comparison. The proof supplies no digit expansion of the stopping dates. The post and the flow are separate trials. No letter sets a Fourier coefficient or chooses when the bell rings.

## Let the observers be late

Give each observer a clock that ticks every $2^{-62}$ time units. At a tick, allow one answer.

* Below the requested gain, say **no**.
* Above it by more than $2^{-126}$, say **yes**.
* In between, including both ends, answer either way.

Stop on the first yes. Dido starts at the tick when Alice stops. Eve’s clock keeps going. All three can decide by comparing the lower endpoint of a rational enclosure of width $2^{-126}$ with their target. The allowance is one part in $2^{32}$ of a single mark.

The [finite check in Lean](Ticks.lean) works for **every** choice in that overlap, even if the observers disagree. Dido still finishes before Eve. At that tick Eve is short by more than $2^{-123}$. The exact recovery of Dido’s duration from the total used two exact receipts.

Here is the price of this particular schedule. The gain is zero at the start. Each observer can ask up to $2^{44}$ more times, always moving forward. The signed upper comparison bounds the incoming rate by $2^{-60}/6$. On the tick after a no, the overshoot can therefore be at most

$$
2^{-126} + 2^{-62}(2^{-60}/6) < 2^{-124}.
$$

Even both overshoots together take less than half the guaranteed shortfall. A separate comparison checks that a full payment to Eve could never have slipped back below two marks during the trial.

The opening bell can be late too. Any start in $[2^{-18},2^{-16}]$ works. For example, look at the cosine at $2^{-17}$ and $2^{-16}$. Ring at the first look that certifies at least half the old threshold. At the second look the cosine is at least the whole threshold, by the lower bound $t^4/256$. An enclosure half a threshold wide suffices.

These are bounds on a schedule given the enclosures. Producing that many narrow enclosures of the gain, including the fading reference, is a different cost. The proof never asks for a reading from a future tick to decide what to do now.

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

The same command checks both flow experiments in Lean alone. `two_turns` gives the ordering, margin and continuation. `read_second` recovers Dido’s interval. `from_bounds` and `sampled` check the rational comparison and the schedule.
