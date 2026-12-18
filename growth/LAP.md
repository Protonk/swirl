# Who went round?

Freeze the post for a moment and trace a circuit. Set the post going again. Suppose you see every turn on your circuit taken, with no missing turn and no mistake in the map.

**Did anybody make the trip?**

[A local player](index.html#view=circuits) · [The rule and the measurements](README.md)

## Four letters

Give one junction four roads that come back to it. A and B take four knocks each, C and D six. At launch each incoming road sends a letter back along the same road. Send the letters first. Whenever exactly two arrive together, exchange their forwarding instructions for next time.

Number the letters 1 to 4. Start them on A, B, C, D with 0, 2, 0, 4 knocks left to the junction. An arrival with zero left departs now. A letter sent down A on knock 10 can next depart on knock 14.

Here is every departure before the complete state repeats. Read the four exits in order A, B, C, D, **before** the exchange.

| Knock | Exits | 1 | 2 | 3 | 4 |
|---:|:---:|:---:|:---:|:---:|:---:|
| 0 | ABCD | A→A | | C→C | |
| 2 | CBAD | | B→B | | |
| 4 | CBAD | A→C | | | D→D |
| 6 | DBAC | | B→B | C→A | |
| 10 | DABC | C→B | B→A | A→D | D→C |
| 14 | DABC | B→A | A→D | | |
| 16 | ADBC | | | D→C | C→B |
| 18 | ADCB | A→A | | | |
| 20 | ADCB | | D→B | | B→D |

On knock 10 the four letters take **all four turns of A → D → C → B → A at once**. Freeze the instructions there and each completes that circuit in twenty knocks.

Let the junction work. On knock 22 the exits, roads, waits and **names** are back at launch. Read down the first column of journeys. Letter 1 never takes D. Letters 2, 3 and 4 respectively miss C, B and A. No letter ever travels that circuit, even if we let it omit parts of its diary. The longest consecutive run for each is two correct turns, including across the join from 20 to 0.

The table comes from [laps.py](laps.py). The [test](../tests/test_growth.py) also runs it through the general post. Give the junction twenty unused ports and implement each road's wait with private slots. Every labelled state agrees.

## A circuit as long as you like

Now play on the full three-dimensional post. Take the straight launch with all routes of length four. Call the launch map $S$ and the map at knock 4 $M$. An edge is a directed **slot** transition. Several edges may look alike from a distance.

1. **Every four knocks the same slots are occupied.** At launch each directed square has one letter. Under $S$, each slot has one phase of occupation modulo four. A swap exchanges exits between two inputs of the same phase, so both exits still lead to slots of the next phase. Induction keeps this schedule forever.
2. **The switches repeat every eight knocks.** Each group of exactly two at one phase returns four knocks later to the very same pair of ports. Groups for distinct phases at a junction are disjoint. The second exchange undoes the first.
3. **Every edge of $M$ is used.** In departures 0 through 3, each occupied port still uses its launch exit. In departures 4 through 7, each port is used once with its exit in $M$. Each block of four repeats eight knocks later, with possibly different letter names.
4. **No letter follows eleven successive edges of a long circuit of $M$.** Any eleven consecutive departures include a whole block $8j,\ldots,8j+3$. Those four hops return the letter to its slot because $S^4$ is the identity. A cycle longer than four cannot return in four hops.
5. **One letter follows all of them on a selected record.** Omit departures 0 through 3 modulo eight. The omitted trip always ends at its own starting slot. The retained edges therefore join exactly, one letter at a time, in the order prescribed by $M$. For a circuit of length $L$, a letter starting on it at knock 0 completes a kept lap by knock $2L$. Each length is a multiple of four by the phase schedule.

The fourth and fifth claims use the same history and a single clock. An observer who deletes blocks needs the guarantee in step 1 and the actual return in step 4. Try that deletion on mixed lengths and a jump may take the place of a journey.

### Make the long cycle

Choose an even side $n\ge4$. Take $n-1$ positive $xy$ squares with lower corners $(i,i,0)$, starting at $i=0$. Put a letter at the lower corner for even $i$ and at the diagonally opposite corner for odd $i$. Place **every other** letter on an odd checkerboard site. The chosen letters start on even sites. Each move changes colour, so the rest of the post stays out of their way.

Neighbouring chosen squares meet at one corner. The two letters reach it together, at knock 0 or 2. There is one exchange per join in the first four knocks. The row has no cycle of joins, so every exchange joins two different circuits. Thus $M$ has a circuit of length $4(n-1)$. This construction selects the phases on purpose. The proof of alternate blocks holds also for the unprepared equal post.

In **Circuits → Test a lap → Load the chain**, the side is 16. At knock 4, fifteen starters take every edge of a 60-hop circuit in four knocks. Fourteen disagree with its itinerary on hop 5 and the last on hop 7. Ride letter 1 to knock 120 and hide the square trips. Its home lamp has seen it at 0, 4 and 120.

## A trip the maps miss

Try the converse. Can a letter wind round the whole world even though **every** frozen circuit on **every** intervening map has zero winding?

Use the ordinary mixed post, side 4, seed 4, straight. Letter 252 returns to slot 1414 at knocks 4, 14, 18, 22, 32 and 64. Its trip from 32 to 64 has displacement $(0,0,-4)$ when we keep stepping across the seams instead of resetting the coordinates. Here is its entire height record relative to departure.

~~~
 0  0 -1 -1 -2 -2 -1 -1 -1 -1 -1
-1 -1 -1 -1 -2 -2 -3 -3 -3 -4 -5
-5 -5 -5 -6 -6 -6 -5 -5 -5 -5 -4
~~~

Each hop changes a coordinate by at most one. On side 4 the short lift is unique. Divide the final displacement by the side length to get winding $(0,0,-1)$. The letter came back through its own entrance.

[The audit](winding.py) checks the 21,512 circuits on the 65 maps from launch through knock 64, counting appearances separately. **Every one has winding $(0,0,0)$.** As a positive control, side 8 with seed 25 at knock 60 has two nonzero frozen windings, $(1,1,0)$ and $(-1,-1,0)$. The sum over a complete map always vanishes. An exchange at one point permutes outgoing displacements there, preserving their total, and the initial squares each close. That sum alone could have concealed the two opposite trips.

Give the traveller a penny heads up and flip it at either crossing of a marked horizontal seam. Read it on return, then reset it. The first five trips bring heads. The sixth brings tails. The parity of unsigned crossings equals the parity of signed crossings. Moving the cut changes the lifted starting and finishing coordinates by the same amount on a closed trip. The tests move it to each of the four layers. Alice can learn odd winding without knowing the sign, distance or itinerary.

In **Test a lap → A trip the maps miss**, slide the clock to see the accumulation. The browser counts seam crossings on the circuits. Python sums the short lifted displacements. This example was found by searching small worlds. It establishes possibility.

## Three points, two observers, one clock

In **Inhabitants → Three points, one clock**, choose whether Alice keeps the first stamp. This is a version of [Widdershins' two excursions](https://github.com/Protonk/widdershins/blob/a9358cefa6528a16d57ace0c478036afd3bcfde8/README.md) in the ordinary mixed post.

In the side 4 world with seed 19, Alice waits at $A=(1,1,2)$, Dido at $B=(1,2,2)$ and $C=(2,1,2)$ is a mark. Let $X=(2,2,2)$. Watch letter 224. One launch exchange is the entire difference between the histories.

| Launch | First four hops | Next four hops | Slot at 4 | Slot at 8 | Slot at 9 |
|---|---|---|---:|---:|---:|
| Straight | A B X C A | A B X C A | 892 | 892 | 991 |
| Crossed | A C X B A | A B X C A | 888 | 892 | 1772 |

Alice's lamp here recognizes the seal at **any** entrance to A. She sees identical return times through knock 8. Even the distance to A at each knock agrees. Distinguishing the entrance at knock 4 would be another permission.

At B let Dido stamp 1 at the entrance from A and 0 at the other entrance used here. She needs no clock. The first returning stamp tells Alice whether B came first. At 8 both latest stamps read 1, the letter occupies exactly the same slot and **its next move still differs**. The post has a history too.

Run the finite checks from the repository root.

~~~sh
python3 -m growth.laps
python3 -m growth.winding
python3 -m unittest -v tests.test_growth
~~~
