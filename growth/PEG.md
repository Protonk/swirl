# Eve carries the calendar

In [*The Intercalary Letter*](../papers/the-intercalary-letter/the-intercalary-letter.md) somebody knows exactly where Dido lives. We paid for the message they sent her.

Let them go home.

Eve and her companion travel opposite ways round [one circle](RETURNS.md#who-gets-the-next-turn). A visit from the companion opens a year and brings Dido a letter. Eve will call once or twice before the year ends. **Post the letter with Eve on her last visit of the year.** Dido hears who calls, in order. No one tells her how long she waits.

## The rehearsal

Start both travellers at Dido’s door. Have each go backwards at the usual speed. Drive a peg where they meet for the second time.

Now start the ordinary journeys together at 1. Give Eve a penny, heads up.

* At the peg put tails up.
* At a meeting put heads up.
* At the door show Dido the penny. Heads, keep the letter. Tails, post it.

On visit 597 the two Didos of the paper have heard the same 597 callers. Here is the end of Eve’s journey to each.

| Door | Peg | Last three contacts | Letter |
|---|---|---|---|
| $7/4$ | $14/9$ | Peg, meeting, door | Keep |
| $1751/1000$ | $1751/1125$ | Meeting, peg, door | Post |

Between meetings Eve walks $b=\log(3/2)$ and her companion walks $a=\log(4/3)$. Their arcs partition the perimeter $L=\log 2$, so each trip brings Dido one caller. In two trips Eve walks a whole lap and an extra stretch

$$
w=2b-L=b-a=\log(9/8).
$$

The peg is that far short of the door. Suppose Eve has walked $u$ since the last meeting when she calls. She can fit in another call before the second meeting from that departure exactly when $u+L<2b$. This says $u<w$. Equivalently, she has met her companion since passing the peg. Heads means Eve calls next.

That proves the rule for every year. Keep the paper’s doors, $1.750$ through $1.751$, and exclude meetings at a door or peg during play. Number the departure zero.

## Let them go forward

Start them at Dido’s door again. At their second meeting the companion has walked $2a$. **Finish the lap. Walk the last stretch once more.** Drive the peg there.

The remaining distance was $L-2a=w$. At unchanged speed the companion can do this by repeating the elapsed time from the second meeting to the door. The clock needs no agreed units. It must be able to repeat one interval.

Checking a peg takes less equipment. Leave together from it and look for Dido’s door at the second meeting. A single coincidence settles the question. If Dido can choose where to live, she can put her door there.

## The wrong address

Call the step from one meeting to the next $F$. On the numbered rim multiply by $3/2$ and halve any result of 2 or more. A peg at $P$ serves the door $F^2(P)$ exactly.

Move the peg a little. Leave the house alone. Compare the old address with the one the peg now serves. Take the displacement smaller than $w$, with both addresses on the opening arc visited by the companion. The first mistake comes **one visit before the two addresses get different callers**.

Indeed, until a meeting falls between the doors the callers agree. Eve sees the same face of the penny at both, since neither peg nor meeting lies between them. On the first trip that separates them the callers differ. The preceding caller at both had to be Eve, since her companion never calls twice running. She showed both the same penny. Only one of them owed her the letter.

Any such nonzero displacement eventually matters. No positive power of three is a power of two, so $b/L$ is irrational. Among sufficiently many meetings two lie closer together than the displacement. Taking their index difference as a stride gives a walk in steps that small in one direction or the other. It must enter the gap.

## Count meetings instead

Fix the door. Allow the travellers to mark any forward reunion from it. They can leave together again from any mark they have made. Every mark is still $F^k(D)$ for some positive $k$, where $D$ is the door. Passing the check would require $F^{k+2}(D)=D$.

Try a shorter promise. The referee tries each positive count in turn and stops at the first peg that works through the named visit.

| Through visit | Door $1.750$ | Door $1.751$ |
|---:|---:|---:|
| 596 | 357 | 304 |
| 597 | 663 | 663 |

Use 663 at both houses and at one between them. The peg travels with the house in each rehearsal.

| Door | First wrong decision | What Eve did |
|---:|---:|---|
| 1.750 | 14,203 | Took the letter early |
| 1.75025 | 597 | Took the letter early |
| 1.751 | 7,247 | Took the letter early |

The meeting that decides visit 597 is $t=F^{598}(1)=1.7502674997\ldots$. Peg 663 changes its vote where it coincides with meeting 596. That happens at $F^{-67}(1)=2^{107}/3^{67}=1.7501910950\ldots$. The middle house is between the two cuts.

Even a finite collection of forward marks fixed in advance misses a distinction here. Imagine the door at $t$ for a moment. Its forward marks are meetings **after** 598 on the ordinary journey. None coincides with a meeting up to Eve’s call on 597. Move the door a sufficiently small distance either way, carrying its marks along. All the contact orders through that call survive. The required answer changes. This argument grants memory of every contact. The rehearsal starts at the door with no other reference and supplies no preview of the ordinary run.

## Two bad pegs

Plant pegs at meetings 304 and 663. Leave a flag two meetings after each, at 306 and 665. Walk once round from Dido’s door in Eve’s direction.

~~~text
Door      665      304      663      306      Door
~~~

The arc from peg 304 to peg 663 misses the door. Advance the arc two meetings. It runs from 306 to 665 and contains the door. So the right peg lies between the two pegs. The walkers can certify this by order alone. Take the flags away.

Give each peg its own penny. At a meeting put both heads up. At a peg put its penny tails up. At the door, if they agree, use the old rule. If they differ, **ask**. A meeting since the nearer peg settles it for both. No meeting since the farther peg also settles it for both. Only three replies are needed.

At 1.75025 and 1.751 the first request comes on visit 597. In both journeys Eve’s last four contacts are

~~~text
Peg 304      Meeting      Peg 663      Door
~~~

All 1,643 contacts since launch agree, right through the door. Dido has heard the same callers too. The first Dido owes a keep. The second owes a post.

Give them a helper who answers each request in time. Count the requests through 100,000 visits. Try paying for a longer rehearsal.

| Pegs | Meetings to lay four marks | 1.750 | 1.75025 | 1.751 |
|---|---:|---:|---:|---:|
| 304 and 663 | 665 | 154 | 154 | 153 |
| 15,599 and 663 | 15,601 | 8 | 10 | 8 |

Each setup also uses the inspection lap. These are the calls for help this rule makes. The paper’s seven bits select an entire public forecast at launch.

## Replay

~~~sh
python3 -m growth.peg
python3 -m unittest -v tests.test_peg
~~~

The [journey](peg.py) merges meetings and landmark crossings along Eve’s unrolled path by integer comparison. [Eve](../swirl/dido.py) gets one contact at a time. Only after she answers does the scorer consult the [other calendar](returns.py) for the next caller. The [tests](../tests/test_peg.py) check all eleven rows through 10,000 visits, both orders of the last two events before the door at the 947th binary place, and the two complete records at the first request.

Try moving the peg at $7/4$ by multiplying its label by $9999/10000$, then by $10001/10000$ in a separate run.

~~~python
from fractions import Fraction
from growth.peg import DIDO, first_stop, repeat_interval

for n in (9999, 10001):
    peg = repeat_interval(DIDO) * Fraction(n, 10000)
    print(first_stop(DIDO, peg, 15000))
~~~

With pegs 304 and 663 at 1.75025, Dido needs help at the first disagreement. At the second, could she answer from the calls she has heard since the first?
