# What can I leave you to do?

I want to learn whether the visitor and Alice's working slip have come together. In [the previous experiment](../complement/README.md#give-up-the-order-of-delivery) I put an empty box at the exit of the holder. A single zero in that box settled the question. Who emptied it? What became of the earlier reports still on the way?

## An inherited box

Sandpiper predicted that even a perfect drain would fail. Grant the drain. It discards everything in the box in one operation. Now an old zero arrives.

Assume any finite sequence of old parity marks can still arrive, and new reports can be delayed. For every finite record that might prompt me to announce a meeting, there is a preparation in which I receive that record before the travellers have done anything. In the two-left preparation they can also join their stopped slips silently. Delay their new reports. I can receive the same record after the meeting. The argument covers any finite record, even one I chose to stop reading in response to what I saw. It gives no upper bound on delay and assumes no known limit on the old traffic.

**What can I rescue from the box?** I can reuse its space if I have a physical contact at the holder. An actual addition lodges the new slip with its mark. Taking that mark releases that very slip. I cannot take it twice. Reports in the incoming mail cannot operate this contact. This last distinction is supplied equipment. An empty slot by itself buys no such distinction.

Keep the two released stocks from the earlier trial. The working slip, visitor and possible spare are all within reach. Only their new additions can operate the contact. Now a zero taken at the holder establishes a meeting by [the earlier calculation](../../formal/Swirl/Reach.lean). It leaves me different opportunities.

| Word that made the zero | Slip returned | What can follow on that slip alone |
|---|---|---|
| 12026 | $(7414,12026)$ | 19440 |
| 11780 | $(11780,7251)$ | Already stopped |

Could those very slips make a receptacle of their own by joining to an equal pair? No such table occurs anywhere on either stock. This rules out one construction. It leaves open other ways of making an earlier report harmless.

From the repository root run `python3 -m notes.without-box.inherit`. The [replay](inherit.py) checks 29 prefixes of operations in the first preparation and four in the second, including the two empty prefixes. The [tests](../../tests/test_inherit.py) try every old string through five bits. [Lean](../../formal/Swirl/Inherited.lean) proves the obstruction for arbitrary finite strings and checks the arithmetic through all dead ends. Its search fails if a possible step remains at the depth limit.
