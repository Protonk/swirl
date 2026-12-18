# Four letters home

[Open the two roads](callers.html) and try **the old clock**. We are two letters short. Go back to **the return** and let either A0 or B0 through. Make the remaining moves in any order. Uncover the seals.

## Seven photographs

Take the [growing post](README.md#what-we-put-in), side three, seed four, straight launch. At 64 find the circuit containing input 8. Keep its twenty places. Nobody outside trades into this company during the six departures.

| Photograph | Circuit lengths | Occupants in circuit order |
| --- | --- | --- |
| 64 | 20 | 3, 58, 111, 19 |
| 65 through 69 | 10 and 10 | 111, 19 on A and 58, 3 on B, up to rotation |
| 70 | 20 | 3, 58, 19, 111 |

Cover the names. Keep the roads and the occupied places in each photograph.

Give every switch a digit. Put a letter on the link **entering** a switch when the digit differs from its predecessor. A switch with unlike neighbours copies its predecessor. Thus `011` becomes `001`. One disagreement has gone one place forward. We use [Underhand §§12–15](https://github.com/Protonk/underhand/blob/759f9e7249f5939256ad402184c5162cc69c0523/paper/one-bit-is-all-you-need-and-you-aint-got-it.md#12-the-vacant-place) with the place numbers advanced by one.

Try making the film. At each knock let every eligible switch copy. Then exchange the exits that the old post exchanged. Every letter in these photographs has room ahead of it.

**Every shorter stretch works. The seven photographs together fail.**

Choose the first digit on each circle. The letters give every other digit by successive comparisons. Check the closing comparison too. At 64 we have two settings, one the complement of the other. At the split the settings at the two cuts agree, so both deliveries survive the exchange. The first setting gives these two rows, beginning at inputs 81 and 82 where the reunion will take place.

| Photograph | A | B | Places occupied on each |
| --- | --- | --- | --- |
| 65 | `0000001111` | `1111110000` | 0, 6 |
| 66 | `1000000111` | `0111111000` | 1, 7 |
| 67 | `1100000011` | `0011111100` | 2, 8 |
| 68 | `1110000001` | `0001110001` | 3, 9 |
| 69 | `1111000000` | `0000111111` | 0, 4 |

At 69 both zeroes have callers. Pass both on. Just before exchanging the exits, A begins `01` and B begins `10`. Cross those two links. We get `00` and `11`. The only letters left are at A5 and B5. Complement the entire history and the same two go missing.

Drop 70 and the table works. Drop 64 and we may complement B alone throughout the table. The first two digits now agree *between* the rows, so both deliveries survive. This accounts for every proper interval.

## A desk for two callers

Keep the two circles from 65. Leave the grid, the other mail and the general knock behind. We have supplied a common desk at the two zeroes. Only this desk may exchange exits. The calculation begins with the two rows above, up to simultaneous complementation.

* The opening callers at the desk may each pass once. The desk remembers which have passed. Each copy anywhere requires a caller and a vacant place ahead.
* On the next visits wait for two ready callers. Compare the two switches at zero. If different, serve either one and wait again. If alike, serve both and exchange their exits. This is one service costing two changes. The copies commute. Both new links are occupied.
* Away from the desk take any available move.

Who chooses between the two callers? We allow either single service. The desk must exclude a second one during that decision. An order of arrival can settle it. If we insist on a deterministic choice from the two rows at 69, respecting both an exchange of roads and a complementation of all switches, there is a difficulty. Doing both leaves the rows unchanged and exchanges the proposed answers.

We count all serial orders of the permitted actions. There is no draw and no prescribed rate. The bare desk gets all four letters through in every order. At the exchange it can leave the other two in 64 different arrangements.

## Two seats

At the split, each road marks the place just behind its other caller. Both marks happen to be at 5. This costs a local mark. A caller in a seat waits until somebody is immediately behind, asking to come in. The neighbour can make the request by showing the occupied link at its own entrance.

Keep the two deliveries at the desk after the exchange. Each remaining caller can still move under the same rule. Run until no further copy is allowed. We have supplied a stopping rule. Nobody on either road has been given a signal that it has taken effect everywhere.

| Start | Rule | Orders | Changes | Distinct final sets of occupied places |
| --- | --- | ---: | ---: | ---: |
| Split, 65 | Stop at the exchange | 144,295,568,945,970,084 | 24–38 | 64 |
| Split, 65 | Keep the seats | 292,630,105,152 | 30 | 1 |
| Return, 69 | Stop at the exchange | 199,394,976 | 10–22 | 60 |
| Return, 69 | Keep the same seats | 624 | 14 | 1 |

The runs from 69 begin with both opening permissions spent. Where seats are in use the marks remain where they were put at 65. The [counter](callers.py) visits each reachable state, rejects cycles and adds the counts of continuations. An order runs until it reaches the stated stopping point or no further action is possible. Interchanging two independent actions counts twice. These counts carry no probabilities.

With the seats we always get A1, A5, B1 and B5, the four places in photograph 70.

## Why thirty?

Count on one road from 65. Let the place numbers of the two letters add to six at the start and six at delivery. Each copy adds one to the sum except a passage from 9 to 0, which subtracts nine. Thus the work on that road is ten times the number of such returns. The exchange itself leaves the two outgoing places occupied and changes neither sum.

At least one return on each road is needed to replace the opening caller. Place zero begins occupied and ends empty. Its switch therefore changes once more than the number of returns. The two switches at zero began opposite and must end alike. The return counts must therefore differ in parity. Ten changes on each road will never do. Thirty is the least possible total under these terms.

Here is one way to pay. Follow the table to 69. On A alone change switches in this order.

~~~text
0 1 2 4 3 5 6 7 8 9
~~~

At 5 the caller has company immediately behind. Every switch has changed once. The places are occupied exactly as at 69. Make the joint delivery and change both fours. We have recovered all seven photographs at selected stops, with ten additional changes between the last two.

Do this on B instead. The two complete settings at delivery are complements. Give the letters their old seals for the investigator, following the exits taken before each trade.

| Account | A1 | A5 | B1 | B5 |
| --- | ---: | ---: | ---: | ---: |
| Original film | 19 | 111 | 3 | 58 |
| A pays ten extra | 111 | 19 | 3 | 58 |
| B pays ten extra | 19 | 111 | 58 | 3 |

The [independent replay](../tests/test_callers.py) moves named mail into vacancies. It finds exactly these last two possibilities, each in 146,315,052,576 orders. One pair has always changed places. No switch reads a seal.

Leave the roads separate and keep the old knock. The two gaps on each are four and six. The occupied places first return after ten knocks, when each switch has changed twice. We can wait as long as we like for the missing complement.

### Change the gaps

Put the second caller at six on a circle of twelve. The seat stays at five. The old clock now gives the second delivery at seven. Both accounts still bring back four letters. They disagree about where to look for two of them.

More generally, with gaps of $a$ forward from the desk and $b$ back to it, we put the seat at $a-1$. The old clock takes $b$ knocks to bring the second caller to zero and one more to deliver. Its other letter then stands at $b+1$. The two addresses agree when $a-b=2$. We tried all four ordered pairs of fours and sixes. The six followed by the four is the only success.

## Can the desk announce delivery?

Try **Join early** and **Join late**. Give the desk both its switches, both immediate neighbours of each, its opening permissions and the exchange. Record every change of that view. A digit below tells which switch copies on the named road. The plus sign is the joint service.

~~~text
A016789 B012346789012356789 + A234 B4
A016789 B012346789012356789 A234 B4 +
~~~

The four copies which pass from one side of the exchange to the other touch none of the six switches in view. The desk's whole record agrees. At the exchange one account still owes four changes. The other owes none.

Now put a recorder at **every** switch. [Room for a witness](CLEARANCE.md) asks which differences an entire collection of local records can miss.

~~~sh
python3 -m growth.callers
python3 -m unittest -v tests.test_callers
~~~
