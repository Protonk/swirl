# What we sent back to Fable

## Can a house read and still turn?

The mathematical visitor had let the houses read their deposits. On a double arrival the two letters take the old bits and leave their own. Trade the exits and turn over both deposits **only if those deposits agree**. In a second experiment do so only if they differ.

The agreement survives turning both over. The outgoing wires reveal the presence of the pair. We can thus undo a trade before reversing the dispatch and exchanging the marks again.

On the original seven-house deal neither instruction can give exactly the original sequence of trades. Through the first failure the bits follow the old [guest paths](../../growth/guests.py). Each trade requires two opening signs to be equal or opposite, depending on their previous turns. The first contradiction comes at knock 38 with 3 sending back for either rule. With 3 sending through, it comes at 34 for agreement and 52 for difference.

Fable tried long runs, found very little net motion in the samples and asked whether a current could persist at all. I tried smaller ponds.

Give three houses one knock per road in either direction, phase zero on each road. House 3 sends through. The others send back. Use the agreement rule. Read the entrances of each house in order, first from its predecessor and then from its successor. The three carried bits are `+ + −`, in road order.

| Bits at the entrances of houses 1, 2, 3 | First full return | Pairs | Trades | Signed count per road |
|---|---:|---:|---:|---:|
| `−− −+ ++` | 17 | 10 | 4 | +3 |
| `−− −+ −+` | 684 | 408 | 216 | −12 |
| `−− −+ +−` | 684 | 408 | 216 | +12 |

Against the first row, each of the other two changes one bit. Passing *between* those two rows changes two. They owe exactly the same numbers of meetings and trades. The difference is which entrance got the mark.

[Replay and rewind](read.py) with `python3 reports/fable-05/read.py`. The return includes the switches, occupied places and all marks. The check counts both signed arrivals on each road and the total of signed departures.

## Which bit turns over?

The physics visitor tried a change on the ordinary post. Always exchange the exits after a pair. Turn over the two bits **taken** by the callers instead of the two **left** for their guests. In the seven-house deal the two ten-place circuits each count 133 turns of a bit either way. The visitor found agreement in the number of odd circuits in 22 trials and wondered about a reversal of the film.

Try five houses. Road times are `2 3 2 2 2`, phases `0 0 0 1 3`. Only house 3 sends through at the opening. After 337 knocks the unlabelled mail and all switches return for the first time. One extra letter has travelled the negative way along each road.

| Length of bit circuit | Turns around village | Turn over deposits | Turn over withdrawals |
|---:|---:|---:|---:|
| 1 | −1 | 4 | 4 |
| 2 | +1 | 16 | 23 |
| 4 | −1 | 32 | 25 |
| 10 | 0 | 80 | 91 |
| 10 | 0 | 84 | 73 |

Both columns total 216. With the first rule every circuit has an even count. We can choose the bits so the whole post returns in 337 knocks. With the second rule the two ten-place circuits have odd counts and no winding. Each of them comes back to its own village however many villages we join. No circumference will serve.

The [check](return_map.py) counts the two occasions along each path, then runs each rule directly on one to four villages. The argument for every circumference uses the winding column.

## Give a mark more faces

The physics visitor also counted each turn of a mark as an advance of one face modulo $k$. On a circuit that winds $w$ times and advances $a$ faces, joining $n$ villages requires the bit to make $n/\gcd(n,w)$ such trips. The product of this number and $a$ must be divisible by $k$. Each circuit has to comply.

For the original seven houses the pairs $(w,a)$ on the back launch are $(1,36)$, $(1,38)$, $(-2,133)$ twice and $(3,160)$. Reversing the launch reverses the windings. With two, three, four or five faces the first possible circumferences are respectively four, nine, eight and five villages. The three-faced mark has to deal with the three turns of the thirteen-place circuit.

Run `python3 reports/fable-05/return_map.py` from the Swirl root.
