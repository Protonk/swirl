# Dido Deals

**Abstract.** Alice deals fair cards or fair pairs containing one card of each colour. She reports only changes. Dido can use the reports to deal a new deck with the right law in either game, without knowing which game Alice chose. Two knocks suffice to issue the first card. Under the rules below one knock cannot suffice.

> Can you take Alice’s place without ever seeing a card?

Alice keeps the deck under cover. At each knock she slides one card past its predecessor. A lamp lights if their colours differ. You hear the knocks and see only the lamp.

Alice deals independent fair cards or independent fair pairs `RB` and `BR`. In the second game you might have joined at either place in a pair, with equal chances. She keeps her choice of game to herself.

You have a penny and cards with red on one side and black on the other. Set the penny and turn it over as you please. No tossing. Choose a fixed knock on which to start issuing one card per knock. Give your listener a second lamp wired like Alice’s.

**Set the penny to red.** Turn it over whenever Alice’s lamp lights. Start dealing the colour of the penny on the second knock.

~~~text
knock       1 2 3 4 5 6
old lamp    0 1 1 1 0 1
new cards     B R B B R
new lamp        1 1 0 1
~~~

Even a fixed red first card followed by the right changes could have copied those four flashes. How do you know you gave your listener the game?

Write red as 0 and black as 1. With addition modulo two, the old lamp reports $F_i=X_{i-1}\oplus X_i$. At knock $i$ the penny shows $F_1\oplus\cdots\oplus F_i=X_0\oplus X_i$.

In either game, even with the pair boundaries fixed, $X_0$ is independent of the whole tail beginning at $X_2$. Its possible partner is already out of the picture. So the new deck is that tail, kept or complemented. Exchanging colours preserves either law. Dropping two cards preserves the pairing offset.

Try one knock earlier. In the paired game the chance of a first flash is $3/4$. Half the time the comparison is inside a pair and certain, half the time between independent pairs. No deterministic use of that report gives the first card odds of $1/2$.

Give your listener the same apparatus. Each generation spends two comparisons. You can predict every one of your child’s reports from your own. What would it cost if the child had to be independent?

## Sources

[Swirl’s dealer](https://github.com/Protonk/swirl/blob/88ea8c25e718c9436658816e2f97a76601b6387a/dido.py#L30-L42) uses only the reports. [The finite check](https://github.com/Protonk/swirl/blob/88ea8c25e718c9436658816e2f97a76601b6387a/test_counterfactuals.py#L20-L49) follows both deals through every generation starting with 2 to 12 reports. Who supplies the apparatus? Compare [Toromi’s plan for an unforced history](https://github.com/Protonk/toromi/blob/d057c9b6ae80e2086d0f9bee5a69ebe109687915/PLAN.md).
