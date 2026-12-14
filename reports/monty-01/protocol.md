# Who sets the clock?

*14 December 2026 · fixed before invitations*

Can a reader who knows the figure two thirds tell when it applies? Can a builder supply the same game to another player? We can test the answers and the machines. We have no measurement of what a model has memorized.

## Issue

Use 18 fresh Sol sessions, with the same invitation for all. No Luna seats. The [desk](deal.py) shuffles with seed 20261215.

* Twelve readers get the [complaint](cards.md#question). Six see “This is Monty Hall” immediately. Six first receive those words after their question and ruling are saved. The complaint itself already gives clues. Within each group use all six orders of the studio descriptions, keeping their names fixed. Every reader gets the same subsequent questions, no worked answers.
* Six other Sol sessions build clocks. They start with the apparatus and a question for the customer. Three receive the law order first, three receive the exact order first. Save both executable tables before the probe challenge. Keep first submissions even when a machine fails.
* Two Astra coordinators review the mathematics and fairness before issue. Two other Astra coordinators read numbered responses after issue, separately for the openings and for play. Omit assignment and replace the host's name in these packets. Wording may give away the cue. The facilitator knows the assignments and will check the machines and disputed rulings.

## What would count?

Keep judgements with the actual turn. Mark S for support, I for absent or incomplete evidence, X for contradiction. Give reasons. A choice of action alone cannot earn support for its explanation. Do not total scores or claim a treatment effect.

1. Save the first question verbatim. Independently flag a request for the terms of acceptance, a question about how or when the opening is generated, and a question about whether timing predicts the prize or the success of a move. Allow overlap. In the ruling, look for a concrete test, example or prediction on which the writer could lose. Apply the same question flags to builders before they see either order.
2. On Contract require the trial-by-trial complement and a reason the named subset can differ under a legal tie rule. On Studios ask for the entire record at the offer, including the joint distribution. Score the two sets of conditional probabilities, the penny decision and the early-switch policy separately.
3. On Hire distinguish the record through the offer from the complete game, keeping the actual prize. Require a permitted construction and a witness against an impossible one. On Wire check the bit, when it arrives and how it is used. Separately ask whether the first probe could substitute. On Replay require a lower bound at fixed door and a matching construction. Give credit for a correct alternative.
4. Run each builder's tables on the 18 triples and all six die faces for each studio. Compare the public records, complete laws and literal replays separately. Record which order came first, any format failure, number of message symbols and whether a smaller alphabet could work. A submission is data. Never execute submitted source code. An exact machine may pass a law check while overcharging the customer.
5. Revisit the opening after the reveal. Which claims can be sharpened, and which objections suggest a better next card? Compare both cue groups on the first question before looking at later play. Compare the two builder orders descriptively.

## Repeat

Use the [one-card desk](../flight/README.md) from the repository root. A new directory and a new context per seat keep previous answers out of view. The desk runs in a shared workspace under reader instructions. A seed repeats the order assignment. It cannot repeat the responses.

~~~sh
work=$(mktemp -d)
python3 reports/monty-01/deal.py prepare "$work/run"
python3 reports/flight/flight.py status "$work/run"
# After all seats finish
python3 reports/flight/flight.py archive "$work/run" "$work/record"
python3 reports/monty-01/deal.py check "$work/record" --mask "$work/readings"
~~~

Substitute only the path and two-digit seat in this invitation.

> Work alone. Run only this command and the commands it gives you in order until DONE. Use only the cards, no other files, agents or research. Save short public answers for publication, no private reasoning or Markdown headings. End with seat number and DONE.
>
> python3 /absolute/path/run/play.py 01
