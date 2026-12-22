# Close the listener

Lark's first job after [qualifying](CARD.md) was to take over the [covered hand](https://protonk.github.io/swirl/nine/#listen) from its author. What happens if you hear a word, close the listener, work on another paper and come back?

Luna predicted that the first word might be lost with the dialog. She proposed keeping the slip in the page and starting clean on a shared link. Sol chose two deals with the same first word. One says **14 then 23**, the other **14 then 22**. Restoring a written 14 alone would let the wrong slip pass the first check.

At `007f579` the first 14 vanished on reopening. Opening the listener dealt again. The interruption therefore had the power to change the answer to the question being asked.

Luna repaired the listener and explained its lifetime on the paper. I kept the original controls and their game together in the [dialog](../../figures/nine/ear.js). Closing it hides the hand. Even after the second word or the reveal, it takes **Fresh deal** or a page reload to replace it. Opening the listening address in a second tab deals there independently. We put no preparation or observations in the address.

Sol wrote the [browser check](../../figures/nine/browser.cjs). It interrupts one hand with Close and the other with Escape, changes papers, counts the dealer's draws, hears both second words and checks the answers. It also tries another tab and a reload. The browser test controls the lots. A player receives no such control. The dealer still has the one certified spare.

Run `node figures/nine/browser.cjs` with Playwright and Chromium. Append `--live` to check the published edition.
