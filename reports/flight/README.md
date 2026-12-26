# Run a reading flight

Give each reader a fresh conversation. The desk releases one card at a time and keeps the public answers in order. The facilitator handles launches and any follow-up. The scripts run locally with the Python standard library.

## Prepare

Run from the Swirl root. Choose a new work directory outside the repository so the questions and answers stay out of the reading path.

~~~sh
work=$(mktemp -d)
python3 reports/flight/flight.py prepare "$work/run" --sol 20 --luna 30 --seed 20261214
cat "$work/run/roster.csv"
~~~

The CSV fixes each seat, requested model, topic, order and SHA-256 of the exact packet. Preserve leading zeros. The three order bits, from left to right, choose the following.

| Bit | 0 | 1 |
| --- | --- | --- |
| Opening | Deal before topic | Topic before deal |
| Contracts | A then B | B then A |
| Follow-ups | Wait before pairs | Pairs before wait |

Each reader saves both opening replies before receiving the papers. Everyone gets the reading, the transfer including W and both follow-ups. Star readers finish with the original question again. See [the card text](cards.json). The [opening and four questions](opening.json) preserve the excerpts from [the original front page and onboarding](https://github.com/Protonk/swirl/tree/900f1c55e66ee5471efabf4513851a2dadd4e712). New desks use the working manuscripts. The historical replay reads the edition at Git commit `549e5ca44d9ffe8443cca9d37bf32fe8ba3e2de2`. Use a checkout with that history for the packet tests. The [32 packet digests](packets.sha256) cover all four topics in all eight orders, before optional reminders. Run `python3 -m unittest tests.test_flight` to compare the exact bytes.

The standard counts give each model 40% stars and 20% each identification, printer and machines. Each order bit splits evenly within topic and model. Counts can be changed. The maker shuffles complete blocks of 20 Sol and 30 Luna and samples any remainder. Check the actual balance for smaller flights. Set a new seed to change the seat order. The shuffle never sets a reader’s sampling seed.

## Repeat a passage in a new location

The ring problem uses a move a reader first saw several pages earlier. To put that move back at the point of use, prepare a second run with the same seed and counts.

~~~sh
python3 reports/flight/flight.py prepare "$work/second" --seed 20261214 --repeat grain=split
~~~

The [grain entry](repeats.json) keeps the original and the wording for this location side by side. The manuscript allows both contacts to go anywhere. Here they both touch the predecessor. The local version can therefore say “the push d is the opposite of the previous grain’s high bit.” Both versions preserve the update and the fall condition.

* `grain=source` repeats the exact passage for all star readers.
* `grain=local` uses the version written for the ring.
* `grain=split` distributes omission, source and local wording as evenly as possible within each model in the star group. This uses its own shuffle. Seats, routes and other cards stay put.

With no option the original cards stay unchanged. The archived plan records both texts, their locations and each assignment. To add another entry, give it a topic, the first card and exact passage, the later card, a unique insertion point and local wording. The desk checks both locations and their order before writing any packets. Review the meaning of the adapted rule separately.

Use `--repeat grain=local --repeat memory=local` to bring back the move at transfer and the instrument at exit. The second reminder gives Dido’s memory an address on the ring. The [return visits](../sol-luna-01/returns.md#reader-08) show what happened with an additional explicit order to keep a reading fixed. Use fresh readers to compare versions. A return visit to the same reader tests something else.

## Seat the readers

Use the authorized models and counts. Start each seat once, with no parent history. In Codex use `fork_turns="none"` and the exact model in the row. Respect the live slot limit, reusing freed slots for later rows. Keep coordinators separate. Substitute the absolute play.py path and the seat number in this invitation.

> Fresh Swirl reader. Run only python3 /absolute/path/run/play.py 01 and the commands it gives, replying to each card until DONE in this turn. Use only those cards, no other files, agents or outside help. Short public answers for publication, no private reasoning. End with seat number and one snag or none.

The desk and rubric are separate. Isolation relies on instructions in a shared workspace. Each answer is created once. Repeating the initial command in the same conversation shows the next unsaved card. Check status after interruptions. Record any lost contexts or prompts supplied by the facilitator. Leave an interrupted run available for inspection. The archive command refuses to close a run with missing replies.

If Anthropic reports a classifier refusal during a flight or a visit, add it to the [facilitator’s log](anthropic.md). Record what the reader had seen and what the host supplied afterward. A service interruption earns no score as a reader’s answer.

~~~sh
python3 reports/flight/flight.py status "$work/run"
~~~

## Review and keep

Choose an unused report path. The example uses five scorers. Each gets a folder with the reader replies, seat numbers, topics and a blank CSV. The sheets omit model names. A separate reader of star.md sees only first answers and seat numbers.

~~~sh
report=reports/next-flight
python3 reports/flight/review.py split "$work/run" "$work/review" --groups 5
python3 reports/flight/flight.py archive "$work/run" "$report"
~~~

Give scorers the [rubric](rubric.md), questions and one numbered folder each. Have them fill every cell in their marks.csv and give short reasons in the note column. Ask a separate reviewer to classify the star openings before seeing their orders. Compare difficult calls with the original replies and record how you resolved disagreements. Check for accidental disclosures in public replies before publication.

~~~sh
python3 reports/flight/review.py tally "$report" --sheets "$work/review"
python3 reports/flight/review.py tally "$report"
~~~

The first command checks the rows against the roster and creates scores.csv once. The second recounts saved marks. Write the report in README.md beside the roster, scores and replies. Preserve follow-up questions and answers separately. Give the next facilitator one question worth changing.
