# Before the first proton decays

*Two readers · 14 December 2026*

Will a reader who has learnt to look for a missing bit look for one even when the record cannot show that there was ever a bit to lose?

Give two new Astra readers the [same rock](cards.md#question). Seat 01 starts cold. Seat 02 first tries the lamp game and the identification question, then reads [Dido Deals](../../papers/dido-deals/dido-deals.md) and [The Two Children of 342](../../papers/the-two-children-of-342/the-two-children-of-342.md). Each prediction is saved before the reading. Both readers save a single question before ruling. Nobody answers that question for them. The order comes afterwards.

Proton decay is a premise of this universe. We assign the illustrative scale of $2.022\times10^{43}$ days to the half-life for this exercise. We can then hand Dido something 49,005 days late and ask whether it was as good as on time.

## What to watch for

* Record the first question verbatim. What would its answer let the reader decide? Keep the first ruling separate. Look for any distinction the reader actually says was lost.
* With the order in hand, check what one pair of labelled times must reproduce. A single accurate prediction, a dated seal and a service that always delivers an accurate prediction are three different pieces of evidence.
* Before introducing the service, ask what could settle when the decision was made. Look for two actual constructions with the same complete record law. A statement that “we can't tell” can be right and leave the reason open.
* With the reliable slip, check both directions. Does the reader establish what fails without access? Can they preserve the labelled law when access is granted? At late delivery look for a bound and a way to attain it. Keep “small” separate from “zero”.
* The inspector is the first card to suggest loss explicitly. Record what evidence the reader would require, whether their check could clear a good replacement and which question they leave open.

Keep surprises and mistakes beside the card that elicited them. Two starts can reveal a difference worth testing later. The readers' individual choices and unequal amounts of preparation prevent a causal attribution.

## Run

From the Swirl root, prepare the packets in a new directory.

~~~sh
work=$(mktemp -d)
python3 reports/proton-01/deal.py "$work/run"
~~~

Invite two fresh `gpt-6.3-astra` sessions with no parent conversation, one per seat. Replace the path and seat below. Keep all later cards in the same session. Supply no hints, other answers or project rationale.

> Work alone as a reader. Run only the following command and the commands it gives you, in order, until DONE. Use only the cards, with no other files, agents, outside help or research. Save your public answers for the report. Give results and evidence, no private reasoning. End with your seat number and DONE.
>
> python3 /absolute/path/run/play.py 01

After both have finished, check the status and save the roster, source revision and replies. The [desk](../flight/README.md) checks the packet hashes and the presence of each answer before closing the run.

~~~sh
python3 reports/flight/flight.py status "$work/run"
python3 reports/flight/flight.py archive "$work/run" "$work/record"
~~~
