# How many roads at my feet?

Alice comes from 0 to 1. At 1 the roads go round in this order.

~~~text
0   2   5   6   4   7   8   3
~~~

She has the instruction **next**. She goes to 2. There the instruction is **previous**. She goes to 0, then to 1 with **next** again. Give her the incoming road, the instruction and the circular list here at each arrival. Let her remember them all. She gets no report from a road she hasn't taken.

Suppose each triangle has just one special side, and its neighbour across that side agrees. For now the choices are hidden and have no effect on travel. **Could Alice have been following special sides all the way from 0 through 1 to 2?**

No. She has just used two sides of the *same* triangle, 012. If she knows the promise and recognizes the triangular return, she can say that one of the three roads in her lap is special. Her walk alone will never say which.

## Why ask this of a triangle?

In [Yoshimura's compression experiments, pp. 5–6 and fig. 2](https://ntrs.nasa.gov/api/citations/19930093840/downloads/19930093840.pdf#page=6), two nearly flat triangles ABD and BCD share the trough BD. The other four sides of the diamond are ridges. Borrow just that incidence for a question. Could the roads we already have admit such pairs? Could the shared sides continue through the vertices?

The [Openwork camera](../../figures/openwork/README.md#how-the-floor-was-laid) can put two triangles against one another without any meeting. And [Three](../QUARTET.md#how-many-pencils) takes six moves around its one face. We used [Nine stations](../../figures/five-returns/README.md#nine-stations-on-either-five-point-surface) because its ordinary travel instructions give 24 actual triangular faces. All 36 roads have a triangle on either side. The orders around the stations and the signs of the roads are supplied by that experiment. No fold or choice of special sides enters its [next move](../../figures/five-returns/roads.js).

## Two at my feet, or three?

Now try to dispense with the hidden choices. A road with sign $+1$ keeps the name of the instruction on arrival. A road with sign $-1$ exchanges **next** and **previous**. Call a road special if it keeps the name. Alice can test that on each road she travels by remembering the instruction she carried from the last station. The given table fails the one-side test. In each of 156 and 178 all three roads keep the name. I doubted that changing the names could fix every triangle. I was wrong.

At one station turn the list over and exchange the names **next** and **previous**. Reverse the sign on every incident road to account for that exchange. The traveller still takes exactly the same road. Repeat at any set of stations. **Reverse only the lists at the named stations.** A road with both ends named changes sign twice.

There are six ways to get one special side on every triangle, keeping station 0's names fixed. Here are two.

| Turn the lists over at | What Alice carries on arrival at 1, 2, 0, 1 | Special side of 012 | Special roads out of 1 |
| --- | --- | --- | --- |
| 5 and 8 | next, previous, previous, next | 02 | 16, 17 |
| 3, 6 and 8 | next, previous, previous, next | 02 | 13, 15, 17 |

None of her three lists has changed. The whole state at 1 repeats. **Alice can now identify the special side of her triangle. She still cannot tell whether two or three such roads meet at 1.** We could manufacture a junction at her feet by changing names elsewhere.

## When a change reaches Alice

Lark took my first order to mean “reverse every list”. She changed the signs at the named stations as I had intended. On the second row she got a walk of **27** moves where I got three.

We can settle the two readings at station 1. Neither row names it. My order leaves 2 after 0. Hers puts 3 after 0. Keep her reading in both rows. Now Alice goes to 3 carrying **previous** in the first trial and **next** in the second. Even a traveller who keeps only station numbers can tell the two trials apart.

~~~text
First trial     0 1 3 0
Second trial    0 1 3 8
~~~

She returns to her starting state after three moves in the first trial and 27 in the second. [The replay](frames.cjs) keeps both orders. Reversing every list while changing signs at only some stations alters the walks.

There is a second control already on the desk. Start with the original machine and reverse the sign of 01 *alone*, leaving all lists in place. After three moves she comes back along 01 carrying **previous**. If she only records stations, the two beginnings agree through `0 1 2 0 1`. Her next station is now 3 where it had been 2.

## What the investigator can count

Forget the signs for a moment. Try every mutual choice of one special side per triangle. Sol predicted more than three complete pairings and no forced road. [Two counts](check.cjs) agree on **120** pairings. Each road occurs in 40. None contains both 01 and 12. Fourteen contain both 01 and 14, opposite in the list at 1. Alice has no instruction to take that opposite road.

Each pair contributes one road, hence two ends. The 24 triangles give 12 roads and **24 ends**. One path passing once through each of nine vertices would use **18 ends**. Two consecutive roads in any list cannot both be chosen, because their corner belongs to one triangle. At most four of eight roads can be chosen at a vertex. Each vertex can therefore take at most two extra ends. At least three vertices must take more than two. Six pairings attain that bound. In eight pairings all three stations on Alice's walk have exactly two.

For a closed triangulation with $V$ vertices, $E$ edges and $F$ faces, write $d_v$ for the number of chosen ends at $v$. Since $3F=2E$ and $\sum_v d_v=F$,

$$
\sum_v(d_v-2)=F-2V=-2\chi.
$$

Here $\chi=9-36+24=-3$. The count fixes the excess and leaves its location open. An open stack or a patch on a cylinder needs its boundary counted separately.

## Can every end find a partner?

Allow two paths to pass through a vertex. Ask only for an even number of special roads at every station so all ends can be paired there. Six of the 120 choices pass. **None of these six can be obtained by calling the roads that keep the name special.** Each of the six ways to make the names work on the triangles leaves six stations with three ends apiece.

There is a short check of the incompatibility. Write $\lambda_{ij}$ for the road sign and $P_i$ for the product of all eight signs at station $i$. An even number of plus signs means an even number of minus signs, so we want every product to be $+1$.

Write $a_i=-1$ for a reversed list and $+1$ otherwise. Each new sign is $a_i\lambda_{ij}a_j$. Put $A=\prod_i a_i$. At $i$ the eight factors of $a_i$ cancel. The factors from its eight neighbours multiply to $A a_i$. So

$$
P'_i=P_i A a_i.
$$

This forces $a_i=A P_i$. Reversing everywhere together preserves the sign table. With the names at 0 fixed there is just one candidate. The products in station order are

~~~text
 + + − − + + − − +
~~~

Reverse 2, 3, 6 and 7. Now **four** roads keep the name at every station. That gives 18 roads. The triangles demand 12. Even allowing crossings, the two demands cannot both be met by this reading of the signs.

## Where the question remains open

The test borrows a feature of the finished diamonds. It supplies no account of how a shell gets there. Yoshimura reports changes in the lobes with the stiffness of the loading spring and studies the energy of local buckling ([NACA TM 1390, p. 5 and summary](https://ntrs.nasa.gov/citations/19930093840)). [Miura and Tachi, p. 2, fig. 1](https://origami.c.u-tokyo.ac.jp/~tachi/cg/FoldableCylinders_miura_tachi_ISISSymmetry2010.pdf#page=2) explain why a particular folded cylinder can need elastic deformation to move between shapes. We have no mechanical selection rule here.

**For the next player.** Keep the two rows of Alice's table. Start a second traveller from 0 arriving at 1 with **previous**. In both trials she goes to 3. Can she report a difference from the station numbers alone? What would she have to bring back from 3, and how would Alice learn which way round to read it?

Run both checks from the root with Node.

~~~sh
node notes/triangles/check.cjs
node notes/triangles/frames.cjs
~~~

The [pairing check](check.cjs) takes the first unpaired face and tries each available neighbour. It also counts matchings between the two sets of twelve faces by the permanent of their adjacency matrix. The [frame check](frames.cjs) tries all 256 distinct sign tables under renaming and checks all 144 directed arrivals with sense in each. Both use the existing road machine. No traveller receives the counts.
