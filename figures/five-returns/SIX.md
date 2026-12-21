# A sixth point

[The drawing](index.html#six) · [The rule](README.md#what-we-supplied) · [The six dials](DIALS.md#the-configuration-space) · [Examples](roads.js) · [Checks](check.cjs)

From the Swirl root, run `open figures/five-returns/index.html` and choose **Six points**. All fifteen pairs have roads. Look back along your incoming road and take the next one in the sense you carry. Reverse that sense on every road. A return requires the same directed road and the same turn on arrival. We count a walk and its reverse together, then fill each boundary with a disc.

## The walk that stays put

Choose **2 above 0–4** and **Repeat this walk**. Arrive at 1 from 0 ready to turn widdershins. Your record begins

~~~text
0 1 2 3 4 5 0 1 2 3 4 5 0 …
~~~

Move 2 across road 0–4. You still see every station. Your entire record of arrivals, departures and turning senses is unchanged. You could learn of the change by asking for the full list of roads at 0 or 4. The traveller in this comparison only records the road she takes and the turn she makes.

Now try **Next face**. Arrive at 1 from 0 ready to turn clockwise. The two records agree through the arrival at 0 from 2.

~~~text
2 above    0 1 5 3 4 1 2 0 4 5 2 3 0
2 below    0 1 5 3 4 1 2 0 5 1 3 0 4 2 0 4 1 3 5 2 4 5 2 3 0
~~~

The **Cross 0–4** button holds that arrival for comparison on the second walk. The first drawing also has a third walk, 0241352405130. Its twelve sides and the twelve sides of the second walk now belong to one boundary.

| Location of 2 | Boundary lengths | $V-E+F$ | Nonorientable genus |
|---|---|---:|---:|
| Above | 6 + 12 + 12 | −6 | 8 |
| Below | 6 + 24 | −7 | 9 |

Take the following integer positions in a plane with $y$ increasing upwards. Only station 2 moves.

~~~text
station       0        1        2       3       4       5
position   (−13,−9) (−7,−2) (3,−7)   (0,2)  (13,−9) (0,11)
                           (3,−11)
~~~

Only the orientation of triangle 024 changes. At 2 the two rays to 0 and 4 pass through opposite directions and keep their circular order. At the ends of road 04 the orders do change. Starting each list at the same neighbour makes the exchange visible.

~~~text
                  above     below
at 0              42315     43152
at 4              53120     53102
~~~

At 0 the first walk arrives from 5 and takes the predecessor, 1, in either list. At 4 it arrives from 3 and takes the predecessor, 5. The other walk arrives at 0 from 2 and takes the predecessor, 4 above and 5 below. Every other station has the same circular order. This proves equality of the first traveller’s records for as many laps as she likes.

## Keep all five outside points fixed

Start again at **Six points**. The hexagon gives three walks.

~~~text
0 1 2 0 3 5 4 3 5 2 0
0 1 5 2 4 3 2 4 1 5 0
0 3 1 2 3 1 4 0 5 4 0
~~~

Choose **Bring 5 inside**, then **Cross 1–4**. Stations 0 through 4 stay at $(0,10),(-10,0),(-6,-9),(6,-9),(10,0)$. Station 5 moves along $x=5$.

| $y$ at 5 | On the outside | Walks | Genus | Most colours a graph on the surface can require |
|---:|---:|---|---:|---:|
| 8 | 6 | 10 + 10 + 10 | 8 | 10 |
| 2 | 5 | 8 + 22 | 9 | 10 |
| −2 | 5 | 30 | 10 | 11 |

Comparing the last two rows, only triangle 145 changes orientation. Only stations 1 and 4 change their lists. The first record begins 0120354 in both drawings. At 4, coming from 5, the clockwise turn leads to 0 above and 1 below.

~~~text
above    01203540152432415043520    031231450
below    0120354104152432450312315043520
~~~

Both drawings have exactly the same convex hull. At four and five points the number on the hull determined the surface. Six is the first size in this experiment where it fails.

## All six-point outcomes

Here are all possibilities with six distinct points and no three collinear. Each entry in a column lists the lengths of one set of boundaries. Each set uses thirty sides. Any triangle of roads reverses a local frame, so all the surfaces are nonorientable. With $F$ boundaries, $\chi=6-15+F$ and the genus is $11-F$.

| On the hull | Genus 8 | Genus 9 | Genus 10 |
|---:|---|---|---|
| 6 | 10 + 10 + 10 | | |
| 5 | | 8 + 22 | 30 |
| 4 | 6 + 12 + 12 | 14 + 16 or 6 + 24 | 30 |
| 3 | 6 + 12 + 12 or 6 + 6 + 18 | | 30 |

Run `node figures/five-returns/check.cjs`. The check tries all $2^{20}=1,048,576$ sign assignments to the twenty triangle areas. It uses the [two determinant identities](README.md#move-the-points) on every four points and at every pivot with four rays. It reconstructs the circular orders, counts the supporting lines and traces every boundary of each surviving assignment. These are necessary tests for actual placements, so the results give an upper bound on the possible outcomes. For the converse, the menu gives an integer placement for every occupied case, including both alternatives in the two split cells.

The program checks the changed triangles and orders for both crossings and compares the complete first walk, including its turns, for the crossing of 0–4. The drawing scales these coordinates by 12 and flips the screen’s vertical axis. Dragging uses integer diagram coordinates and skips collinear triples. No pixel test enters the travel rule.

## Every second move

For $n\ge4$ points in convex position label the stations counterclockwise modulo $n$. Watch an arrival $(i,j,+)$ on which we turn widdershins. Write $d=j-i$ as a number from 1 through $n-1$. Two moves later we again turn widdershins, now arriving on $(u,v,+)$.

At $j$ the successor of $i$ is $u=i+1$, except that we must skip $j$ itself when $d=1$. At $u$ take the predecessor of $j$, skipping $u$ itself when $d=2$. Consequently

| Old gap $d$ | New start $u$ | New gap $v-u$ |
|---|---|---|
| 1 | $i+2$ | $n-2$ |
| 2 | $i+1$ | $n-1$ |
| $3$ through $n-1$ | $i+1$ | $d-2$ |

So the gap moves back two places around a circle of **$n-1$** values. The start advances on a circle of **$n$** values. On six stations the gaps are $1,4,2,5,3,1$. In five pairs of moves the start advances six places. Both records return together.

* If $n$ is even, the gap visits every value before returning. The start advances $n$ places in those $n-1$ pairs. Every walk therefore takes $2(n-1)$ moves. Dividing the $n(n-1)$ sides by this length gives $n/2$ faces.
* If $n=2m+1$ is odd, the gap visits either the $m$ odd values or the $m$ even values. In one circuit the start advances $m+1$ places or $m$ places respectively. Either is coprime to $2m+1$, so it takes $n$ circuits to return. This one walk uses all $2mn=n(n-1)$ sides.

Subtracting $V-E+F$ from two gives a single formula for the nonorientable genus in convex position,

$$
g=(n-2)\left\lfloor\frac{n-1}{2}\right\rfloor.
$$

The check independently traces all the walks and compares each two-step update for $4\le n\le60$.

## Which colours have we earned?

The original six stations require six colours everywhere. To ask about the surface, allow a different graph on the same surface type. The viewer supplies a complete graph on ten or eleven stations with its own orders and signs. Use **Read the local orders** to inspect them. The positions on the left now serve only to identify the stations.

| Graph | Faces | $\chi$ | Genus |
|---|---|---:|---:|
| Ten stations, 45 roads | 28 triangles and a hexagon | −6 | 8 |
| Ten stations, 45 roads | 27 triangles and a nine-sided face | −7 | 9 |
| Eleven stations, 55 roads | 35 triangles and a pentagon | −8 | 10 |

Here is how I found the examples in [roads.js](roads.js). Around 0 place the other stations in numerical order and fill each corner with a triangle. At eleven stations also reserve the pentagon 13579. Try remaining triangles by backtracking, starting with a road with the fewest legal choices. A road needs exactly two sides. At a station $j$ each corner $ijk$ joins $i$ to $k$ in a ring. Reject repeated corners and any ring that closes before using every neighbour. At ten stations this gives thirty triangles. Switch the sign on road 01 to get the first row. Switch 02 as well for the second.

To check the lists, walk each ring to read off a local order. The signs of the turns at consecutive corners of a polygon tell us the sign on the intervening road by multiplication. Both uses must agree. The program then starts over with just those orders and road signs. It checks every directed arrival with both turns, two uses of every road, one ring at each station and all $2^{V}$ choices of local frames. None of the three systems admits a consistent orientation. By [classification](README.md#what-we-supplied) these are the same three surface types.

Every pair is adjacent, proving the colour lower bounds. For the upper bounds take a minimal simple graph needing at least $k$ colours. It has $V\ge k$ and minimum degree at least $k-1$, since otherwise a colouring of the remaining vertices extends. The [surface edge count](README.md#nine-stations-on-either-five-point-surface) gives

$$
(k-7)V\le -6\chi.
$$

For $k=11$ the left side is at least 44. The first two surfaces allow at most 36 and 42. For $k=12$ the left side is at least 60. The third surface allows 48. This proves all three maxima directly, in agreement with [Ringel’s complete graph formula, p. 16](https://api.pageplace.de/preview/DT0400.9781139106573_A23701069/preview-9781139106573_A23701069.pdf#page=36).

**Why change the instructions?** With reversal on every road, every return has even length. A complete graph on at least four stations admits no immediate retracing under our turn rule, so each face needs at least four sides. Hence $F\le E/2$ and $\chi\le V-E/2$. Already at nine stations that gives $\chi\le-9$, and it decreases with each added station. None of these three surfaces can carry even nine mutually connected stations under that restriction. The larger examples exercise the freedom to choose which roads preserve the turn.

**For the next player.** A traveller observing arrivals and departures can miss the crossing of 0–4 forever. Can she choose one extra question about the order at one station, before she knows which road will be crossed, that always lets her detect a change of genus?
