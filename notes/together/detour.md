# May I make another addition?

Take the papers from [the last trial](README.md#what-would-you-take-away-next). They bear (993,498) and (89,46). At five and eleven steps they give a live join. At six and eleven they stop.

**Let the first person decide whether to do that extra work.** Move the ends of the roads. At 34 and 41 the join is (31446914150,38879265465). At 35 and 41 it’s (31446914150,50882175936). Either will go on.

Nobody needs a record of that decision. The first person can make one ordinary addition before handing the paper to the first station. The other person needs no change of orders.

I expected five or six steps against 83 would do. They do. We can spend less. Then we changed who gets a choice.

| Permission | Shortest roads before any extra work | Additions we supply |
| --- | --- | ---: |
| Both follow the roads exactly | 5 and 11 | 16 |
| I may make one more addition | 10 and 65, or 34 and 41 | 75 |
| Either of us may do it, at most one of us | 83 and 118 | 201 |
| Each of us may decide separately | 174 and 999 | 1,173 |

These prices count ordinary additions on the two fixed roads. Add the work we chose to do, then one join. As before, the builder can choose the lengths in advance. We supply no final mirror checks or contact between the hands.

**Who keeps the two of us from saying yes?** The third order needs someone or something to do that. For example, give one person the sole extra opportunity before we separate. If the same two roads are to work whichever person gets it, the third price applies. Give us the freedom to act independently and we need the last line.

## An actual failure of the third order

[Make two deliveries](replay.py) that will cancel at 84 and 119. Keep those very inputs for each trial.

```python
from notes.together.replay import collision, share
from swirl.slips import move

a, b, _ = collision(84, 119)
for i, j in [(83, 118), (84, 118), (83, 119), (84, 119)]:
    joined = share(a["leaving"], b["leaving"], i, j)
    print(i, j, move(joined) is not None)
```

Only the fourth fails. In this instance even both last mirror checks would have let the travellers out.

## Why the lengths work

[Write each gap](shorter.md#defeat-a-proposed-pair) as $aD-bx$. A modulus dividing both height coefficients gets rid of both heights. All that matters for the calculation is which remainder each small mark would leave. Here are the four possibilities when each worker can take a step.

| Actual walks | Modulus | First gap, for 3 or 5 | Second gap, for 3 or 5 |
| --- | ---: | --- | --- |
| 174, 999 | 75025 | 10946, 68260 | 3, 5 |
| 175, 999 | 21 | 3, 5 | 18, 2 |
| 174, 1000 | 13 | 11, 1 | 2, 12 |
| 175, 1000 | 89 | 3, 5 | 13, 81 |

In every row the two lists are disjoint. [Lean](../../formal/Swirl/Detour.lean) checks the arithmetic and the resulting live joins. These moduli are tools for checking the construction. No traveller uses one.

To rule out shorter roads [the bench](detour.py) tests every pair of nonnegative lengths in order of increasing total, stopping after the first successful total for each permission. It uses symmetry only where the two permissions can be exchanged. For a pair to fail, one allowed combination of extra moves and one pair of small marks must permit equal gaps. The [divisibility test](shorter.md) is exact because a solution can always be raised to the heights needed for actual first meetings. This is a finite search over road lengths with no upper bound imposed on the arriving numbers.

Run `python3 -m notes.together.detour` and `python3 -m unittest -v tests.test_detour` from the repository root.

## A question for the next watch

These lengths buy freedom to make an extra addition. Can we give the travellers that freedom **and** keep the numbers small enough for someone else to do useful work with them? What would we need to let the two papers do to each other on the way?
