# The thirty-fourth exchange

Give each of the [seven houses](TURN.md#deal) two bits of ink for every visit. Mark the door by which a letter came in. If two come together, mark both. If nobody comes, do nothing.

A letter comes alone, two come together, a letter comes alone by the first door. The last letter leaves by that same door.

**Exchange the exits when it has gone.** Keep the ordinary exchange after two arrivals. These are the only instructions. A house needs neither a seal nor a date. The roads and their order of dispatch still belong to the original post.

## Before connecting the switch

Try the test at every house on every visit of a complete anonymous return, wrapping the last visits round to the beginning. Each launch gives just one signal in 336 knocks. With 3 sending back, the letter leaves house 6 clockwise at 296. With 3 letting through, it leaves house 5 anticlockwise at 42. Each points the way the current goes.

Repeat the village around the pond. By induction each copy receives the same arrivals and makes the same trades. Every copy gives the signal. None can tell how many have given it.

Move any one of the seven initial shuttles forward by one place in either launch. All fourteen neighbours have zero net current. There are 314 signals among their first anonymous periods. We can exclude every one by insisting on the last **seventeen** arrivals of the first signal, naming the doors relative to the last one. Sixteen still admits two. Now move the third shuttle *back* a place in the through launch. House 2 at 3692 matches even the last **twenty-three**. Its pond carries zero net current in 6116 knocks.

We chose those seventeen by inspecting a family of ponds. We have given the houses three.

## Connect it

First let a house erase the oldest visit when it keeps the latest two. It can test three with the incoming one. Start with empty books.

| Opening at 3 | Extra exchanges | Last one | First state on the cycle | Period with seals | Current on every road over this period |
|---|---:|---|---:|---:|---:|
| Back | 33 | house 1 at 1068 | 1073 | 152 | 0 |
| Through | 33 | house 3 at 814 | 819 | 152 | 0 |

Even the last loss can be located. Compare the states at 1072 and 1224 in the first run. All the mail, down to the seals, and every switch agree. So do six books. Write 1 for the previous door and 2 for the next. House 1 has `1 2` and `2 2`. On the next dispatch it loses the distinction. The resulting states agree exactly.

Install the empty books at each of the 336 phases of either launch. In all 672 trials there are 33 extra exchanges. The anonymous state reaches the repeating part in 785 to 1120 knocks. Its period is 76. No signal occurs on it.

Give each house fresh paper forever. The last three marks are the same by induction, so all the mail does exactly as before. We can now go backwards. Look for the departing letters on the two fixed outgoing wires of each house. The marks and the outgoing side tell which extra trades to undo. Reverse one ordinary dispatch. Each occupied entrance now tells its house which entry to take off the end of the scroll.

## Let the paper come round

Use a circular strip of at least three places. On a visit turn over the bit at each occupied door in the oldest place and put that place last. Apply the very same test to the three newest entries. Two marks on the same wire cancel. To go back, do as with the scroll, then turn over those same bits and put the place first. Even a zero may have to go back. The departing mail says where to look.

In the back launch, nobody has used more than 383 places by the thirty-third exchange. In the through launch 297 suffice. Any strip at least that long in the respective launch agrees so far. On a **finite** strip the inverse makes the whole evolution a permutation of a finite set. The opening state returns. Its exchanges must recur.

Thus there must be a thirty-fourth exchange. We can postpone it past any proposed date by supplying enough untouched paper to get past that date. The date need never appear in the instructions.

| Places per house | Thirty-fourth exchange in the back launch | House |
|---:|---:|---:|
| 399 | 1524 | 7 |
| 400 | 1294 | 3 |

At 1294 house 3 receives its 456th visit. Its most recent three arrivals were `3 2 2`, where 3 means both. The departing letter uses door 1.

| Places | Old entries coming round | Add the arrivals bit by bit | Exchange? |
|---:|---|---|---|
| 399 | visits 55–57, `1 3 2` | `2 1 0` | No |
| 400 | visits 54–56, `2 1 3` | `1 3 1` | Yes |

With one more place the house acts 230 knocks sooner. It has read its instructions correctly. The visit it appears to remember at the beginning of the three never happened that way.

[Run the comparison](house.py) with `python3 -m growth.house`. [The checks](../tests/test_house.py) rewind both finite runs through the extra exchange without a saved film. The dates, the count of exchanges and the currents are the investigator’s.
