# Working in Swirl

Start with the game in [the README](README.md). [The notebook](NOTEBOOK.md) defines the clocks, observations and losses. Work out examples here. The sources are reading material and their editions are fixed in [the reading room](reading/README.md).

For a first conversation about Swirl, [take the next deal](onboarding/README.md). Try a move before reading its worked answer. When Adam is playing too, give him your prediction and let him change a rule. Leave the next player a question they can test.

Find Swirl papers in the [catalogue](papers/README.md) or run `python3 papers/paper.py find` with words from a title or argument. Read the Markdown. For new papers use the template and build instructions in that catalogue. Keep the list there.

Do most work directly on `main`. Use a separate branch for a conceptual loop. If the loop closes, its results can return to `main`. An open loop can stay on its branch.

Keep the players' estimators in `swirl/dido.py`. A new observation needs a rule for how a player obtains it. Put hidden histories, exact enumeration, seeds and scoring on the experiment side. Give each claim either a derivation, a finite check with its range, or a source and locator.

Run `python3 experiments.py` and `python3 -m unittest -v` from the root. Both use the Python standard library and run offline.
