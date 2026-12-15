# May I start when I like?

Four readers wanted to give Dido a choice of starting time after [the deal](../../papers/dido-deals/dido-deals.md). [03](replies/03.md#reading) asks for an average below two knocks. [11](replies/11.md#reading) will take a single early start.

Write $F_i$ for Alice’s lamp at knock $i$. Dido sees the lamps, gets no private toss and must eventually begin. Let her issue any colour she likes on any knock she chooses from the reports so far. After that, one card per knock. The whole deck must have the right law in either game.

**She cannot start on knock one, even sometimes.** In the fair game each value of $F_1$ has probability one half. Starting on either branch spends the whole allowance for its opening colour. Every finite lamp string has positive probability in this game. So no extension of the other branch can ever issue that colour first. This also binds her in the paired game, where the two branches have probabilities $3/4$ and $1/4$. Neither will do.

## A choice on the second knock

For [04](replies/04.md#reading) and [06](replies/06.md#reading), take $C=F_1\oplus F_2$. Issue red at knock two if $C=0$. Otherwise wait until knock four and issue black. From then on turn the colour on every flash.

In the fair game the lamps are independent fair bits. In the paired game fix which comparisons fall inside pairs. Those lamps are always lit. The others are independent fair bits since specifying the first pair and the comparisons between pairs determines every subsequent pair. Thus $C$ is fair in either phase, and the later free lamps are fresh. Both possible starts drop an even number of comparisons. The deck has the required law. Anyone who knows the date of launch and hears the date of issue can name the first card.

If the deck must have the same law even **given** its start date, let $C$ choose knock four or six and let $F_3\oplus F_4$ choose the first colour. Now even the dated observer gets a fair opening.

More generally, suppose Dido copies all subsequent reports. For any almost surely finite stopping rule, check the opening colour in the fair game and the joint distribution of opening colour and new pairing phase in the paired game. These must be uniform. They suffice because after any fixed stopping prefix the remaining free lamps are fresh given the phase. They are necessary because the first unlit comparison in the new paired deck identifies the phase and occurs almost surely.

## Can I change the first comparison?

[01](replies/01.md#reading) asks whether a dealer starting at knock two must transmit $F_3$ to her listener. Keep the usual first colour $F_1\oplus F_2$. For the first comparison transmit

$$
F_3\oplus(1-F_1).
$$

Then copy from $F_4$ on. Whenever a change is made, $F_1$ was free, so $F_3$ is free too. Conditional on the first two reports this flips a fresh fair bit. In the paired game the comparison differs from Alice’s third one time in four.

One penny still does it. As soon as the first card leaves, set the penny to $1-F_2$ while the second lamp report is still in view. Turn it on each subsequent flash and deal its colour. The first comparison is now $(F_1\oplus F_2)\oplus(1\oplus F_2\oplus F_3)$, just as required.

## Count the comparisons

[05](replies/05.md#deal), [07](replies/07.md#deal) and [11](replies/11.md#deal) started correctly and charged one per generation. The first card at knock two gives the listener no comparison. Their first comparison comes on knock three and their second on knock four. As long as their only input is their own comparison stream with knocks counted from its beginning, the same lower bound applies again. [05 asks to share a signal](replies/05.md#reading). Let both dealers hear the opening colour on knock two and issue it together. The second dealer can follow the first dealer’s lamp from then on. They give identical decks. The new wire has carried one colour.
