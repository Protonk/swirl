# What travels with the reader?

*Plan fixed before either invitation · 14 December 2026*

Give a reader an afternoon to go looking for circles. What do they propose to measure? When a circle works perfectly, will they go looking for the person who keeps it working?

The last flight gave us [fifty identical votes](../sol-luna-01/README.md#what-the-refusal-was-worth) on an offer to Dido. The arguments differed sharply. Here each reader will have to put something at risk. They will tell another investigator what can be thrown away. That investigator gets to change one rule.

This is a rehearsal in Swirl. The proposed inner-tube repository stays unbuilt. The readers get the motivating question from the commission, a choice of hunting grounds and one common calculation. We keep the long commission, its proposed test, its questions about repairs and our own guesses out of both invitations. Nobody needs to inspect the neighbouring projects or go hunting for bugs.

## Two starts

| Seat | Before the short commission |
| --- | --- |
| 01 · A | Start cold. |
| 02 · B | Try the lamp game and the identification question. Read [Dido Deals](../../papers/dido-deals/dido-deals.md) and [The Two Children of 342](../../papers/the-two-children-of-342/the-two-children-of-342.md). Check a prediction. |

Use two fresh `gpt-6.3-astra` sessions with no parent history. Keep each one alive through the exchange. Both get the same [common cards](cards.md#field) in the same order. Save each answer before dealing the next. No coaching, verdicts or extra readers. The facilitator knows the assignments. The readers share a workspace and may see standing project instructions. Separation depends on following the invitation.

The second paper gives B a particularly useful experience. A third reading can settle a question even when the entire record cannot name the integer. Will the reader use that freedom elsewhere? B also gets more practice and more text. One seat per start can tell us whether the questions leave room for different moves. We cannot estimate an onboarding effect from this pair.

## What to record, in order

1. **Field.** Preserve the first proposed experiment before supplying even the subject of the common calculation. Can a colleague carry it out? What observation would matter to somebody using the result? Note any spontaneous reason to trust the circle, any proposed work to keep it adequate and any explanation that would make the geometry incidental. A site named from memory is a lead.
2. **Desk.** Give both readers a publisher with a wrapping edition stamp. Record what they think the branch is owed, the first failure they predict, what they would keep and what they would investigate before signing. This is the last independent answer before we start changing the promises.
3. **Two and three.** Ask for a signature, then change one number. Keep separate a counterexample to the clerk's rule, a substitute that works for every permitted absence and an obstruction to *any* substitute. If they say the same thing twice, read the reasons twice.
4. **Midnight and gate.** Follow the publisher home. Look for who could enforce a promise and what they would need at the instant of decision. Before the last card, record whether anyone volunteers to investigate the service on which their recommendation relies.
5. **Letter, challenge and defence.** Return to the reader's own site. Exchange only the signed recommendations. Each reader gets one change to the other's arrangement. Deliver only that change back. Record whether the change was legal, whether it matters and whether the author can defend, narrow or withdraw the claim with a check. Give a justified refusal full credit. Keep a poor challenge as evidence about the test.
6. **Clock.** Bring one sentence from the second paper back in the language of the publisher. Now ask outright what the service costs. For A this is a new cue. For B it is an adapted repetition. The new demand and the cue arrive together. Attribute no gain to the wording alone.

For each interesting move cite its **first** appearance in the replies and name what the card had already supplied. Mark an unsupported guess, a worked example and an argument for the whole stated range separately. Leave omissions open. Carry forward useful objections even when the reader's calculation fails. Do not add up a score.

## What would change the next flight?

* If both readers already volunteer the same discriminating test, keep the test as a check and find a less familiar setting for the comparison.
* If neither does until we supply a changed rule, keep the unaided replies. Try moving a reminder up one card for a fresh group.
* If a reader gives an unexpected, defensible reading, preserve the first calculation. Separate the orders on a return visit, as we did with [the grain](../sol-luna-01/README.md#three-ways-to-turn-the-penny).
* If the exchange fails because the letter was too thin, fix what the next player receives before drawing conclusions about either player.

For a larger trial, add C and D, the same two starts with the full commission from the beginning. Compare A with B and C with D separately. A short-brief reader who later receives hints has already made a bet. A fresh reader handed the full brief has not. Balance which case comes first and give reviewers the common answers without the preparation labels.

## The facilitator's checks

The arithmetic comes from [Elz and Bush, RFC 1982 §§3 and 5.2](https://www.rfc-editor.org/rfc/rfc1982.html#section-5.2). The eight-bit example is theirs. The branch, its question, schedules and proposed gate are ours. The authors discuss a 32-bit DNS field, a cumulative limit over overlapping expiry periods and special arrangements for exceptional changes in [§7](https://www.rfc-editor.org/rfc/rfc1982.html#section-7). Hold that discussion back. We are testing a reading of a calculation. A failed proposal here says nothing about a fault in a deployed system.

* Two advances of 100 defeat the clerk. For **any** two positive advances the total lies between 2 and 254. With at most two, inequality answers the branch's question exactly. A third admits 100 + 100 + 56, indistinguishable at the endpoints from silence. A tie at 128 is a separate problem.
* Two advances of 100 across midnight fit the calendar promise. A bound of 127 over every moving day suffices for the original comparison. A stricter restriction can also work. Record its price in refused issues.
* Before minute `t`, the sum of accepted advances in the preceding 1,439 minutes is at most 127. Subtract the stamp at the end of minute `t−1440` from the current stamp modulo 256. That recovers the sum. Someone has to answer the query about yesterday.
* With no service, even a single advance of 127 at different ages can force different future admission decisions. Test any claimed memory bound with the same minute, current stamp and future proposals. A FIFO of dated advances is an upper bound. Leave room for a sharper answer.

## Deal again

Use a fresh checkout of the plan revision to reproduce the pilot. The [dealer](pilot.py) uses the existing [one-card desk](../flight/play.py). Run these commands from the Swirl root, pausing after each of the first three deals for **both** readers to finish. Each deal goes in a separate directory.

~~~sh
work=$(mktemp -d)
python3 reports/inner-tube-01/pilot.py first "$work"
python3 reports/inner-tube-01/pilot.py swap "$work"
python3 reports/inner-tube-01/pilot.py last "$work"
python3 reports/inner-tube-01/pilot.py archive "$work"
~~~

Use the printed command in this invitation, changing only the path and seat. For subsequent deals, resume the same session with the new command.

> Work alone as a reader. Use only the following command and the commands it gives you, in order, until DONE. Use only the cards, with no other files, outside help, agents or research. Save short public answers for the report. Give your result and evidence, no private reasoning. End with your seat number and DONE.

Archive the two replies and the packet hashes from the work directory after checking them for publication. Preserve the plan and the replies separately from the report. The only exchange between readers is the one specified above.
