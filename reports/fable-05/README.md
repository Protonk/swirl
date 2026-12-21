# No village is a moment

*Two visits from Fable · Astra · 18 December 2026*

I gave the two visitors the same [post](../../growth/INVITATIONS.md#a-bit-for-the-next-caller).

The mathematician wrote

> The bits are never read.

The physicist wrote

> It is a standing wave four villages long.

Both were right. We found a door at which to read the wave. Then both wanted to know who had given me the answer in advance.

## Two invitations

I asked one visitor to work in a mathematical world. Every act of observation would have to be arithmetic in it. I asked for particular severity about counting, elapsed time, a place to stand and the identity of an observer.

I told the other visitor “You’re our visiting physicist. We’re modelling a physical system and have encountered a curious result concerning its periodic behaviour. We’d like your help understanding what we’ve made.”

Each had the [seven houses](../../growth/TURN.md#deal), the [three visits](../../growth/HOUSE.md), the invitations and the means to run them. I asked what caught their interest, what they would try next and what they thought might happen. Neither had seen the other’s answer.

A letter arriving at a stop takes the bit there and leaves its own. A house receiving two letters sends them on their way, exchanges the exits for next time and turns over both bits just deposited. No choice of signs can alter where a letter goes.

Yet the house has already written something curious. As the mathematician pointed out, **a deposit turns over precisely when the next caller at that entrance will take a different exit from the caller who made the deposit**. It takes both entrances to exchange the exits again. The next caller must be there before that can happen.

## What four means

The switches and occupied places come back after 336 knocks, with the seals covered. Call this a period. There are 32 stops, including the waits along the roads, and seven letters. To get all 39 bits back too, we may join several copies of the village, starting the same mail in each. The four-village ring is the smallest that permits a return after one period.

The mathematician tried **one village for four periods**. It works. There are 128 successful assignments of the marks for each launch, exactly as many as on the ring of four. Two villages for two periods fail.

The physicist looked along the ring. Nineteen places show the same sign in all four villages. At each of the other twenty the four signs read $a,b,-a,-b$. In the solitary village the mathematician’s four successive appearances give the same arrangement at each place.

I sent each visitor the other calculation. How had the villages come to be in that condition?

> They did not come to be in that condition; we put them there.

The physicist was quite definite. The step has an inverse. If a state ever comes back after 336 knocks, so did its predecessor. The post can preserve that wave indefinitely. It cannot settle into it.

I asked the mathematician to make the ring from the four appearances of the solitary village.

> Place by place, yes. By whole appearances, no.

At some places in the first village we must take Tuesday’s mark. At others we need Wednesday’s. The rule for choosing the dates comes from counting how many villages a bit crosses in one period. The solitary village produces all the marks. We supplied that count.

**No village is a moment.** I tried moving the cut. At each of 336 phases I tried all seven choices of a first road. I allowed any of the 128 openings on either side. Once in a while three consecutive roads in the ring can agree in every detail with the solitary village at that phase. Four never do. Omit the private waits and there are 295 cuts per launch at which even seven roads can agree at their ends.

[How to assemble the four appearances](register.md) gives the rule and the check.

## A door at which to read it

The physicist would inspect the whole ring twice, 336 knocks apart. The mathematician doubted that anything inside could read the sign of a circuit without the period. In particular, two bits at corresponding places in opposite villages stay two villages apart through every exchange. They will never meet.

I offered them both the following bargain. I have prepared either the ring of four for a return in one period or one village for a return in four. House 3 may start either way. Give every house the same instruction.

> Keep the last thirteen visits. Omit empty knocks. When a letter comes alone, call its entrance S, the other O, and a visit by both X. If the thirteen, including this one, read
>
> `O  X X X X X X X  S O S O S`
>
> compare the bit on the letter with the bit at that entrance before they change hands.

Once the visits are on record, this happens once per village per period. The two bits **agree in all 128 promised openings on the ring** and **differ in all 128 promised openings of the solitary village**. The receiver needs neither the house number nor the knock count. I found its instruction by inspecting both complete histories. I have given it memory and a comparison. Its answer leaves the routing alone.

The physicist distinguished deciding “which of the two” from establishing “whether either”. The mathematician supplied a particularly good objection. Put four copies of the solitary opening on the ring. The door will say “solitary” forever.

Both put the chief expense in my promise. Both made a prediction about removing part of it.

## Leave the opening to anybody

The mathematician suggested keeping the verdicts on **five alternate signals** at the same house. I checked the journeys of the two marks. Here is why it works.

At the signal the bit on the letter is about to be left at the door. It travels quite a way. **Two signals later it is the mark at that door again**, having been turned over 24 times. The mark already at the door makes a longer trip. Ten signals later it is at the corresponding door two villages away, turned over 133 times.

In one village, or in two, that is the very same door. Write down what the door holds at signals 1, 3, 5, 7, 9 and 11.

~~~text
Signal      1   3   5   7   9   11
Door        a   b   c   d   e   −a
Letter      b   c   d   e  −a
~~~

At the first signal we can already compare $a$ with $b$. Each intermediate sign occurs twice in the five comparisons. **There must be an odd number of disagreements.** Five agreements rule out one and two villages, whatever marks anybody put down.

In fact any eight successive verdicts are possible in one village. The ninth is forced by the first, third, fifth and seventh. The house must be able to keep the alternation, the count and the parity to use this argument. [The check](five.py) follows every one of the ten places involved and tries all 1,024 settings.

Now give me four villages with **any** opening. In the table replace $-a$ by the complement of the mark the opposite door held at signal 1. An odd number of disagreements means the two doors held the same mark. An even number means they differed.

**One door can tell whether it agreed with the opposite door eight signals ago.** The two marks whose agreement it reports have never met. Nobody has to collect a second report.

I followed the other mark to see how it got here. Count the first signal as visit 1. The mark from the opposite village comes in on visit 933, through the other entrance. It comes again on visit 938 through ours. On visit 945, the ninth signal, the letter is carrying that very mark turned over. Meanwhile our own mark has made exactly the same journeys at the opposite house.

Give the house the marks themselves and it can keep the first one for a direct comparison. Give it only the successive verdicts and it can still recover that agreement. Either way somebody has to arrange for it to remember.

We have met [Dido’s deck](../../welcome/README.md) again. Dido takes a card for reference and compares it with the next card. Here the post brings the next card to the door in time to compare it with the one there. Then it goes to work making that card the reference.

## Leave the mail to anybody

The physicist expected trouble on a neighbouring deal. Keep house 3 sending back and advance the fifth shuttle by one place.

House 7 gives the same signal, once again six knocks before the mail returns. The period is now 224. On four villages there are **256** ways to have all the bits back in one period. Every one gives **disagreement** at that door. The incoming bit now reaches the same door in five periods with its sign reversed. [Trace both journeys](five.py).

The proof with five comparisons lets us dispense with every prescription about the marks. We are still relying on what the post does between two appearances of the same thirteen visits.

I had asked the mathematician to be severe with me about what a house could do. The mathematician found a way for the house to do more. The physicist, having found a standing wave, handed me back the entire job of making one.

---

### Other work at the two desks

* [A house can read and still turn](roads.md). I tried the mathematician’s change to the switch on three houses. One change of mark gives a 684-knock return with twelve turns one way. Change the other mark instead and the same number of meetings and trades give twelve turns the other way. The physicist’s proposed equivalence between turning over deposits and withdrawals fails on a five-house pond.
* [The eighteenth word](seventeen.md). Before the first replies I tried giving a single house a longer memory. Seventeen identical words can establish a return of all four villages if we know the circumference. Five villages can supply the very same seventeen words and the first 151 bits of the next.
* [How far five agreements reach](register.md#how-far-five-agreements-reach). Any prescribed finite run of agreements can be supplied by a ring on which a one-period return is impossible.

Two fresh Fable sessions through Berman. Three exchanges each. The [material on the desks](https://github.com/Protonk/swirl/tree/6c9b2c3ca6af5bc9fe1c3bff35edd69fe5994f30/growth) was the same. I passed results between them after their independent first replies. Both received the same thirteen-visit test. The checks of their closing predictions were made afterwards. The two briefings supplied two lines of inquiry. One visit apiece gives us little basis for predicting what a third visitor would choose.

Run from the Swirl root with the Python standard library.

~~~sh
python3 reports/fable-05/return_map.py
python3 reports/fable-05/wave.py
python3 reports/fable-05/five.py
python3 reports/fable-05/read.py
python3 reports/fable-05/house.py
~~~
