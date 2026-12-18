# Who taught the pond to turn?

[Open the player](turn.html) · [Ride the boat](turn.html#boat) · [Give Dido the penny](turn.html#penny) · [Let her choose the dates](turn.html#ask)

Set seven letters shuttling back and forth between seven houses. Tonight every letter comes home through its own door. The switches are as we left them. Somebody has been round the pond.

**Which verdict would you trust if every map in the meantime had a break in it?**

[Let the houses act on what they hear.](HOUSE.md) What happens to the current when a house can exchange its exits on the evidence of its last three visits?

## Deal

Keep the two acts of [the growing post](README.md). A junction with two arrivals sends both letters on their appointed way, then exchanges the two exits for next time. A letter halfway down a road has a private wait. A house lights its lamp if either entrance is occupied, just before departure.

Road $i$ joins house $i$ to the next, with 1 following 7. Clockwise is positive. A road taking $d$ knocks in one direction takes $d$ in the other. Phase zero is at its first end, ready to go clockwise. Phase $d$ is at the far end, ready to come back. Each entrance remembers which road the letter took in.

~~~text
Road and starting seal     1  2  3  4  5  6  7
Knocks each way            3  3  2  2  2  2  2
Starting phase             4  1  0  0  0  0  0
~~~

Every house sends you back where you came from. Give house 3 one alternative. It can start by letting you straight through. This exchanges the exits of one occupied and one empty entrance. All seven letters keep their places.

Count an arrival at the far end of a road as $+1$ on that road and one at the near end as $-1$. Include the opening arrivals and omit the repeated ones at the end. Over a return of the occupancy, every house sends as much as it receives. Hence the signed count is the same on every road.

## All the maps

[Run both deals](turn.py) to the first return of the wiring and occupied entrances, with the seals covered. Here is the complete census of the maps for either deal.

~~~text
Houses letting you through     0   1   2   3   4   5   6   7
Knocks                        14  48  84  76  50  52  12   0
~~~

Hold any one of them. A house sending everybody back cuts the road around the pond. Every frozen circuit has zero winding.

**Find a single break** in the player. In the first deal, stop the switches at knock 104. Letter 6 is at house 5. After 16 more knocks it has made one anticlockwise lap and returned to 5 through the other entrance. After 32 it has undone the lap and recovered its own entrance. The house closed the journey halfway through the circuit.

Let the post work. **In 336 knocks the first deal sends one extra letter clockwise across every road. The second sends one extra letter the other way.** The same anonymous state does the same work again.

Uncover the seals. At 336 the last three have cycled places. In the first deal 5 is at 6’s opening stop, 6 at 7’s and 7 at 5’s. The second cycles them the other way. At 1,008 the entire named state returns for the first time.

| Launch at 3 | Laps of 1 and 2, each | Laps of 3 and 4, each | Laps of 5, 6 and 7, each | Sum |
|---|---:|---:|---:|---:|
| Back | −3 | 0 | +3 | +3 |
| Through | +3 | 0 | −3 | −3 |

We found the deal by searching small posts. An earlier five-house example with times 3, 2, 3, 2, 2 and phases 2, 1, 3, 2, 0 gives two negative turns in 48 knocks, starting with all houses sending back.

Try advancing just one starting phase of the seven-house deal by one knock. All fourteen neighbours have zero signed count. The shortest anonymous return takes 224 knocks and the longest 5,826. The one bit buys a choice of turns **given the deal**.

## Two ways to add up the journeys

Read the [invitations](INVITATIONS.md) at any knock. Each traveller’s next $h$ stops, starting here, form one word. The words cover every stop exactly once. In both deals the lengths are 6, 6, 4, 4, 4, 4, 4. Each letter keeps its length even as it changes roads.

Take the signed arrivals on just one road in these words. Each end occurs once. The sum is zero. Slide the reading forward a knock at a time through a named period and include words crossing the join. Every arrival of letter $i$ has been counted $h_i$ times. If $w_i$ is its winding,

$$
\sum_i h_i w_i=0.
$$

In the first deal we get $6(-6)+4(9)=0$. Count every letter once and we get $-6+9=3$. With equal word lengths this post could never have supplied a net turn.

## A resident

Give Dido the lamp at house 2. She knows the two deals and can start listening at any knock. The lamp lights on 97 of the 336 knocks. Starting the second deal 82 knocks later gives her **the same tape forever**.

Let her recognize one seal and clip a penny to it. Choose letter 3. Whenever it meets another letter at a house, flip the penny. Leave the penny on that letter when the invitations change hands.

Dido puts it on heads up before a departure from 2. She counts returns of that seal to 2 by either entrance and takes the penny off before the sixteenth return departs. Count a meeting at the start and omit one at the finish.

| Launch | Visits of 3 to house 2 in one period | Meetings of 3 | Penny |
|---|---:|---:|---|
| Back | 16 | 70 | Heads |
| Through | 16 | 61 | Tails |

Letter 3 returns to its own stop at 336. Hence any starting visit works. Read the penny on any earlier fixed return from 1 to 15 and either face occurs in either world. That price applies to this rule for reading one face. Dido needs no launch date, elapsed time or sight of a road. She pays for the seal, the counter and the calibration.

**The letter that tells her which way the pond turns has zero net winding.**

## The boatman

Give the boatman all seven lamps at once. Throw away the calendar. Even the complete collection of 336 pictures, with multiplicities, agrees. In fact the first film at $t$ is the second at $328-t$ modulo 336.

Give him one look per knock instead, moving one house clockwise. Start anywhere, at any phase. There are $2\cdot7\cdot336=4,704$ starts. After 46 looks every word is different. He can name his first house, his first knock modulo 336 and the turn.

Try starting at house 1 at knock 245 in the first deal or 321 in the second. Both give the same first 45 looks. Only two 45-bit words fit opposite turns.

Let him keep just a count. After 336 looks these are all its possible values.

| Launch | Lit looks |
|---|---|
| Back | 109, 111, 112, 120 |
| Through | 110, 113, 115, 117 |

At every shorter positive length the sets overlap. The gaze has a direction of its own. Reverse it in the second deal and the first deal’s tape from house 1 at zero agrees forever with the second’s from house 3 at 82. More generally the reflection fixing house 2 takes the whole first film to the second advanced by 82. [The riddle](../papers/the-dark-window/the-dark-window.md) gave us the gaze.

## Take away the circle

Repeat the entire opening, letters included, along an infinite line. Join each 7 to the next 1. Or join after $k$ copies. The same local rule works in all of them. Project house numbers modulo seven. Each entrance has exactly one predecessor in each copy of its neighbourhood, so induction gives the same lamps and switches at every knock. Every 336 knocks the current crosses each road as before.

On the line each frozen trip stays between two breaks. Yet after 1,008 knocks letters 5, 6 and 7 in the first deal are three villages farther right and 1 and 2 are three farther left. Induction repeats these translations forever. The unlabelled gaze can establish the direction of transport without establishing **that the pond closes at all**.

Keep letter 3’s own seal distinct. Starting in the first village, it makes ten visits to its house 2 and six to the next village’s house 2 in either deal before returning to its own entrance at 336. The sixteen visits that Dido counted come from identifying those two houses. In every larger circle and on the line she gets only ten at home.

## When to ask

Keep secret whether the village joins back to itself. Give Dido the same penny on the same seal. She counts returns at her own house. Only when she asks may she see the face. Looking leaves it alone. She gets no clue from the time between visits.

Read on **return 1**. Use that face to select the second appointment, then both faces to select the third. Count every return from the original departure.

| First face | Second appointment | Third if second is heads | Third if second is tails |
|---|---:|---:|---:|
| Heads | 6 | 16 | 11 |
| Tails | 15 | 25 | 16 |

Read the third face to the villagers. Heads says clockwise, tails anticlockwise. The first two readings tell her **when the answer will be on the penny**.

Three heads occur with either boundary. Dido can know the direction and still be unable to tell how many houses there are.

Three readings are necessary. With dates fixed in advance she needs four. The earliest finish for three readings chosen as she goes is 25 in the worst case. For four fixed dates it is 31. Try 1, 16, 30, 31. Say clockwise on `HHHH HHHT HHTH THHH THHT THTT TTHT`. Otherwise say anticlockwise.

**Finite check.** For each direction take all sixteen starts on the little circle and all ten on the larger one. Count meetings between consecutive visits of the seal, including the departure and stopping before the return. These parities repeat after sixteen or ten returns. The face itself repeats after at most two such blocks, so 160 is a common period.

The [search](appointments.py) pairs each of the 26 positive records with each of the 26 negative ones. A fixed schedule succeeds when every pair differs somewhere on it. All triples of distinct residues fail. Repeating a residue only repeats a face. For a choice made after looking, split the records by the face seen. Both branches must succeed with one fewer reading each. Checking the next 160 returns per reading covers every possible wait. Two readings fail. Three fail through 24. The [reader](../swirl/dido.py) above succeeds on all 52 records.

## Replay

~~~sh
python3 -m growth.turn
python3 -m growth.appointments
python3 -m unittest -v tests.test_turn tests.test_invitations tests.test_appointments
~~~

The [referee](turn.py) uses the original [port engine](post.py) with 22 idle ports per house. The invitation engine gets the first seven roll calls. The two agree at every knock on every active exit and seal. The [checks](../tests/test_turn.py) enumerate the starts and appointments, unwrap the resident’s visits, and replay two, three and five copies. The argument by translation covers every copy count.

The browser runs [the invitations directly](turn.js). In the live view each line of the chart starts at that letter’s own opening position. Vertical distances are in village widths. Hold the exits and the chart starts afresh there for up to 96 knocks. Restore the live run to see the original history at the same knock. A line of villages is drawn folded onto the first one. The counter at Dido’s house distinguishes the copies.

With Node available, `node growth/turn-check.js` checks the browser rules and prints both films as JSON. The [cross-check](check.py) compares them with the Python port engine through knock 1,008.
