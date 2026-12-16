# One Bit Is All You Need

**Abstract.** A galaxy can turn either way with the same history of every distance between its stars. Alice sends two letters round it. When the mail obeys the same rule as the stars, the letters tie. On either side of the tie, Dido can read the turn from the winner if she knows the postal rule.

> Can an inhabitant of a galaxy tell another inhabitant which way their galaxy is rotating?

Alice, Dido and Eve live on three stars equally spaced round a circle. Mark the three places they occupy now. Alice will visit both of the other places. **Whose will she visit first?**

Call the two answers Dido's way and Eve's way. This saves the inhabitants a trip above the galaxy to decide which side is up.

## Give them every ruler

Take $N$ equal stars in a plane. Each pair exchanges equal and opposite changes of velocity along the line joining them. Choose coordinates in which the centroid starts at rest at zero. The rule is

$$
\ddot q_i=\frac{1}{N}\sum_j(q_j-q_i)=-q_i.
$$

The exchanges sum to zero, so the centroid stays put. Turn every initial position through the same quarter turn to get that star's initial velocity. Either choice gives a rigid rotation, since the star starting at $q$ with velocity $v$ follows $q\cos t+v\sin t$. Put our three stars on the unit circle. Add as many others as you like with their positions summing to zero.

Give Dido every distance between stars at every instant. Both plays give the same numbers forever.

## Give them a post

Alice sends two letters at once. Each station forwards immediately on first contact.

~~~text
0     Alice     Dido     Eve      Alice
1     Alice     Eve      Dido     Alice
~~~

The first letter home sets a switch to its number. A tie leaves it blank. Seal the relays. Dido gets just the switch with her rulers. She gets no clock readings.

At each departure launch copies in every direction at initial speed five relative to the sender. Only the addressed star can forward the letter. A copy at $p$ takes part in the motion at strength $m$, fixed for the whole race, with $0\le m\le2$. The copies make no change to the stars.

$$
\ddot p=\frac{m}{N}\sum_j(q_j-p)=-mp.
$$

At zero the mail coasts. At one it moves by the very rule the stars use. At two it takes twice the acceleration a star would have at the same place.

Suppose letter 1 gets home first. Try giving Dido the answer at zero and at two.

<!-- page break -->

## The race

Alice turns Dido's way. Here are the investigator's times. Reversing the turn swaps the columns.

| Strength | Letter 0 | Letter 1 |
|---:|---:|---:|
| 0 | 1.076209 | 1.066937 |
| 1 | 1.061225 | 1.061225 |
| 2 | 1.047108 | 1.056269 |

Set the axes afresh at a departure so the sender is at $(1,0)$ and moving at $(0,1)$. After time $t$ the copies lie on a circle of centre $(a,b)$ and radius $5b$, where

$$
a=\cos(\sqrt m\,t),\qquad b=\frac{\sin(\sqrt m\,t)}{\sqrt m},\qquad b=t\text{ at }m=0.
$$

Each copy has position $a$ times its starting point plus $b$ times its launch velocity. At strength one the centre follows the sender. Both neighbours stay $\sqrt3$ away. The tie is exact.

Each receiver meets the front once in the first half unit. There $b'=a\ge1-t^2\ge3/4$. The radius grows at speed at least $15/4$. The receiver moves at speed one and the centre at $\sqrt{a^2+m^2 b^2}\le\sqrt2$ since $a^2+mb^2=1$. By $t=1/2$ we have $b\ge t-t^3/3=11/24$. The radius then exceeds even $1+\sqrt{1+t^2}$, an upper bound on the separation since $b\le t$.

## Which letter wins?

Write $\theta=2\pi/3$. The receivers are at angles $t+\theta$ along the turn and $t-\theta$ against it. Their squared distances from the centre of the pulse differ by

$$
d_+^2-d_-^2=4\sin\theta\,(a\sin t-b\cos t).
$$

The bracket starts at zero. Since $a'=-mb$ and $b'=a$, its derivative is $(1-m)b\sin t$. It keeps that sign until contact. The nearer receiver meets the front first.

Below one the letter going against the turn wins every leg. Above one the letter going with it wins every leg. A trip to Dido and straight back takes one leg each way and tells Alice nothing.

Letter 1 won. With coasting mail Dido says “Alice visits me first.” With double strength she says “Eve.” The rulers and the switch agree on both plays.

**To read one bit about her galaxy, Dido needs one bit about her post.**

## Sources and replay

For the opposite circuits of a Sagnac interferometer see [Rizzi and Ruggiero, §1.1](https://arxiv.org/pdf/gr-qc/0305046#page=2). The exchange and post are rules of this game. [Run the race](https://github.com/Protonk/swirl/blob/b0d1bad40a784b1095d21fd98ce5ceae18c2d10f/GALAXY.md) with `python3 -m swirl.galaxy`. [The checks](https://github.com/Protonk/swirl/blob/b0d1bad40a784b1095d21fd98ce5ceae18c2d10f/test_galaxy.py) bound the six entries by rational arithmetic and play both turns at every hundredth from zero through two.
