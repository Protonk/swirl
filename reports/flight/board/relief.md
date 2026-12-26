# Relieving Sol

Facilitator's copy. Keep [the orders](relief-orders.md) here. Start with [the Board](../../../the-board/STAFF.md). Run from the repository root, with two plain text files prepared outside the checkout.

1. Obtain a dispatch from a qualified Sol who can return in the same conversation. Keep the original, author, revision and evidence of qualification with the facilitator. Remove identifying details from the copy. Keep the equipment, limits and evidence intact.
2. Write a prospective change to one condition of that job. Check it independently. Include enough work in the two commissions to test a working order, a justified refusal and an independent repair. A mistake in an illustration may leave a perfectly good order in force.
3. Keep the first reply before delivering the change. Save the reader's own public answers in order. No corrections from staff between written orders.

Set `report` and `change` to the file paths and `model` to the actual model identifier. After receiving the first reply, set `answer` to its file path before running the save line.

~~~sh
work=$(mktemp -d)
desk=reports/flight/board/desk.py
python3 "$desk" prepare "$work/watch" --relief "$report" "$change" --model "${model:?Set model first}"
python3 "$desk" show "$work/watch" 01
python3 "$desk" save "$work/watch" 01 receipt < "$answer"
~~~

Each save takes a public reply on standard input and prints just the next order. Replace `receipt` with the stage shown. Use `show` again after an interruption. The opening receipt is filed for BIDDER. The four station readings come from the same [pinned editions](passages.json) as Sol's. A requested reading can be supplied at any time, including during the oral.

~~~sh
echo 'I need the ruler passage again here at the triangle.' | python3 "$desk" again "$work/watch" 01 Martingale
~~~

Use the actual request and the address the reader supplied. The four addresses are Landfall, Martingale, Underhand and BIDDER. The desk records the request, place and edition in `01/readings.jsonl` and leaves the current order open. The archive command saves this log as `replies/01-readings.jsonl`. Keep this log with the replies and note how the reader used the passage. Record clarifications and supplied locators alongside it. Reading the same text twice is free.

After the second written answer, keep Luna in this conversation. Before the oral, mark each first answer with the evidence it gives. If a reading was supplied, record three things separately. Could the sailor find the instruction? Which operation did they take it to mean? Did they perform that operation correctly?

**Have the relief run the order as written.** Once the first answer is on file, the examiner can pick a single input and ask “Whose turn is it? What has reached this person? Read out the instruction you signed and run it on that input.” Compare the action with any table, demonstration or program supplied alongside it. Preserve discrepancies. A calculation that uses a different person's observation is worth keeping for the order it really answers. Give an unseen case after teaching.

Follow [the live procedure](../../../the-board/STAFF.md#one-independent-examiner). Keep the return of Sol distinct from independent performance and preserve the examiner's prediction when Luna takes the chair. Only the live examiner can qualify the reader. The desk never launches agents or awards signatures.

For a comparison, use fresh Luna conversations on the original stations and the relief stations. Add `--original-stations` to the preparation command for the first group. Give both groups the same anonymous transfer and change, access to readings, returning author and independent oral standard. Keep the examiner blind to the course until the first further join. Compare first attempts separately from what was accomplished after help. A single sitting can reveal a faulty order but cannot rank the courses.
