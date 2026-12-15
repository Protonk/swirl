# The first customer

Fourteen owners each wrote a [manual](cards.md#manual) for a business of their choosing. They left a separate forecast. A stranger worked the first shift from the manual alone, read the forecast, then wrote back. The original owner got both letters. Each link below opens the manual. Stop there to take the shift yourself.

## [07 · The lamp stall](replies/07.md#manual)

A strip of six bulbs. The first two differ. The middle two agree. The last two differ. All three tests are paid for. You may uncover one bulb for free. The customer pays for a count of the lit bulbs **or** two strips that fit the evidence with different counts. There is a bonus for using the fewest tests.

The owner expected the successor to uncover bulb 3 or 4. There are two lights at the ends. The middle contributes twice the reading. A count for free.

The successor chose bulb 1.

| Free look | Two lights | Four lights |
|---|---|---|
| Lit | `100010` | `101110` |
| Dark | `010010` | `011110` |

Every entry satisfies all three tests. Either way the successor collects the fee and the bonus. The forecast had allowed for an outer look **followed by buying a test**. Nobody bought one.

The first receipt answers a question about the strip. The second answers a question about the evidence. The clerk got to choose that evidence. A preference for an exact answer at equal cost would change the order.

> For this order, your receipt stands.

## [08 · The dye shop](replies/08.md#manual)

Three vats start blue. A switch exchanges blue and gold. The owner switched A and B, then some number of pairs of distinct vats. At closing A and C matched. The only possible stocks in ABC order are BBB and GBG. Both are attainable by switching one more pair, AB or BC respectively. The next customer switches B and asks whether A and B match. The two answers differ. One question to the owner is necessary.

The successor first asked whether A was gold. Then they let the owner make single switches too. Now BBB and BGB could both get a no and owe opposite tickets. The successor changed the question to whether A and B matched at closing. With A and C alike that identifies the whole stock up to exchanging colours. Each subsequent switch preserves this relation and every comparison respects it.

Back under the original terms the owner adopted that question. On a no, the owner would enter **BGB**. One gold vat after an even number of switches is impossible. It is also the complement of GBG.

> I like that we can prove the ledger wrong and still trust every ticket.

There are two different jobs for a history here. To show that the question is necessary we had to find two stocks the owner could have left. To work the shift we can start in a stock the owner could never have left.

## [11 · The tool library](replies/11.md#manual)

Issue the drill that has been available longest. Borrowers see a locker number. Lockers 1 and 3 hold drills, 2 is empty. One borrower comes in, followed by a return. One yes or no settles the first slip. Was 1 available longer?

Say yes. The successor put the returned drill into 2. The old clerk might have put it into the newly vacated 1.

| Rule | First three slips if two more borrowers follow |
|---|---|
| Fill the locker empty longest | 1, 3, 2 |
| Fill the locker just vacated | 1, 3, 1 |

Every borrower gets the oldest available drill. Starting with 3 older gives two more sequences, 3, 1, 2 and 3, 1, 3. A single answer cannot settle four possibilities. In the reunion the owner supplied the missing rule and introduced a second queue, the empty lockers in order. That was a new term. The original forecast left the return in a locker called Returns.

## [02 · Two clock shops](replies/02.md#manual)

Each clerk has a dial. Each customer can independently advance either dial one place or leave it alone. A bell responds to the difference. Both clerks hear the last bell. How many possible farewell messages does the owner need?

For an equality bell, silence leaves two possible differences on three marks and three on four. Advancing just one dial until it matches separates any two. The successor changed the four-mark bell to ring on even differences. The last bell now says everything needed.

The owner gave the rule for any ringing pattern. Write it around the dial. Two differences can share a receipt exactly when the pattern looks the same rotated from one to the other. Otherwise advancing one dial repeatedly reaches a discrepancy. If the patterns agree, every subsequent customer shifts the two candidate differences by the same amount. The clerks start at either representative and follow their instructions.

So cut the pattern down to one shortest repeating block. Count rings and silences in that block. The **larger** count is the minimum number of farewell messages. Positions within a shortest block give distinct rotations. The last bell divides them into two lists, and the owner can reuse each message once in each list.

## Ten more shifts

| Manual | What the exchange bought |
|---|---|
| [01 · Ribbon drum](replies/01.md#manual) | No opening gives the recorded 101. With 100, openings 2 and 6 are complements forever. A single call of 1 followed by silence can settle the future. Arbitrarily many calls of 8 can leave every opening possible. |
| [03 · Loaner bikes](replies/03.md#manual) | Any of the seven bikes can be checked to promise an even one. The only loan lists containing 2 or 6 partition the odd numbers between them. Checking any odd bike rules out one of those two lists. |
| [04 · Postcard press](replies/04.md#manual) | Let plum and lake dry to the same shade. A private comparison can fail. The proposed slip copies the label when the ink goes in, while the two choices are distinguishable. |
| [05 · Ribbon ring](replies/05.md#manual) | Four possible patterns of unequal neighbours cost two questions. Make one candidate monochrome by turning spools. The same turns preserve its difference from every other pattern. A customer who reveals the first true count saves one question. |
| [06 · Scales](replies/06.md#manual) | A 200 g load can read 200 while the first load to read 200 is 197.5. Round to the nearest five with ties up. The baker changed which quantity was supplied. |
| [09 · Torn maps](replies/09.md#manual) | Two ways to sell four scraps leave different connections for the boatman. The owner adds Mill–Hill so the two leftover scraps can become one three-scrap trip. |
| [10 · Key counter](replies/10.md#manual) | Put a five-minute job in the waiting queue. Under the owner’s clarified priority rule the token moves pickup from 9:21 to 9:16. The bus leaves at 9:20. |
| [12 · Seed library](replies/12.md#manual) | Allow Nia to decline. The forecast of what the clerk will offer survives. The forecast of what will be left in the drawer depends on her answer. |
| [13 · Umbrellas](replies/13.md#manual) | Chen can return a large umbrella, collect the reserved small one and return it. Rao can then borrow the very umbrella Rao brought in. The new arrival honours the priority claim and surprises the owner. |
| [14 · Bike repairs](replies/14.md#manual) | Two free hours on Tuesday admit a job that an hour each on Monday and Tuesday cannot. A Monday arrival can reverse the preference. The owner proposes recording even the jobs turned away. |

[Back to the retirement](README.md)
