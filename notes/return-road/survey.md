# One letter or two?

Take the [six ways](../triangles/README.md#can-every-end-find-a-partner) of giving each triangle one shared side with an even number of ends at every station. Try a hypothesis about transport. **Give the chosen roads a plus sign and all the others a minus.** Keep the station names fixed across the six trials. Could any of those sign tables reproduce the returns of [Nine stations](../../figures/five-returns/README.md#nine-stations-on-either-five-point-surface)?

This is the investigator's calculation. It buys complete itineraries and one returned sign per itinerary. A road can be traversed in either direction with the same sign. Intermediate readings, timing and the freedom to choose arbitrary turns on the original walk are separate questions.

## Prediction before computation

I expect the incompatibility with the six even pairings to survive local reversal and rotation of the lists and every relabelling, because the all-even representative of the supplied sign table has degree four everywhere. Relabelling cannot turn its eighteen positive roads into twelve.

A returned sign is a product of the traversed road signs. A local change of frame multiplies each road sign by the endpoint frame changes, which cancel around a closed itinerary. I expect every original triangular face boundary to agree in returned sign. The supplied triangular trip returns its sign, and a pairing gives that face one plus and two minuses. A triangle that is not an original face may distinguish some of the six even pairings. I do not yet know whether one such triangle suffices for all six, or how long a common closed itinerary would need to be.

The returned sign alone should be insufficient to preserve a triangular trip with the same ordered local lists. The turns at the two ends of an edge specify the necessary transport sign. I expect changing to the even pairing signs while keeping the rotations to alter some face walks. I will distinguish a freely specified itinerary from a journey that the existing next rule actually admits, and a common relabelling from a new independent assignment of station names.

## Check

Run `node notes/return-road/survey.cjs`. The [check](survey.cjs) uses the 24 faces and 36 roads of `Roads.nine(false)`. Of 120 mutual single-side pairings, six have even degree everywhere.

Write the product of signs at station $i$ as $P_i$ and the frame changes as $a_i$. In the complete graph on nine stations, $P'_i = P_i A a_i$ where $A$ is the product of all nine $a_i$. Fix $a_0=+1$. Then the unique all-even representative has $a_i=P_i P_0$ because the product of all $P_i$ is +1. The computed representative of the table has degree four at each station and eighteen positive roads. Every even pairing has twelve. Thus no frame change, including arbitrary independent reversals, can make the table equivalent to an even pairing, even after relabelling. Cyclic shifts preserve the given cyclic order. Reversals of local order paired with the corresponding change of turning sense preserve actual walks. Recomputing road signs from new list positions without respecting these transformations changes the transport rule.

## Returned signs

All seven tables give +1 on each of the 24 original face boundaries. The numbers across the top follow the order in the script. Each row gives the product of the signs on the listed itinerary.

| Itinerary | Table | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0150 | − | − | + | + | + | − | − |
| 0170 | + | − | + | − | + | − | − |
| 0140 | − | + | − | − | − | − | − |

**The first two together rule out all six alternatives.** The supplied table alone gives a minus followed by a plus. This identifies the supplied table within the seven candidates. Several alternatives agree with one another. There are 588 such pairs of triangles.

No one closed itinerary can distinguish all six, even if it repeats roads. Multiply the three relative road-sign tables (choice divided by supplied table) for choices 2, 3 and 6. The result is exactly the frame reversal at 2, 3, 6 and 7, checked on every road. Its closed product must be +1. Three negative responses would give −1. The script independently checks reachability of the all-six negative response in the finite state space of nine stations times 64 possible response vectors. Since no closed walk of fewer than three traversals has a nontrivial product, six traversals is minimal for a collection.

The local turns on 0150 are −3, 2, −3 ring positions, and on 0170 are −2, −3, 4. Every distinguishing triangle has three nonadjacent corners. Indeed every adjacent corner already belongs to an original triangular face. Restricting triangles to adjacent turns gives no distinguishing test. Allowing opposite turns adds three distinguishing triangles covering choices 1, 4 and 5 only. In particular 0140 has three opposite turns and distinguishes choice 1 alone. These instructions require the traveller to be able to choose the specified local exit and carry the sign. The original signed next rule permits only a one-position turn. The sign test is invariant under frame changes and a common relabelling of everything, including the itinerary. Independently relabelling one answer changes which roads correspond and is outside the six-choice itinerary comparison.

## Actual trips

With the same ordered rings, we can substitute each of the six pairing tables into `Roads.complete` and let the ordinary traveller choose her exits.

| Choice | Number of original triangles retained | Remaining boundary lengths |
|---|---:|---|
| 1 | 2 | 10, 12, 12, 14, 18 |
| 2 | 10 | 20, 22 |
| 3 | 6 | 24, 30 |
| 4 | 10 | 42 |
| 5 | 10 | 42 |
| 6 | 6 | 24, 30 |

A fixed triangle's two incident roads at every station prescribe the turning sense there, since their positions are adjacent. The sign on each road must carry that sense to the prescribed sense at the next station. Consequently the triangle survives precisely when the three actual road signs are preserved, as checked for all 24 faces in all six substitutions. All new triangular boundaries also belong to the original face set. Keeping all 24 original triangles fixes the cyclic links up to reversal and cyclic shift, and fixes the transport up to the corresponding frame changes. The even pairings would need altered face trips or a different turn convention.

An unsigned transfer of the two entries associated with incident faces, using the two arcs of a ring between ports, is determined by the original incidence and local rings. Merely designating selected sides does not change it. A swapped or preserved pair of entries would become evidence about the six choices only under a further rule linking the entries to those choices. The survey checks signed transport and cannot infer such a rule from the unsigned apparatus.
