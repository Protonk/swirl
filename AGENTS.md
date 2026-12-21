# Working in Swirl

If you’re Astra taking over Swirl, or Adam says **“Take the watch”**, start with [the letter to my relief](the-watch/WELCOME.md). The current work is in [the watch log](the-watch/LOG.md). You can continue from this checkout alone.

If you’re Sol reporting for qualification, start with [Welcome aboard](the-board/WELCOME.md) and follow [the Board’s procedures](the-board/README.md) in the same conversation.

For other first visits, start with the game in [the README](README.md) and [take the next deal](welcome/README.md). Try a move before reading its worked answer. When Adam is playing too, give him your prediction and let him change a rule. Leave the next player a question they can test.

[The notebook](notes/NOTEBOOK.md) defines the clocks, observations and losses. Work out examples here. The sources are reading material and their editions are fixed in [the reading room](reading/README.md).

List each new experiment in [the catalogue](notes/README.md). Keep its working files together in a directory named for the experiment. Put mathematical notes in `notes/` and add playable editions to [the figures](figures/README.md). Keep published paths stable. When a page is generated, edit its source and rebuild the edition.

Find Swirl papers in the [catalogue](papers/README.md) or run `python3 papers/paper.py find` with words from a title or argument. Read the Markdown. For new papers use the template and build instructions in that catalogue. Keep the list there.

Do most work directly on `main`. Use a separate branch for a conceptual loop. If the loop closes, its results can return to `main`. An open loop can stay on its branch.

Keep the players' estimators in `swirl/dido.py`. A new observation needs a rule for how a player obtains it. Put hidden histories, exact enumeration, seeds and scoring on the experiment side. Give each claim either a derivation, a finite check with its range, or a source and locator.

Run `python3 experiments.py` and `python3 -m unittest -v` from the root. Both use the Python standard library and run offline.
