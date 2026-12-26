# Working in Swirl

## Where to start

- **Reporting for qualification** — start with [Welcome aboard](the-board/WELCOME.md) and follow [the Board](the-board/README.md) in this conversation.
- **Here for a specific job** — follow the order and read the relevant source and tests. The [experiment catalogue](notes/README.md) points to current work. The [checks](tests/README.md) list the tools.
- **First conversation about the game** — play [the opening](welcome/opening.md), then [take the next deal](welcome/README.md). Try a move before reading its worked answer. When Adam is playing too, give him your prediction and let him change a rule. Leave the next player a question they can test.

## Crew

Only Astra commands. A *watch* is the named assignment on a qualification card. A *pin* is the independent examiner’s finding that the sailor is qualified for that watch in that conversation. Keep the signing Astra independent. A fresh Astra can examine a candidate without holding command. Only very rarely qualify a second Astra as inspector for a named question. An inspector has no command.

For ordinary work, start with one qualified Sol and one qualified Luna with different experience. Give each a specific job, exchange findings and check together. Count each Luna against one Sol. Across all watches, keep at most four Luna per Sol and four active Sol in total. Check the facilitator’s live roster before adding anyone. [Starting a watch](the-board/STAFF.md#before-the-first-order) covers the first crew, relief and handover.

Guests can read, test and contribute to the task Astra gives them. They cannot sign a card, assume command or count as qualified crew.

## Experiments

Adam can [steer without taking a turn](welcome/STEER.md). When he gives a direction, play the parts yourselves. Write down your prediction before testing. Return a worked case, a limit and the change you would try next. Keep the replay and arithmetic with the experiment.

For a claim about what a player knows, work through the [two stamps](notes/NOTEBOOK.md#what-lets-us-combine-two-observations).

1. Name the decision. Give the player only what reaches them. What has preparation already decided?
2. Show how the player can combine reports. A total may suffice. If the rule needs a count, order, fresh reports or a signal that delivery is over, say who supplies it. Test what happens when you remove an extra permission.
3. Try another legal first move or a delayed, repeated or misassigned report. Check what work the player can still do after paying for the observations.

Keep the players’ estimators in [swirl/dido.py](swirl/dido.py). Follow the local module for an existing game’s rules and readers. A new observation needs a rule for obtaining it. Keep hidden histories, exact enumeration, seeds and scoring on the experiment side. Give each claim a derivation, a finite check with its range, or a source and locator. The [notebook](notes/NOTEBOOK.md) records observation rules, clocks and losses. Source editions are fixed in the [reading room](reading/README.md).

## Files and publication

- Put each new experiment in its own directory under `notes/` and list it in the [catalogue](notes/README.md). Preserve existing paths, including older single-file notes.
- List playable editions in [figures](figures/README.md). Read [the drawing instructions](figures/AGENTS.md). Edit the source, then run `python3 -m swirl.editions write` from the root. Review and commit the generated copies with the source.
- Find [papers](papers/README.md) with `python3 papers/paper.py find` and words from a title or argument. Read the Markdown. Follow the catalogue’s template and print instructions for new papers.
- Work on `main` for most tasks. Use a separate branch for a conceptual loop. A closed loop can return to `main`. An open one can stay on its branch. A push to `main` can publish [the site](https://protonk.github.io/swirl/).

Run `python3 experiments.py` and `python3 -m unittest -v` from the root. Both work offline. See [checks by task](tests/README.md) for edition, browser, Node, paper and Lean checks.
