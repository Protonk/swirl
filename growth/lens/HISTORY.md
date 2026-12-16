# Can I keep my clock?

On knock 58, while [17 is handing the note to 153](CLOCK.md), two other letters meet at 504 and 511. They join a circuit of 48 places to one of 204. A twelve-position hand will serve for this operation. So will a six.

At 51 one of these two, 218, was on the same circuit as 17. The other, 122, was on a circuit of ten.

Which clock will serve for the history they have just brought together?

## Where to stop counting

Start with the place occupied by 17 at 51. Include every place reachable by following any of the maps under consideration, in any order. Each map is a permutation on a finite post, so this includes the way back too. Give each place one reading that must advance one position along every arrow of every included map.

| Maps included | Letters | Places | Largest hand |
|---|---:|---:|---:|
| 51 through 53 | 10 | 54 | 6 |
| 51 through 58 | 11 | 60 | 6 |
| 51 through 59 | 76 | 380 | 2 |

The exchange at 58 appears on the map at 59. Its inclusion brings in the earlier ten. Any common size must now divide both six and ten.

We can even arrange for **every circuit on every map** in the question to admit a six.

## Two sixes

Take the ordinary straight post, side four, seed 5. Work at junction 40.

| Knock | Who trades | What happens |
|---|---|---|
| 80 | 91 and 271 | 102 splits into 48 and 54 |
| 84 | 271 and 143 | 48 and 54 join into 102 |

On these places nothing else changes. Each operation admits a six-position hand. Lay out the readings for the first. Keep them.

Two letters trading exits must have the same reading. Each destination has to be one step ahead of **either** input. And all letters take one step per knock. So two letters that ever trade must have had equal readings at the opening.

At 80, then, 91 and 271 agree. For the second exchange to work, 271 and 143 must also have agreed at 80.

**At 84, letter 91 reaches the very place where 143 was at 80.**

Four steps must leave the hand unchanged. The size must divide four as well as 102. Two works. A clerk starting afresh at either exchange will offer six.

## What Dido asks for

She asks each letter for one [invitation](../INVITATIONS.md). At the opening put each seal in chalk at its present place, including private waits. Count hops to the first chalk reached after departure. Send the guest's name, the name in chalk and the count. Finish the trip even if the period of interest has ended.

She asks each junction for the pairs of names that traded in the period. Exactly two callers cause a trade. Include no other encounters. She needs each pair only once. The dates and order may go.

This permission costs a common opening and closing, chalk that lasts through the readings, names, hop counts and delivery of the reports. The [experiment](history.py) pools reports and dates the last one written. It supplies no travel time for getting them to Dido. In the second example the last report about maps 80 through 85 is written at 86.

### Setting the hands

Put the chosen traveller at zero. Follow invitations, adding the reported counts. Cross a trade in either direction for free. On reaching a name for the first time, keep the total. On reaching it again, take the difference from the total already there. The [reader](../../swirl/dido.py) takes the greatest common divisor of all these differences in absolute value. Reduce the first totals modulo this number for the opening readings.

Any hand that works divides every difference. Conversely reduction makes every report come out right. Following invitations alone eventually returns home with a positive total, so there is a largest size.

Each invitation covers a stretch of the opening circuit up to the next occupied place. The actual letter traverses the stretch because each vacant input keeps its exit until used. Count forward from the guest's reading along this stretch. The next host's reading fits. This paints all opening roads in the component.

Suppose the painting has worked through the present knock. The letters have all advanced the same number of times. Each pair due to trade started alike by construction. They agree now. The exchanged exits therefore work, even if several pairs trade at once. This proves sufficiency through the last requested map. The opening circles linked by these trades are exactly the component in the table. A trade connects its two inputs through a shared destination on successive maps. No new arrow can leave this collection.

The [Lean theorem](Relay.lean) `Swirl.History.undated` proves the equivalence between survival of a given opening painting and agreement at the opening of every pair that trades. The [independent check](../../tests/test_clock_history.py) propagates faces directly along all the arrows. It tries every permutation and nonempty placement on four slots for five departures, the examples here and longer stretches of the three launches in [Which clock survives?](CLOCK.md).

~~~sh
python3 -m growth.lens.history
python3 -m unittest -v tests.test_clock_history
python3 -m growth.lens.check ../toromi
~~~
