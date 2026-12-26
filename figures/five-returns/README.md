# A fifth point

[In Passing · Four, five, six](passing/README.md) · [The travelling pencil](index.html) · [A sixth point](SIX.md) · [The dials](DIALS.md) · [Rules](roads.js) · [Checks](check.cjs)

Open the HTML file below in your browser. On macOS, from the repository root, run

~~~sh
open figures/five-returns/index.html
node figures/five-returns/check.cjs
~~~

On the square, try **Keep the same sense**. Then put out the pentagon. Drag one point inside the other four. What happens when you bring a second point into the triangle left over? **Two inside** gives a worked example. The numbers below the drawings let you select an individual step.

Choose **Six points** for [a walk through every station that stays the same when the surface changes](SIX.md). The six-point note also gives the length of the walks for any number of points in convex position.

## What we supplied

Start with the [carried comparison in Widdershins](https://github.com/Protonk/widdershins/blob/82939e6ed4f86fb5c4df3985f94eec694b41100f/notes/three-point-construction.md#what-the-points-can-compare). We tried two extensions. The [dial experiment](DIALS.md) carries the readings of the unmarked square. Here we give the traveller a road between every pair of stations and a sense of turning which reverses on every road. This is an additional rule. Both experiments give a Klein bottle on the square. They ask different questions at five.

Put the points in an oriented plane with no three on a line. At each station list the roads in counterclockwise order. A traveller at $j$ recognizes the road just taken from $i$ and carries a sign $s$. Find $i$ in the list at $j$. At $+$ take its successor, at $-$ its predecessor. Call the result $k$. Move to $k$ and reverse the sign.

$$
(i,j,s)\longmapsto (j,k,-s).
$$

The traveller needs the local list, the incoming road and the sign. If she wants to certify a completed return she can also remember the initial triple and compare after each arrival. A crossing between stations delivers nothing. The experimenter traces every unused state and displays the results. The moving red dots show one visit, the two red sides show the two uses of its road. A new face gets a fresh starting state.

The walks alone give circuits. To ask about a surface we take each circuit and its reverse together as the boundary of one disc. Matching occurrences of a road identify their equally numbered endpoints. Each road has two sides, so its interior has a disc neighbourhood. Each pair of successive roads in a station’s list contributes one corner. The list goes round once, so the corners form a disc there too. This constructs a closed connected surface from the travel instructions. No ambient surface or genus was chosen.

This construction is a **signed rotation system**. In the general rule the sign upon arrival at $k$ is $s\lambda_{jk}$ where $\lambda_{jk}=\lambda_{kj}$ is the sign of that road. Reversing the recorded visit gives $(j,i,-s\lambda_{ij})$. The check follows both directions, all $4E$ states, and both sides of every road. See [Mohar, p. 542](https://www.sfu.ca/~mohar/Reprints/1995/BM95_Cobinatorica15_Mohar_FaceWidthEmbeddings.pdf#page=2).

To orient the surface, a choice of local frames $a_i\in\{1,-1\}$ must satisfy $a_i a_j=\lambda_{ij}$ on every road. With all signs negative, multiplying around any triangle gives $1=-1$. Thus the surface is nonorientable. A triangle can obstruct orientation even if it is not a face. We identify the finished surfaces by [classification of closed surfaces, Thm. 6.8.4](https://math.ucsd.edu/~justin/Papers/knotes.pdf#page=101), using $\chi=V-E+F$ and nonorientable genus $2-\chi$.

## Look at the fourth move

Label the convex polygon counterclockwise, starting with 0. The radial order at each station is the same list with that station removed. On the square the two boundaries are

~~~text
0 1 2 0 3 2 0
0 1 3 2 1 3 0
~~~

Four stations, six roads, two faces. The Euler characteristic is zero. Reversing gives the Klein bottle. Keeping the same sense on every road gives lengths four and eight on the torus.

Now read the pentagon. The rows below are parts of a single walk. The last place in each row is the first place in the next.

~~~text
0 1 2 0 3
3 4 0 3 1
1 2 3 1 4
4 0 1 4 2
2 3 4 2 0
~~~

After three moves we are back at 0. We came from 2 and turn towards 3. After four moves we are ready to do the same thing from 3. Check the next departure, $3\to4$, with the same sense on arrival as at 1. Adding three to every label preserves every circular order. Repeat the block. Its starts exhaust the residues modulo five. The station increments are $+1,+1,-2,-2$. Each rim edge and each diagonal occurs twice with opposite turning senses on arrival. All twenty sides have been used.

One twenty-sided face gives $\chi=5-10+1=-4$. The result is the closed nonorientable surface of genus six.

## Move the points

| Stations | On the convex hull | Lengths of the boundary walks | $\chi$ | Surface with all roads reversing |
|---:|---:|---|---:|---|
| 4 | 4 | 6, 6 | 0 | Klein bottle |
| 4 | 3 | 4, 4, 4 | 1 | Projective plane |
| 5 | 5 | 20 | −4 | Nonorientable genus 6 |
| 5 | 4 | 20 | −4 | Nonorientable genus 6 |
| 5 | 3 | 10, 10 | −3 | Nonorientable genus 5 |

With five stations try $(0,0),(8,0),(1,9),(2,2),(4,2)$. The walks are 01243102340 and 02140324130. The viewer scales these integer coordinates for display. Dragging uses integer diagram coordinates, skips collinear triples and keeps the labels apart.

The [finite check](check.cjs) covers **every** general-position arrangement of four or five points in a plane. Write $[ijk]$ for the signed double area of a triangle. Its sign for increasing triples gives 4 or 10 bits. Try all 16 or 1,024 sign assignments. Two identities give necessary tests. The terms of each displayed sum must have both signs.

$$
[bcd]-[acd]+[abd]-[abc]=0,
$$

$$
[iab][icd]-[iac][ibd]+[iad][ibc]=0.
$$

The first follows by cancelling the six two-point determinants in the area sums. For the second take $i$ as origin and expand the three products of two-by-two determinants. For each station, fix a first ray. Signs relative to it divide the others into two open half-turns. Within each half, pair signs determine the order. Discard failures of transitivity. An unordered pair lies on the hull precisely when all other points lie on the same side of its line.

For four points the two rows of the table retain 6 and 8 assignments. For five they retain 24, 120 and 120. Every surviving assignment gives the listed lengths. Necessary tests suffice because no actual arrangement could have failed them. Each row has a concrete example. The check also enumerates every local choice of frame for the worked examples.

## Nine stations on either five-point surface

Five stations with all roads occupied need only five colours. Can we draw a different set of roads on the same surface type which needs all nine allowed by the Heawood bound?

Choose **Nine stations**. The diagram changes to a second set of instructions. The circular orders now come from arithmetic. On the left the nine positions serve as labels. On the right the traveller still follows exactly the sign and successor rule.

Number $(x,y)$ on a three-by-three grid by $3x+y$. Work modulo three. Let $A(i,j)=-i-j$ in the two coordinates separately. Make a second copy of the rule under the relabelling

~~~text
i    0 1 2 3 4 5 6 7 8
p(i) 0 1 3 2 4 8 7 6 5
~~~

So $B(i,j)=p(A(p^{-1}i,p^{-1}j))$. Each rule completes any distinct pair into one triple. I found the relabelling by trying permutations fixing zero until the following nine rings closed. At $i$ start with the least other number. Apply $A(i,\cdot)$, then $B(i,\cdot)$, and repeat.

~~~text
0   1 2 7 5 4 8 6 3
1   0 2 5 6 4 7 8 3
2   0 1 5 8 4 6 3 7
3   0 6 2 7 4 5 8 1
4   0 8 2 6 1 7 3 5
5   0 7 6 1 2 8 3 4
6   0 3 2 4 1 5 7 8
7   0 5 6 8 1 4 3 2
8   0 4 2 5 3 1 7 6
~~~

Write $d_i(j)=+1$ at even positions of row $i$ counting from zero, and $-1$ at odd positions. Give road $ij$ the sign $-d_i(j)d_j(i)$. Arriving at $j$ from $i$ with sense $d_j(i)$ selects the $A$ partner $k$. The pair sits in opposite parities, so arrival at $k$ has sense $d_k(j)$. Thus we stay with $A$. The other sense stays with $B$.

* The two rules give twelve triangles each. All pairs are roads. We get $9-36+24=-3$, the same nonorientable genus five as **Two inside**.
* Change only the sign on road 01. The two triangles 012 and 013 now give the walk 0120130. Every other face remains. We get $9-36+23=-4$, the same nonorientable genus six as **Pentagon**.

Roads 12, 14 and 24 all reverse in both experiments. Their product verifies nonorientability. The drawings establish the same surface types by classification. They do not locate nine special points in the original five-point drawing. The two sets of triples are an instance of [a biembedding of Steiner triple systems](https://doi.org/10.1016/j.disc.2004.01.013).

Nine colours are necessary because every pair is adjacent. Ten are impossible on either surface. A minimal graph needing at least ten has minimum degree at least nine, so $9V/2\le E\le 3V-3\chi\le 3V+12$. This would give $V\le 8$. The edge bound follows by counting at least three sides per complementary region and using that its Euler characteristic is at most one. Both values also follow from the [map colour theorem](https://www.sfu.ca/~goddyn/Courses/800/Resources/GraphMisc/garbageTrucksRingel.pdf#page=2).

This establishes the bound in the two five-point cases. A general proof still needs constructions covering the other surfaces. There are already [arithmetic constructions using current graphs](https://doi.org/10.1016/j.jctb.2022.03.004).

**For the next player.** Can the traveller tell whether she is in the twenty-step or the ten-step world before she completes a boundary, if she knows only the station numbers she visits?
