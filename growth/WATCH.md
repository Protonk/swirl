# Two letters for a watch

**Repeat the interval you have just lived through.**

In [Eve carries the calendar](PEG.md#let-them-go-forward) Eve and her companion set out from Dido’s door in opposite directions. At their second meeting, start the watch. When the companion gets back to the door, ask the watch to repeat itself. Keep walking. At the bell drive a peg.

Leave together from the peg. If the second meeting is at the door, we have placed it exactly. In ordinary play the peg lets Eve take Dido’s letter on her last call before the companion comes round again. Dido hears the callers in order. She gets the result of the peg check and no account of the rehearsal.

Give the companion [the seven houses](TURN.md#deal) and two letters.

## The first journey

Let house 3 start by sending letters through. Start all seven letters at the second meeting. Letter 4 is the hand of the watch. Its place determines how long the whole post waits before the next knock. At phase zero wait one pulse, at phase one wait two, and so on. At the knock send everybody and exchange the exits at each house that sent two. Once a letter arrives it can tell if it has company.

Write 4.1 for road 4, phase 1. Home is 4.0. The star marks an arrival with company.

~~~text
                      1     2     3     4     1       part of 2
First letter       4.0 → 4.1 → 4.2 → 4.3 → 4.0* → 4.1  | door
~~~

The referee measures time at the companion’s ordinary pace. The perimeter is $\log 2$ and the companion travels $\log(4/3)$ between meetings. The finish of the lap takes $T=\log(9/8)$. A pulse lasts $\log q$ with $q=101/100$. Since $q^{11}<9/8<q^{13}$, Dido’s door interrupts the sixth wait. No whole number of pulses would do. A positive power of $q$ has a factor of 101 in its reduced numerator.

Grant a brake that can hold the hand **where it is inside a wait**. Leave the letter there as a mark, outside the traffic. Another letter can touch the mark as it passes. If the door and a knock coincide, complete the knock first. The door, launch and bell signals cost no time in this trial. The letters see no dates, pulse counts or deadline.

## Three replies

**Live.** Keep the exits and the other six letters just as they stand. Start the spare letter at home with the same seal. If someone else occupies home, decline the job. Ring on touching the mark.

~~~text
                      1     4     1     2     3       part of 2
Second letter      4.0 → 3.3 → 3.0 → 3.1 → 3.2 → 4.1  | bell
~~~

The second letter takes a detour and rings exactly on time. Change the prices of the phases as you please, keeping the door in that sixth wait. The two rows still pay for the same collection of phases, provided the same phase costs the same on either road.

**Fresh.** Keep an identical post ready at the original opening. Start it at the door and compare corresponding slots. The second letter touches the mark after just one knock and the unfinished wait.

**Undo.** Give the spare the first letter’s place. Unwind the unfinished part, then run the actual post backwards, paying for each restored slot. Ring at the beginning of the wait at home. One knock suffices here too. On the outward journey the hand had already come home once.

Both short replies miss ten pulses. Both post early on visit 4 at the door $7/4$. Even with the live reply, discarding just the unfinished part costs Dido a letter on visit 38.

## What to flip for

Give the hand a penny. Start it heads up. Flip it on arrival with company. Leave the face at the mark for comparison. In reverse inherit the penny, undo each flip before leaving the slot and look for heads at home. In either direction ring only when the faces agree.

Fresh and undo now pass over the first opportunity and ring at the second. Live goes silent. In **2,088 knocks** the second letter touches the mark **105 times**, always with the wrong face. Every exit, every named letter and the penny return to their opening state for the reply. The next 2,088 knocks will do the same.

Spend the penny differently. Mark the launching slot and flip on each return there, even if alone. Exclude launch itself. The live bell rings after thirteen knocks and Dido keeps a letter too long on visit 2.

Cover the penny. Try stopping the first journey ten pulses earlier. The mark in 4.1 is identical down to the point inside the wait. A fresh post given that mark receives the same instructions for two different intervals. Uncover the penny. One return home separates them. This is where [*What Must Be Put Right*][repair] bears on the watch. The stopped reading is correct on both occasions. The next person has to act on it.

## Take the brake away

**Chase.** Leave the first post running. At the door start a fresh copy at twice the rate. Ring when the hands coincide in slot, progress through the wait and, if fitted, penny face.

After a further time $s$ the hands have lived through $T+s$ and $2s$. At $s=T$ the histories agree all the way from launch. Can the hands agree sooner?

| Knocks by first hand | Knocks by pursuer | Meeting place | Penny flipped on company |
|---:|---:|---|---|
| 6 | 2 | 4.2 | Tails and heads |
| 9 | 9 | 3.3 | Heads and heads |

Without pennies the first contact costs Dido the same ten pulses. With them the second contact puts the peg at $14/9$ exactly.

This spends an exact two-to-one drive and continuous comparison. The referee merges two streams of knocks. Write $z$ for the factor whose logarithm is the time since the door. Measure the entry factors $a$ and $b$ on the respective drives relative to the door, so the first can be less than 1. The progress factors are $z/a$ and $z^2/b$. At a common slot check whether $z=b/a$ falls in both waits. Include the opening of a wait and exclude its end. At a tie advance both posts. All these comparisons use rational numbers.

## How long can I borrow it?

Try every seal as hand in each of the two openings at house 3. Count exact repetitions of the interval to Dido’s door, out of fourteen.

| Reply | Bare | Flip with company | Flip at home |
|---|---:|---:|---:|
| Live | 5 | 2 | 10 |
| Fresh | 5 | 8 | 14 |
| Undo | 5 | 8 | 14 |
| Chase | 5 | 6 | 14 |

One live launch is occupied in each column (letter 2, through). Three live watches with company pennies repeat forever in silence. All the other misses ring at the wrong time.

**With the home penny, fresh, undo and chase work for every interval shorter than twenty pulses in these fourteen deals.** Include cuts anywhere inside a wait.

Here is a finite check of the continuous claim. List the slot entrances from launch up to but excluding pulse 40. Whenever a slot and face repeat at times $u<t$ in pulses, record $2t-u$. The [check](../tests/test_watch.py) finds a minimum of 40. In particular no such repeat occurs before 20. Fresh and undo therefore have unique stops below that bound.

In a premature chase contact the leader is older. Let the common progress inside the wait be $h$ pulses. The leader’s age is $t+h$, the pursuer’s $u+h$. Twice the interval being copied, in pulses, is $2t-u+h$. For an interval below twenty both hands are younger than forty at any premature contact. The list rules it out.

At exactly twenty pulses letter 4 in the through opening has just reached home for the second time. All three bells ring immediately.

## Let the companion wait

Go back to the live detour with a bare hand. Add a wait of $\log(10001/10000)$ at 3.0. Only the second journey visits it. Separately let the companion pause at Dido’s door for that long before walking on. Try a watch driven by elapsed time and another driven by the companion’s progress. The second stands still during the pause.

| Extra wait at 3.0 | Pause at the door | Elapsed time | Travel |
|---|---|---|---|
| No | No | Exact | Exact |
| No | Yes | Post early at 14,203 | Exact |
| Yes | No | Keep too long at 12,873 | Keep too long at 12,873 |
| Yes | Yes | Exact | Keep too long at 12,873 |

Every exact peg passes the second-meeting check. For the others the [scorer](peg.py) compares Eve’s decisions at $7/4$ with the next caller through the first error, allowing 15,000 visits. The last row gives the elapsed-time watch a longer reply and subtracts the same wait from the walk. **Dido can check the peg and post every letter correctly forever without discovering either delay.**

## Replay

~~~sh
python3 -m growth.watch
python3 -m unittest -v tests.test_watch
~~~

The [post and referee](watch.py) keep the trajectories. The [hand](../swirl/dido.py) gets local arrival signals and compares faces at contact. Road numbers start at zero in the code.

Try moving the home mark one slot along the first letter’s journey. How much of the twenty-pulse promise survives?

[repair]: https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/what-must-be-put-right/WHAT-MUST-BE-PUT-RIGHT.md
