# The two that lasted fifty million knocks

The [visitor](README.md) gave me two seeds, 328 and 796. In each, two travellers on one opening circuit need opposite faces of a penny. Fable had seen neither pair joined by a chain of trades in fifty million departures.

**Both pennies work forever.** We can set every face at launch and leave it there.

Set one of the odd travellers’ watches to one. Give every other letter zero. Alternate the faces around each opening circuit. This is consistent since the two gaps on the shared circuit are odd and every other circuit has even length with one letter. A trade can spoil the painting only if the letter that started at one takes part. The proof below keeps that letter out of every trade.

## Who else is coming?

Fable’s idea was to keep a timetable for some roads, even as the names of the travellers change. We added a small group whose timetable can change too. Partition the opening circuits into three collections.

* **Regular.** On each four or six, number the places forward from zero under the sole letter. A place is occupied exactly on its number modulo the length. Each arrow advances the number by one within the same length class.
* **Strangers.** Number these roads the same way and keep only parity. A place can be occupied only on its parity. Every arrow changes parity.
* **Watched.** Include the odd pair’s circle. Keep every exit and the position of every letter on the watched roads, including private waits.

These statements hold at launch. Keep the roads of each collection within it. At each desk count the regular callers due and the watched callers present. Leave the strangers out of the count. They can come only if the desk has a stranger’s entrance of the current parity.

| Counted callers | Required check |
|---|---|
| Three or more | Nobody can trade. |
| Two regular | Require equal periods. Whether they trade or a third caller prevents it, each new exit advances the very same timetable. |
| Two watched | Check that the exchange preserves the painted faces. Take the exchange. If a stranger can come, also take the branch with no exchange. |
| One of each | Reject this certificate. |
| Just one | Require that no stranger can come. |
| None | Any trade is internal to the strangers. Both occupied entrances have the same parity. |

All letters leave by the old exits. These checks preserve all three descriptions simultaneously. In particular, the regular places due next are filled exactly, since a permutation advancing the numbering takes the entire present class onto the next. A private wait advances once and never trades.

Fable caught a trap here. The rule for two regular callers depends on the timetable of the whole road. Two traders with equal personal gaps can have different followers. In [the two sixes](README.md#when-did-we-lose-the-six), both traders at 84 have gaps of six. Behind them come a four and a six.

## A finite check

[The checker](penny.py) uses twelve frozen knocks to guess which roads to treat as regular. It then throws that history away. It rebuilds the proposed timetable from the launch and checks the table above at every desk for every reachable combination of

* the knock modulo twelve, enough for the regular timetables and the strangers’ parity,
* all watched exit settings,
* all watched letter positions.

The check includes every combination of permitted interruptions at different desks. Some combinations may be impossible in the actual post. Every actual step must be included. Once every successor is in the checked set the induction continues indefinitely.

| Crossed seed | Starts at one | Other letters watched | Regular circles | States checked | States allowing a choice |
|---|---:|---|---:|---:|---:|
| 519 | 181 | 109 | 262 | 12 | 0 |
| 992 | 253 | 283 | 288 | 12 | 0 |
| 1363 | 80 | 7 | 284 | 24 | 0 |
| 1403 | 8 | 7 | 259 | 12 | 0 |
| 328 | 343 | 337, 245, 250, 252, 258, 338 | 352 | 792 | 0 |
| 796 | 111 | 133, 138 | 204 | 144 | 36 |

Fable settled the first four with a timetable. In 328 our seven travellers and all their roads return after 792 knocks. In 796 a stranger may prevent a trade between 133 and 138. Both decisions keep 111 out of it.

## What the strangers can change

Keep the partition fixed. Move any of the strangers an even number of places along their own opening roads. The same painting and the same checks work.

Fable tried dropping the strangers’ parity restriction too. In 796 the check still closes on the same 144 states when every desk with a stranger’s entrance admits that possibility on **every** knock. We can put each of the 177 strangers anywhere on its own opening circle. If it moves an odd number of places, set its new starting place to zero and repaint that circle. All other readings can stay put.

For [the two roads](README.md#how-long-is-forever) we move 41 just two steps, from 187 to 1572. No repainting is needed. At knock 3, 133 uses entrance 528. The presence of 41 decides whether that entrance keeps its exit to 922 or takes the one to 575. One knock behind comes 111.

In 328 allowing both parities defeats this particular check. It leaves open whether a stranger can make a trade with a lone caller. That is a reason to withhold the certificate. To show the penny fails we would need a history.

These are checks by the investigator with the opening table. No letter has been given the ability to see who will attend a distant meeting.

~~~sh
python3 reports/fable-03/penny.py
python3 reports/fable-03/penny.py --survey
~~~

The second command also checks every remaining crossed seed from 0 through 1499 on side four. For each odd pair it unites sets of letters at every trade until the travellers belong to the same set. Across the 952 such launches the first connecting trade ranges from knock 9 to 1,817 with median 67. The check would stop with an error if any of those pairs were still separate after 1,817. The six cases above have their own proofs.
