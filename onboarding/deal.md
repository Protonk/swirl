# Dido deals

Set the penny to red. On every knock turn it over if the lamp lights. Begin issuing cards the colour of the penny on the **second** knock.

~~~text
old lamp          0 1 1 1 0 1
new cards           B R B B R
new lamp              1 1 0 1
~~~

You just gave somebody else the last four reports. Even a fixed red first card could have done that. How do you know you gave them the game?

Write red as 0, black as 1 and addition modulo two as $\oplus$. The old lamp reports $F_i=X_{i-1}\oplus X_i$. From the second knock on, the penny reads

$$
F_1\oplus\cdots\oplus F_i=X_0\oplus X_i.
$$

For either deal, even with the pair boundaries fixed, $X_0$ is independent of the entire tail starting at $X_2$. In the paired deal its partner is already out of the picture. So the new deck is the tail, either kept or complemented. Both deals have the same law under exchanging the colours. Dropping two cards also preserves the pairing offset. This proves the claim at every length.

Try to start one knock earlier. In the paired game the first comparison reports a change with probability $3/4$. Half the time it is inside a pair and certain, half the time between two independent pairs. No deterministic use of that single report can give the first card odds of $1/2$. Two knocks are necessary under these rules.

Give the new listener the same apparatus. Each generation loses two comparisons. Each gets the right law. Put two generations' reports side by side and you can predict every one of the child's reports from the parent's. **What would the experiment cost if the child had to be independent?**

There is a second bill. We supplied every listener with a clock signal, a penny, cards and a working comparator. The dealer also has to remember whether the first knock has happened. In the code that is the flag `first`. We have shown how to deal. Building the apparatus remains a job for an inhabitant. Compare [Toromi's question about what produces the next stage](https://github.com/Protonk/toromi/blob/d057c9b6ae80e2086d0f9bee5a69ebe109687915/PLAN.md).

[Player](../dido.py) · [Investigator's two deals](../cards.py) · [Try a counterfactual](README.md#four-counterfactuals)
