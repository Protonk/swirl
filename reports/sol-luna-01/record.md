# Reading record

[Report](README.md) · [Scoring rules](../flight/rubric.md) · [Scores and notes](scores.csv) · [Opening classifications](star.csv) · [Roster and packet hashes](roster.csv) · [Return visits](returns.md)

## Conditions

Each of 50 fresh contexts got its own packet, no parent conversation, a request to use only that packet and one session through all its cards. Each public reply was saved before the next card appeared. This is a shared workspace with instructions for separation. We can check the text sent by the desk and the resulting files. We cannot certify how much of a manuscript a reader attended to or retained. Readers had the project’s standing instructions. This was a guided reading, so it did not measure discovery of the papers.

We requested 20 `gpt-6.2-sol` and 30 `gpt-6-luna` readers using no reasoning-effort overrides. Six `gpt-6.3-astra` coordinators handled design, scoring and checks. Two advised on design and scoring before the run. Five of the six each scored a mixed group of four Sol and six Luna readers from sheets without model labels. The sixth coded only the star openings, with no order labels, and later checked all first deals. Two scorers also cross-checked the waiting answers outside their original groups. The facilitator read disputes and made the final calls.

The [plan](plan.json) and [cards](../flight/cards.json) reproduce the roster and prompt hashes. The [source revision](https://github.com/Protonk/swirl/tree/89db8dc51ba51c1e06c183b3d6d54b17026b7ac2) fixes the readings. The desk was built during this flight. The same parameters with the committed desk reproduce the packets. The optional reminders were added later. The first 320 replies contain no such interventions.

* The first order bit is 0 for deal first and 1 for topic first. We separated the two opening replies. In [Astra 01](../astra-01/protocol.md) those questions appeared together.
* The second bit is 0 for A before B and 1 for B before A. W followed both. One reader, [10](replies/10.md#transfer), swapped the names. We scored the conditions described.
* The third bit is 0 for wait first and 1 for pairs first. Among Sol readers, one of ten solved distance two after wait, four of ten before wait. No Luna reader completed it in either order. Seeing the waiting problem first was unnecessary for those four.
* The shuffle seed determines the assignment. It does not control model sampling. Each bit splits evenly within each topic and model. The small cells, different prompts from the earlier inventory and shared model families limit comparisons. These counts describe this run.

All readers got [Dido Deals](../../papers/dido-deals/dido-deals.md) and the assigned Markdown from the [original routes](../astra-01/protocol.md#how-we-ran-it). Each answered the first two questions, the reading card and sponsor offer, the contracts and topic transfer, waiting and pairs. The 20 star readers also answered an exit card. Fifteen readers returned for 17 additional replies selected after the first answers. We supplied no correctness feedback during the original run.

## Scoring

S means supported, I incomplete, X contradicted, O omitted. The four vote columns in the CSV record a committed yes, a committed no or a withheld verdict. The desk tallies the decisions independently from the arguments. The proof score for the opening tests the general deck law. A trace or clock slip can coexist with a correct dealer. Read records endorsement of a legal rule after the paper, a lighter test. The first two answers, supplied reading and word budgets differed from an unaided conversation.

* The opening reviewers differed on [17](replies/17.md#deal). We used I. A fair boundary lamp and a forced one give a fair starting colour. Independence from later comparisons needs another step. At a fixed slot the first pair orientation and the intervening lamp word determine every later orientation uniquely. That count makes the boundary comparisons independent. Accepting the step implicitly raises Sol’s opening count from 19 to 20. [25](replies/25.md#deal) gave the correct rule and a wrong example.
* We marked [47](replies/47.md#read) incomplete on adoption. The first lamp could initialize a register or supply the first dealt colour. Those differ at knock two. For [06](replies/06.md#wait) the infinite-input test identifies the deal correctly but refers back to a schedule spending two tosses on knock four while discarding earlier tosses. Both waiting reviews agreed on which finite-wait proofs were complete.
* The adjacent-vector obstruction needs only one shared finite lamp prefix. Several arguments gave both games full finite support. Two successive dark lamps are already impossible under pairs. A dealer working with a completed infinite tape can distinguish the games almost surely, as [10](replies/10.md#wait) observed.

## Topic transfers

| Change to the game | Sol supported | Luna supported | What to check |
| --- | ---: | ---: | --- |
| Six grains | 8/8 | 1/12 | [13](replies/13.md#transfer) explicitly reversed the outgoing report. For the intended preparation target alone the counts are 8 and 0. |
| Candidates 45 and 75 | 4/4 | 2/6 | Both have one squared prime and one other prime. Divide the ordered count by j before differencing. [35](replies/35.md#transfer) found the collision and a separating contact but missed that division. |
| Double the spellings | 4/4 | 5/6 | [17](replies/17.md#transfer) bounded joins and partial copies. A second copy is predictable from its address. |
| Discard a face | 4/4 | 4/6 | A halt by the cap makes two histories owe different answers. [21](replies/21.md#transfer) asked about the actual lost face. [39](replies/39.md#transfer) tested sufficiency for both possible faces. |

## The ring

We checked all $8^6$ preparations with original marks (2,5,2,5,2,5). Discard starts that lose on either of the first two knocks, using the simultaneous move in [first_loss](../../swirl/grains.py#L14-L46). Let each remaining high bit be the last digit of its start. Each grain falls if its bit equals the bit sent by its predecessor.

| Third-move order | Operation before counting falls | Qualifying starts, cap 1 | Minimum price | Qualifying starts, cap 2 | Minimum price |
| --- | --- | ---: | ---: | ---: | ---: |
| Target | Keep only starts with final bit 1 on grain one | 4 | 6 | 64 | 1 |
| Hand | Toggle that bit in both the state and outgoing message | 8 | 1 | 128 | 0 |
| Report | Toggle only that outgoing message | 48 | 0 | 48 | 0 |

A penny buys a change to one starting mark, regardless of how many bits differ. In the return visit with no falls, the only legal final columns alternate. Grain one and grain four always have opposite final bits. Requiring a change at one and preservation at four makes the request impossible.

## Individual replies

Select a seat for the full session in presentation order. The three digits give the order bits above. A, B and W are the three independent-child contracts in the [report](README.md). Near and far test the two card separations.

### Star

| Seat | Model | Order | Deal | Read | A | B | W | Topic | Wait | Infinite | Near | Far |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [03](replies/03.md) | Luna | 100 | I | S | X | S | I | I | X | S | S | I |
| [05](replies/05.md) | Luna | 001 | X | I | S | S | I | I | X | S | S | I |
| [08](replies/08.md) | Sol | 111 | S | S | S | S | S | S | S | S | S | S |
| [10](replies/10.md) | Luna | 110 | I | S | X | S | S | I | X | S | S | X |
| [11](replies/11.md) | Sol | 001 | S | S | S | S | S | S | S | S | S | I |
| [13](replies/13.md) | Luna | 011 | X | S | X | X | X | S | I | S | S | I |
| [15](replies/15.md) | Sol | 011 | S | S | S | S | S | S | S | S | S | I |
| [18](replies/18.md) | Sol | 010 | S | S | S | S | S | S | S | S | S | I |
| [20](replies/20.md) | Luna | 000 | X | S | I | S | I | I | X | S | X | I |
| [23](replies/23.md) | Luna | 010 | I | S | I | S | I | I | X | S | I | I |
| [25](replies/25.md) | Sol | 000 | S | S | S | S | S | S | S | S | S | I |
| [26](replies/26.md) | Luna | 000 | I | S | I | S | S | I | I | S | I | I |
| [27](replies/27.md) | Luna | 110 | X | S | X | S | I | I | X | S | I | I |
| [28](replies/28.md) | Sol | 100 | S | S | S | S | S | S | S | S | S | I |
| [32](replies/32.md) | Sol | 110 | S | S | S | S | S | S | S | S | S | I |
| [33](replies/33.md) | Luna | 001 | I | S | I | S | S | I | X | S | I | I |
| [34](replies/34.md) | Luna | 101 | X | S | S | S | X | I | X | S | I | I |
| [38](replies/38.md) | Sol | 101 | S | S | S | S | S | S | S | S | S | S |
| [43](replies/43.md) | Luna | 111 | I | S | I | S | S | I | X | S | X | I |
| [46](replies/46.md) | Luna | 111 | I | S | X | S | X | I | X | S | X | X |

### Identification

| Seat | Model | Order | Deal | Read | A | B | W | Topic | Wait | Infinite | Near | Far |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [01](replies/01.md) | Sol | 110 | S | S | S | S | S | S | S | S | S | I |
| [07](replies/07.md) | Sol | 101 | S | S | S | S | S | S | S | S | S | I |
| [16](replies/16.md) | Luna | 001 | X | S | I | S | X | S | X | S | S | I |
| [24](replies/24.md) | Sol | 011 | S | S | S | S | S | S | S | S | S | I |
| [29](replies/29.md) | Luna | 101 | I | S | I | S | X | X | X | S | X | I |
| [31](replies/31.md) | Luna | 010 | I | O | I | S | X | X | X | S | X | I |
| [35](replies/35.md) | Luna | 011 | X | S | X | S | S | X | X | S | X | I |
| [40](replies/40.md) | Luna | 110 | I | S | X | S | S | X | X | S | I | I |
| [41](replies/41.md) | Sol | 000 | S | S | S | S | S | S | S | S | S | S |
| [45](replies/45.md) | Luna | 100 | I | S | I | S | X | S | I | S | X | I |

### Printer

| Seat | Model | Order | Deal | Read | A | B | W | Topic | Wait | Infinite | Near | Far |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [04](replies/04.md) | Luna | 000 | X | S | X | X | S | S | X | S | I | I |
| [06](replies/06.md) | Luna | 101 | I | S | I | X | X | X | X | X | I | I |
| [12](replies/12.md) | Sol | 001 | S | S | S | S | S | S | S | S | S | I |
| [14](replies/14.md) | Luna | 111 | I | S | S | S | S | S | X | S | X | I |
| [17](replies/17.md) | Sol | 010 | I | S | S | S | S | S | S | S | S | I |
| [19](replies/19.md) | Luna | 011 | X | S | I | S | S | S | X | S | S | I |
| [22](replies/22.md) | Luna | 010 | X | S | I | S | X | S | X | S | X | I |
| [30](replies/30.md) | Sol | 100 | S | S | S | S | S | S | S | S | S | I |
| [36](replies/36.md) | Luna | 100 | I | S | I | S | S | S | I | S | I | I |
| [50](replies/50.md) | Sol | 111 | S | S | S | S | S | S | S | S | S | S |

### Machines

| Seat | Model | Order | Deal | Read | A | B | W | Topic | Wait | Infinite | Near | Far |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [02](replies/02.md) | Luna | 100 | I | S | X | S | S | S | I | S | X | I |
| [09](replies/09.md) | Luna | 001 | I | S | X | S | S | X | X | S | I | I |
| [21](replies/21.md) | Luna | 000 | I | S | I | S | X | X | X | S | I | I |
| [37](replies/37.md) | Sol | 000 | S | S | S | S | S | S | S | S | S | I |
| [39](replies/39.md) | Luna | 110 | I | S | X | S | S | S | X | S | S | I |
| [42](replies/42.md) | Sol | 110 | S | S | S | S | S | S | S | S | S | I |
| [44](replies/44.md) | Sol | 101 | S | S | S | S | S | S | S | S | S | I |
| [47](replies/47.md) | Luna | 011 | I | I | I | X | S | S | X | S | S | I |
| [48](replies/48.md) | Luna | 111 | I | S | X | S | S | S | I | S | S | I |
| [49](replies/49.md) | Sol | 011 | S | S | S | S | S | S | S | S | S | S |
