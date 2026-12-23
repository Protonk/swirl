# When did Bob have to know?

[The Conditions of a Calculation](../../papers/the-conditions-of-a-calculation/the-conditions-of-a-calculation.md) · [Original brief](brief.md) · [Replay](check.py) · [Proofs](../../formal/Swirl/Discovery.lean)

Bob can be obliged to find something out even though for **each** pair of arrivals there is a way to do his job without telling those two apart. And a fact he needed in order to produce a number can be irrecoverable from that number. Moving one spare slip changes where the distinction has to be made.

## What Bob is owed

Keep [the three held slips](../appointment/README.md#no-table-to-begin-with). Equal entries make a quiet table. With unequal positive entries a slip holds when its smaller entry divides evenly by three. Otherwise it can replace the smaller number by the sum and say the sum. Joining adds corresponding entries. Use the variant admitting any two held slips to a join.

Originally Bob had (34,21). Sol pointed out that a table fitting may respond to the result without ever sending Bob a receipt. Luna tried the existing hold test on the arriving slip. It passes in **every** case. The old work did not require Bob to learn a name. Giving him the ability to examine possible sums before deciding would supply a new instrument.

Change the commission. At a single place Bob receives one covered slip. The three possible deliveries are Alice’s (21,34), Eve’s (30,55), or the slip (51,89) they made by joining. Call them A, E and J on the bench. No label or call from the preparation travels with the delivery.

**Bob must enable one more ordinary move.** He has P = (34,21) and a second held slip Q = (55,30). He can attach P, Q, or their actual join (89,51). Both reserves are spent in the last case. He gets one attachment to the incoming slip. An unused reserve stays out of reach. No second try. The order has to work for every allowed arrival. We make no promise that anyone acts.

With no reading he cannot guarantee this. Each choice has an exact reverse among the arrivals. Put them together and get a table. Any other pairing gives unequal entries and passes the test for a further move. Here is the examiner’s arithmetic. Each live cell gives the first number the new slip can call.

| Incoming | Spend P | Spend Q | Spend P + Q |
| --- | ---: | ---: | ---: |
| A | Quiet at 55 | 140 | 195 |
| E | 140 | Quiet at 85 | 225 |
| J | 195 | 225 | Quiet at 140 |

## Which distinction?

Pay for one of the following inspections at intake. Each returns one answer attached to a delivered slip. Both faces are real receipts. No arrival supplies no reading. These are grants. In particular a comparison of two parities has two inputs, even though the output takes one bit.

| What the reader returns | On yes | On no | These can stay indistinguishable |
| --- | --- | --- | --- |
| Is the larger entry odd? | P | P + Q | E and J |
| Is the smaller entry odd? | Q | P | A and J |
| Do the entries have different parities? | P + Q | P | A and E |

Thus the third inspection can settle whether Alice and Eve joined **before** Bob spends anything. The first can leave that question open on the very delivery where they did join. No pair of arrivals must be distinguished by every working arrangement. The available stock matters too. Add the held slip (4,3) to Bob’s options and he can spend that one every time. The next calls are 62, 92, 147.

## Ask the same question twice

Use the larger-entry test. Arrange one direct return from the ordinary move. Only the intake and that return bring a slip to the parity test. A join makes no call. An intermediate sum neither triggers the reader nor issues a receipt.

| Incoming | First answer | After attachment | After the ordinary move | Answer on return |
| --- | --- | --- | --- | --- |
| A | No | (110,85) | (110,195) | Yes |
| E | Yes | (64,76) | (140,76) | No |
| J | Yes | (85,110) | (195,110) | Yes |

The newly written number is the larger one. At intake, yes leaves E and J possible. On return, yes leaves A and J possible. Give the hand a place to keep the first face and exclusive custody of this one return. [The reader](../../swirl/dido.py) can establish an earlier join exactly on **two yeses**. Remove the retained face and a fresh listener hearing 195 cannot tell. In fact A and J both go on to say 305 and then hold. The slips are reversals of one another.

Specify what was lost. An ordered slip, the side replaced on the call, or a record of the reserve spent can distinguish these cases. The claim about forgetting concerns the words alone. A listener cannot infer an event from a wait.

For the paper's change of instrument, the person who writes the sum marks which place received it and sends the mark with the number. In the three rows above the reports are **195 right**, **140 left** and **195 left**. A mark alone would group Eve with the joint slip. The number alone groups Alice with the joint slip. Together they distinguish all three. Neither the mark nor the number travelled with the original yes-or-no replies.

## Why a different binary question cannot save the distinction

Take any deterministic arrangement that chooses a payment solely from a two-valued reading and succeeds for all three arrivals. Call the two possible payments X and Y. They have to differ. The arrival opposite X must cause Y to be spent. The arrival opposite Y must cause X to be spent. So the two readings differ. The results are mirror images, and their calls coincide.

Any yes-or-no fact about the arrival that could be answered correctly on every deal from the reading alone **and** from the call alone must therefore take the same value on both readings. This is [`reading_lost`](../../formal/Swirl/Discovery.lean). It concerns an entire question. Particular answers can still rule out possibilities. Mirroring preserves the hold test and commutes with [every ordinary move](../../formal/Swirl/Carry.lean), so retaining all the subsequent solo calls through the next hold does not help.

Now keep the reading until the actual call comes back. It tells Bob the payment. Subtract its total from the call. The remainder is the incoming total, one of 55, 85, 140, all different. This gives [`reading_word_injective`](../../formal/Swirl/Discovery.lean). In the example above even the parity of the call suffices. Comparing the two records requires a means of carrying one to the other.

## Where the proof uses three

The proof that any pair can share a reply uses the remaining third arrival to choose a payment for the pair. The proof that a reply can disappear uses a different fact. Each of the two chosen payments has its reverse among the possible arrivals. Those same two witnesses will still be present if we add a fourth possibility and keep the old payments.

An extension also has to work on the new arrival. For example, admit the stopped slip (89,51) as a fourth possibility. Attaching P gives (123,72), Q gives (144,81) and their join gives (178,102). The smaller entries 72, 81 and 102 all stop the work. Even a person who knows the whole slip cannot keep the promise with those choices. Adding (4,3) to the **payments** in the original three cases had the opposite effect. The same choice worked without any reading.

There is a second way to recover the payment in the original arrangement. A person given access to the unused slips can tell that Q alone means P was spent, P alone means Q was spent, and no reserve means both were spent. Together with the next sum, this inventory identifies the arrival. That inference depends on knowing the arrangement. The comparison below holds the inventory fixed while changing how it came about.

## Move Q to the other side

Give Bob no reading. Always attach P. Put Q within reach of the **result**. Use the existing [local actions](../appointment/three.py). Luna challenged an attempt to join Q to everything. That would turn J into (140,140) and strand it.

* On A, the first result (55,55) admits Q as a guest. Its high entry is 55 and 30 is strictly between half of 55 and 55. The join gives (110,85).
* On E and J the results (64,76) and (85,110) can move. Neither holds. Neither is a table. Q has no eligible join and remains unspent.

Each case has exactly one enabled action at this point. Nobody waits for a failed move to announce a table. On A, compare the two actual expenditures

$$ A+(P+Q)=(A+P)+Q. $$

Only the right side made the table. At the first call, for **each** allowed arrival, both arrangements leave the same ordered slip and the same unused arithmetic stock. All later work supplied just that stock under the same rules starts alike. This comparison excludes the wiring and any retained inspection record. Inspecting what remains cannot establish whether Bob needed to inspect the arrival. The guest fitting still acts on a real distinction.

## Checks and limits

We predicted the diagonal failures, that any pair could share a receipt and that a working binary reading would always lose a distinction in the call. The stronger test was to reproduce the entire arithmetic stock with Q on the far side. Of the eight successful assignments of payments to the three arrivals, only the larger-entry assignment above reproduces it on every arrival.

~~~sh
python3 notes/discovery/check.py
python3 -m unittest tests.test_discovery
python3 formal/check.py
~~~

[The tests](../../tests/test_discovery.py) check the 27 assignments and all 72 deterministic binary arrangements, including both names for each face. Twelve arrangements succeed, giving six different assignments. The saved face plus the next exact word identifies the arrival in all twelve. Keeping just the parity of that word succeeds with the face in eight. Two assignments using three distinct payments give three distinct calls, outside the binary claim. Lean proves the binary result for arbitrary functions. The three concrete returns are also compared in Python and JavaScript.

**For the next watch.** Let a second slip enter before the first return. What could give either traveller the right to say which two yeses belong together?
